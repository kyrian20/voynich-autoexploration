#!/usr/bin/env python3
"""Pinned Naibbe v2 blind inverse with independent ciphertext-space insertion/deletion."""
import hashlib, importlib.util, json, math, pathlib, random, sys
from collections import Counter, defaultdict

ROOT=pathlib.Path(__file__).resolve().parents[1]
SRC=ROOT/"research/vendor/naibbe-v2-5145f526.py"
TABLE=ROOT/"research/vendor/naibbe-tables-5145f526.csv"
TRAIN=ROOT/"data/reference_corpora/latin/caesar_de_bello_gallico_latin.txt"
TEST=ROOT/"data/reference_corpora/latin/sallust_catilina_10_sections.txt"
SEEDS=(19,2706,20261226)
GRID=((0.,0.),(.10,0.),(0.,.10),(.25,0.),(0.,.25),(.25,.25))
BEAM=64

def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def logsumexp(xs):
    xs=list(xs)
    if not xs: return float("-inf")
    m=max(xs)
    return m+math.log(sum(math.exp(x-m) for x in xs)) if m!=float("-inf") else m

def space_channel_log(i,j,n,marks,pdel,pins):
    """Likelihood for token [i,j): internal gaps are non-boundaries; j is a boundary."""
    score=0.
    for q in range(i+1,j):
        p=pins if q in marks else 1.-pins
        if p<=0: return None
        score+=math.log(p)
    if j<n:
        p=1.-pdel if j in marks else pdel
        if p<=0: return None
        score+=math.log(p)
    return score

def levenshtein(a,b):
    prev=list(range(len(b)+1))
    for i,x in enumerate(a,1):
        cur=[i]
        for j,y in enumerate(b,1): cur.append(min(prev[j]+1,cur[j-1]+1,prev[j-1]+(x!=y)))
        prev=cur
    return prev[-1]

def f1(tp,p,r): return 2*tp/(p+r) if p+r else 1.

def build_inverse(mod):
    weights=mod.CARD_WEIGHTS[True]; total=sum(weights.values()); inv=defaultdict(list)
    for letter in mod.ALPHABET:
        for deck in mod.TABLES:
            glyph=mod.placeholder_to_glyph.get(f"unigram_{deck}_{letter}")
            if glyph: inv[glyph].append((letter,math.log(weights[deck]/total)))
    # Match upstream UNAMBIGUOUS behavior: omit bigrams colliding with unigrams
    # or having more than one prefix/suffix decomposition.
    for token,pairs in mod.bigram_catalog.items():
        if len(pairs)!=1 or token in mod.unigram_glyphs: continue
        pc,sc=next(iter(pairs)); a=pc.rsplit("_",1)[1]; b=sc.rsplit("_",1)[1]
        d1=pc.split("_")[1]; d2=sc.split("_")[1]
        p=(weights[d1]/total)*((weights[d2]-(1 if d1==d2 else 0))/(total-1))
        if p>0: inv[token].append((a+b,math.log(p)))
    return dict(inv)

def make_edges(cipher,marks,inv,pdel,pins):
    n=len(cipher); maxlen=max(map(len,inv)); edges=[[] for _ in range(n)]
    for i in range(n):
        for j in range(i+1,min(n,i+maxlen)+1):
            token=cipher[i:j]
            if token not in inv: continue
            ch=space_channel_log(i,j,n,marks,pdel,pins)
            if ch is not None:
                for plain,lp in inv[token]: edges[i].append((j,plain,lp,ch))
    return edges

def sample_uniform(cipher,edges,rng):
    n=len(cipher); z=[float("-inf")]*(n+1); z[n]=0.
    for i in range(n-1,-1,-1):
        z[i]=logsumexp(ch+z[j] for j,_,_,ch in edges[i] if z[j]!=float("-inf"))
    if z[0]==float("-inf"): return None
    i=0; out=[]; bounds=[]
    while i<n:
        choices=[e for e in edges[i] if z[e[0]]!=float("-inf")]
        weights=[math.exp(e[3]+z[e[0]]-z[i]) for e in choices]
        j,p,_,_=rng.choices(choices,weights=weights,k=1)[0]
        out.append(p); bounds.append(j); i=j
    return "".join(out),bounds[:-1]

def viterbi(cipher,edges,mode,lm_log):
    n=len(cipher); dp=[{} for _ in range(n+1)]; dp[0][""]=(0.,"",[])
    for i in range(n):
        if mode=="language" and len(dp[i])>BEAM:
            dp[i]=dict(sorted(dp[i].items(),key=lambda x:x[1][0],reverse=True)[:BEAM])
        for ctx,(score,out,bounds) in list(dp[i].items()):
            for j,plain,lp,ch in edges[i]:
                newctx=ctx; extra=ch+(lp if mode in ("crypto","language") else 0.)
                if mode=="language":
                    for c in plain:
                        extra+=lm_log(newctx,c); newctx=(newctx+c)[-2:]
                else: newctx=""
                cand=(score+extra,out+plain,bounds+[j]); old=dp[j].get(newctx)
                if old is None or cand[0]>old[0]: dp[j][newctx]=cand
    if not dp[n]: return None
    best=max(dp[n].values(),key=lambda x:x[0])
    return best[1],best[2][:-1]

