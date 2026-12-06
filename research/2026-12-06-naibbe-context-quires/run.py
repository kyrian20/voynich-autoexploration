"""Known-plaintext Naibbe comparator, with fixed Voynich quire separation."""
from collections import Counter, defaultdict
from pathlib import Path
import csv, json, math, random, re, sys
from functools import lru_cache

HELD = set("BFQT")
SEEDS = (19, 2706, 20261206)
PASSAGES = (0, 18000)
VARIANTS = ((0,False),(1,False),(3,False),(1,True))
glyphs = re.compile(r'c[tkpf]h|[cs]h|.')
codex_page = re.compile(r'^<(f\d+[rv]\d*)>.*?\$Q=([A-Z])')
locus = re.compile(r'^<(f\d+[rv]\d*)\.\d+,[^>]*P0>\s*(.*)$')
weights = dict(alpha=20,beta1=8,beta2=8,beta3=8,gamma1=4,gamma2=4)

def layout(path):
    pages, rows = {}, []
    for line in Path(path).read_text().splitlines():
        p = codex_page.match(line)
        if p:
            a,b=p.groups()
            if a in pages: assert pages[a] == b
            pages[a]=b
        m = locus.match(line)
        if not m: continue
        page, s = m.groups()
        if page not in pages: raise ValueError(f'No quire for {page}')
        s = re.sub(r'<[%$]>', '', s)
        s = re.sub(r'<![^>]*>', '!', s).replace('<->', '.!.').replace(',', '.!.')
        rows.append((pages[page], page, [tuple(glyphs.findall(w)) if re.fullmatch('[a-z]+', w) else None for w in s.split('.')]))
    return rows

def pos(i,n):
    return 'first' if i == 1 else 'last' if i == n-1 else 'mid'

def makepairs(rows):
    for q, _, words in rows:
        for i,(a,b) in enumerate(zip(words,words[1:]),1):
            if a and b: yield q,pos(i,len(words)),a,b

class Model:
    def __init__(self, rows, nonq):
        self.all, self.by_blen, self.base, self.ctx = (defaultdict(Counter) for _ in range(4))
        for _,p,a,b in makepairs(rows):
            if nonq and b[0]=='q': continue
            k=self.key(p,a,b)
            self.all[()][b[0]]+=1
            self.by_blen[k[:2]][b[0]]+=1
            self.base[k][b[0]]+=1
            self.ctx[k,a[-1]][b[0]]+=1
    @staticmethod
    def key(p,a,b): return p,min(len(b),10),min(len(a),10)
    @staticmethod
    def blend(c,b,backoff):
        return (c[b]+20*backoff)/(c.total()+20)
    def score(self,p,a,b):
        return self.cached(self.key(p,a,b),a[-1],b[0])
    @lru_cache(maxsize=None)
    def cached(self,k,left,right):
        c=self.all[()]
        h=(c[right]+1)/(c.total()+32)
        h=self.blend(self.by_blen.get(k[:2],Counter()),right,h)
        p0=self.blend(self.base.get(k,Counter()),right,h)
        p1=self.blend(self.ctx.get((k,left),Counter()),right,p0)
        return math.log2(p1/p0)
    def measure(self,rows,nonq):
        scores=[self.score(p,a,b) for _,p,a,b in makepairs(rows) if not(nonq and b[0]=='q')]
        return {'pairs':len(scores),'gain':sum(scores)/len(scores)}

def tables(path):
    groups=defaultdict(list)
    for row in csv.DictReader(Path(path).open(encoding='utf-8-sig',newline='')):
        state,card,letter=row['code'].split('_')
        groups[state,letter].append((row['glyphs'],weights[card]))
    unique_single={g for (s,_),items in groups.items() if s=='unigram' for g,_ in items}
    letters=sorted({x for _,x in groups})
    candidates, inverse={},defaultdict(set)
    for a in letters:
        candidates[a]=Counter()
        for g,w in groups['unigram',a]: candidates[a][g]+=w
        assert candidates[a]
        for b in letters:
            c=Counter()
            for g,w in groups['prefix',a]:
                for j,t in groups['suffix',b]:
                    if g+j not in unique_single: c[g+j]+=w*t
            candidates[a+b]=c
    compact={}
    for plain,c in candidates.items():
        compact[plain]=[(s,tuple(glyphs.findall(s)),w) for s,w in c.items()]
        for s in c: inverse[s].add(plain)
    return compact,inverse