def word_boundaries(words):
    out=set(); n=0
    for w in words[:-1]: n+=len(w); out.add(n)
    return out

def word_spans(words):
    out=set(); n=0
    for w in words: out.add((n,n+len(w),w)); n+=len(w)
    return out

def segment(text,counts,total,chars,char_total,alphabet_size):
    n=len(text); dp=[float("-inf")]*(n+1); back=[0]*(n+1); dp[0]=0.
    for i in range(n):
        if dp[i]==float("-inf"): continue
        lp=0.
        for j in range(i+1,min(n,i+20)+1):
            c=text[j-1]; lp+=math.log((chars[c]+.5)/(char_total+.5*alphabet_size))
            w=text[i:j]; freq=counts.get(w,0)
            s=dp[i]+(math.log(.99*freq/total) if freq else math.log(.01*.2)+(j-i-1)*math.log(.8)+lp)
            if s>dp[j]: dp[j]=s; back[j]=i
    out=[]; end=n
    while end:
        start=back[end]
        if start>=end: return [text]
        out.append(text[start:end]); end=start
    return list(reversed(out))

def fresh():
    return dict(lines=0,letters=0,letter_edits=0,exact_letters=0,exact_lines=0,no_path=0,
      ref_glyph=0,pred_glyph=0,tp_glyph=0,ref_word=0,pred_word=0,tp_word=0,
      ref_spans=0,pred_spans=0,tp_spans=0,ref_words=0,word_edits=0)

def add(s,pred,pred_bounds,truth_words,true_bounds,counts,total,chars,char_total,alphabet_size):
    truth="".join(truth_words); pred_words=segment(pred,counts,total,chars,char_total,alphabet_size)
    s["lines"]+=1; s["letters"]+=len(truth); s["letter_edits"]+=levenshtein(truth,pred)
    s["exact_letters"]+=int(truth==pred); s["exact_lines"]+=int(truth==pred)
    s["ref_glyph"]+=len(true_bounds); s["pred_glyph"]+=len(pred_bounds)
    s["tp_glyph"]+=len(set(true_bounds)&set(pred_bounds))
    tw=word_boundaries(truth_words); pw=word_boundaries(pred_words)
    ts=word_spans(truth_words); ps=word_spans(pred_words)
    s["ref_word"]+=len(tw); s["pred_word"]+=len(pw); s["tp_word"]+=len(tw&pw)
    s["ref_spans"]+=len(ts); s["pred_spans"]+=len(ps); s["tp_spans"]+=len(ts&ps)
    s["ref_words"]+=len(truth_words); s["word_edits"]+=levenshtein(truth_words,pred_words)

def summary(s):
    return {**s,"letter_error_rate":s["letter_edits"]/s["letters"] if s["letters"] else None,
      "exact_line_rate":s["exact_lines"]/s["lines"] if s["lines"] else None,
      "glyph_boundary_f1":f1(s["tp_glyph"],s["pred_glyph"],s["ref_glyph"]),
      "word_boundary_f1":f1(s["tp_word"],s["pred_word"],s["ref_word"]),
      "word_span_f1":f1(s["tp_spans"],s["pred_spans"],s["ref_spans"]),
      "word_error_rate":s["word_edits"]/s["ref_words"] if s["ref_words"] else None}

def main():
    import os
    os.chdir(ROOT); sys.path.insert(0,str(ROOT/"research"))
    spec=importlib.util.spec_from_file_location("naibbe_pinned",SRC)
    mod=importlib.util.module_from_spec(spec); spec.loader.exec_module(mod)
    mod.SPACE_REMOVAL_RATE=0.
    alphabet=set(mod.ALPHABET); train=[]
    for line in TRAIN.read_text(encoding="utf-8",errors="replace").splitlines():
        words=[mod.clean_line(w) for w in line.split()]
        words=[w for w in words if w and set(w)<=alphabet]
        x="".join(words)
        if 35<=len(x)<=220 and len(set(x))>8 and len(words)>=5: train.append(words)
    train=train[:500]
    test=[]
    for line in TEST.read_text(encoding="utf-8").splitlines():
        if not line or line.startswith("#"): continue
        words=line.split(); joined="".join(words)
        if 35<=len(joined)<=400 and len(set(joined))>8 and all(set(w)<=alphabet for w in words): test.append(words)
    test=test[:10]
    if len(train)<100 or len(test)!=10: raise SystemExit(f"unexpected eligible rows train={len(train)} test={len(test)}")
    counts=Counter(w for row in train for w in row); total=sum(counts.values())
    chars=Counter(c for row in train for c in "".join(row)); char_total=sum(chars.values())
    tri=Counter(); ctx_counts=Counter()
    for row in train:
        x="^^"+"".join(row)+"$"
        for i in range(2,len(x)): tri[x[i-2:i+1]]+=1; ctx_counts[x[i-2:i]]+=1
    def lm_log(ctx,c): return math.log((tri[ctx[-2:]+c]+.25)/(ctx_counts[ctx[-2:]]+.25*len(mod.ALPHABET)))
    inv=build_inverse(mod); results={}
    for pdel,pins in GRID:
        key=f"delete_{pdel:.2f}_insert_{pins:.2f}"
        results[key]={m:fresh() for m in ("uniform","crypto","language")}
        for seed in SEEDS:
            for row_i,truth_words in enumerate(test):
                truth="".join(truth_words)
                random.seed(seed*100000+row_i)
                tokens=mod.encrypt_naibbe(truth,mod.naibbe_tables,mod.placeholder_to_glyph,use_78=True)
                cipher="".join(tokens); true_bounds=set(); pos=0
                for token in tokens[:-1]: pos+=len(token); true_bounds.add(pos)
                nr=random.Random(seed*1000000+row_i*100+2026)
                uniforms=[nr.random() for _ in range(len(cipher)-1)]
                marks=set()
                for q,u in enumerate(uniforms,1):
                    if q in true_bounds:
                        if u>=pdel: marks.add(q)
                    elif u<pins: marks.add(q)
                edges=make_edges(cipher,marks,inv,pdel,pins)
                decoded={"uniform":sample_uniform(cipher,edges,random.Random(seed*10000+row_i*100+1)),
                         "crypto":viterbi(cipher,edges,"crypto",lm_log),
                         "language":viterbi(cipher,edges,"language",lm_log)}
                for mode,value in decoded.items():
                    s=results[key][mode]
                    if value is None:
                        s["lines"]+=1; s["no_path"]+=1; s["letters"]+=len(truth)
                        s["letter_edits"]+=len(truth); s["ref_words"]+=len(truth_words)
                        s["ref_glyph"]+=len(true_bounds); s["ref_word"]+=len(word_boundaries(truth_words))
                        s["ref_spans"]+=len(word_spans(truth_words))
                    else:
                        pred,pred_bounds=value
                        add(s,pred,pred_bounds,truth_words,true_bounds,counts,total,chars,char_total,len(mod.ALPHABET))
    out={"design":"Pinned full Naibbe v2 synthetic inverse; 78-card forward encoder; separate ciphertext-space insertion/deletion",
      "source":{"upstream_commit":"5145f526b52741a6dca14201147f687e62c7162e","context_commit":"aaf31b50f549b7f987a9c20e24f420c4656b7432",
        "implementation_sha256":sha(SRC),"table_sha256":sha(TABLE),"training_sha256":sha(TRAIN),"test_sha256":sha(TEST)},
      "training":{"author":"Julius Caesar","work":"De bello Gallico","lines":len(train),"letters":char_total,"words":total},
      "test":{"author":"Sallust","work":"Bellum Catilinae","sections":len(test),"letters":sum(len("".join(x)) for x in test),"words":sum(len(x) for x in test)},
      "deck":{"variant":"78-card","weights":mod.CARD_WEIGHTS[True],"inverse":"marginal no-replacement card-pair probabilities; deck order/state not inferred"},
      "seeds":SEEDS,"space_grid":[{"p_delete":d,"p_insert":i} for d,i in GRID],
      "inverse_inventory":{"glyph_strings":len(inv),"max_glyph_length":max(map(len,inv)),
        "ambiguous_glyph_strings":sum(len(v)>1 for v in inv.values())},
      "results":{k:{m:summary(v) for m,v in methods.items()} for k,methods in results.items()},
      "limitations":["Synthetic known-plaintext control only; no Voynich folio evaluated.",
        "Forward encryption uses pinned Naibbe v2; inverse marginalizes card weights and does not infer evolving deck order/state.",
        "Bigram decompositions rejected by upstream UNAMBIGUOUS mode are excluded from inverse candidates.",
        "Insertion/deletion rates are supplied to decoder; rates are not estimated blindly.",
        "Naibbe removes plaintext spaces; word metrics use a Caesar-trained segmenter and are reported separately.",
        "Ten Sallust sections and three seeds are a small pilot; seeds reuse the same passages.",
        "Language model and segmenter are trained only on Caesar, never on Cicero or Sallust.",
        "This pilot tests 78-card only, not the 52-card variant."]}
    print(json.dumps(out,ensure_ascii=False,indent=2,sort_keys=True))

if __name__=="__main__": main()