def encrypt(template, plaintext, options, inverse, model, beta, seed):
    rng=random.Random(seed); blocks=iter(plaintext)
    result=[]; n=unique=ambiguous=wrong=0
    for q,page,line in template:
        out=[]; prev=None
        for i,slot in enumerate(line):
            if not slot:
                out.append(None); prev=None
                continue
            a=next(blocks); choices=options[a]
            if not choices: raise ValueError(f'No allowed cipher forms for {a}')
            weighted=[w * (2**(beta*model.score(pos(i,len(line)),prev,g)) if prev and beta else 1)
                      for _,g,w in choices]
            token,units,_=rng.choices(choices,weights=weighted)[0]
            prev=units; out.append(units); n+=1
            answers=inverse[token]
            if a not in answers: wrong+=1
            elif len(answers)==1: unique+=1
            else: ambiguous+=1
        result.append((q,page,out))
    return result,dict(blocks=n,unique=unique,ambiguous=ambiguous,wrong=wrong)

def mi_control(rows):
    groups=defaultdict(list)
    for _,page,words in rows:
        for i,(a,b) in enumerate(zip(words,words[1:]),1):
            if a and b and b[0]!='q':
                groups[page,pos(i,len(words)),len(a),len(b)].append((a[-1],b[0]))
    x=Counter(a for group in groups.values() for a,_ in group)
    y=Counter(b for group in groups.values() for _,b in group)
    n=x.total()
    def information(joint):
        return sum(c/n*math.log2(c*n/(x[a]*y[b])) for (a,b),c in joint.items())
    joint=Counter(pair for group in groups.values() for pair in group)
    fixed=Counter(pair for g in groups.values() if len({b for _,b in g})==1 for pair in g)
    moving=[(tuple(a for a,_ in g),tuple(b for _,b in g)) for g in groups.values() if len({b for _,b in g})>1]
    obs=information(joint)
    rng=random.Random(27451)
    trials=[]
    for _ in range(39):
        counts=fixed.copy()
        for a,b in moving:
            shuffled=list(b)
            rng.shuffle(shuffled)
            counts.update(zip(a,shuffled))
        trials.append(information(counts))
    mean=sum(trials)/len(trials)
    return dict(pairs=n,excess=obs-mean,observed=obs,null_mean=mean,null_max=max(trials))

def main(zl,it,table_path,dante):
    z,i=layout(zl),layout(it)
    qgroups=[{q for q,_,_ in x} for x in (z,i)]
    assert all(HELD <= x for x in qgroups)
    training=[r for r in z if r[0] not in HELD]
    evaluation=[(label,[r for r in view if r[0] in HELD]) for label,view in [('ZL3b',z),('IT2a',i)]]
    all_model, nonq_model=Model(training,False),Model(training,True)
    options,inverse=tables(table_path)
    plain=Path(dante).read_text().split()
    output={'held':sorted(HELD),'fit':['ZL3b',sorted(qgroups[0]-HELD)], 'fit_pairs':sum(1 for _ in makepairs(training)), 'tests':{}}
    def metrics(x):
        return {'all':all_model.measure(x,False),'nonq':nonq_model.measure(x,True),'nonq_mi':mi_control(x)}
    for label,view in evaluation:
        n=sum(bool(w) for _,_,row in view for w in row)
        assert PASSAGES[1]>=n and PASSAGES[1]+n<=len(plain)
        row={'tokens':n,'voynich':metrics(view),'controls':[]}
        for start in PASSAGES:
            for seed in SEEDS:
                for beta,nonq in VARIANTS:
                    chosen, recovery=encrypt(view,plain[start:start+n],options,inverse,nonq_model if nonq else all_model,beta,seed)
                    assert recovery['blocks']==n and recovery['wrong']==0
                    row['controls'].append(dict(start=start,seed=seed,beta=beta,fit_nonq=nonq,scores=metrics(chosen),recovery=recovery))
        output['tests'][label]=row
    print(json.dumps(output,indent=2))

if __name__=='__main__': main(*sys.argv[1:])
