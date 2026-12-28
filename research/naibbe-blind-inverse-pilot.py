#!/usr/bin/env python3
"""Blind inverse pilot for pinned Naibbe v2. Train Caesar; test Virgil."""
import hashlib, importlib.util, json, math, pathlib, random
from collections import Counter, defaultdict
from naibbe_uniform_paths import sample_uniform_path
from naibbe_decode_line import decode_line
ROOT=pathlib.Path(__file__).resolve().parents[1]
SRC=ROOT/"research/vendor/naibbe-v2-5145f526.py"
TABLE=ROOT/"research/vendor/naibbe-tables-5145f526.csv"
TRAIN=ROOT/"data/reference_corpora/latin/caesar_de_bello_gallico_latin.txt"
TEST=ROOT/"data/reference_corpora/latin/virgil_aeneid_latin.txt"
SEEDS=(19,2706,20261223)
spec=importlib.util.spec_from_file_location("naibbe_pinned",SRC)
mod=importlib.util.module_from_spec(spec); spec.loader.exec_module(mod)
def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def rows(path):
    out=[]
    for line in path.read_text(encoding="utf-8",errors="replace").splitlines():
        s=mod.clean_line(line)
        if 35<=len(s)<=220 and len(set(s))>8 and set(s)<=set(mod.ALPHABET): out.append(s)
    return out
train=rows(TRAIN)[:500]; test=rows(TEST)[:60]
if len(train)<100 or len(test)<20: raise SystemExit(f"insufficient eligible lines: {len(train)}, {len(test)}")
tri=Counter(); bi=Counter(); alphabet=set(mod.ALPHABET)|{"$"}
for s in train:
    x="^^"+s+"$"
    for i,c in enumerate(x[2:],2): tri[x[i-2:i+1]]+=1; bi[x[i-2:i]]+=1
def lm_log(ctx,c): return math.log((tri[ctx[-2:]+c]+.25)/(bi[ctx[-2:]]+.25*len(alphabet)))
weights=mod.CARD_WEIGHTS[True]; denom=sum(weights.values()); inv=defaultdict(list)
for letter in mod.ALPHABET:
    for deck in mod.TABLES:
        glyph=mod.placeholder_to_glyph.get(f"unigram_{deck}_{letter}")
        if glyph: inv[glyph].append((letter,math.log(weights[deck]/denom)))
for token,pairs in mod.bigram_catalog.items():
    if len(pairs)==1 and token not in mod.unigram_glyphs:
        pc,sc=next(iter(pairs)); a=pc.rsplit("_",1)[1]; b=sc.rsplit("_",1)[1]
        d1=pc.split("_")[1]; d2=sc.split("_")[1]
        p=(weights[d1]/denom)*((weights[d2]-(1 if d1==d2 else 0))/(denom-1))
        if p>0: inv[token].append((a+b,math.log(p)))
inv={g:v for g,v in inv.items() if len({x[0] for x in v})==1}
def decode_span(s,mode,rng=None):
    if mode=="uniform":
        return sample_uniform_path(s, {g:opts[0][0] for g,opts in inv.items()}, rng or random.Random(0))
    n=len(s); dp=[{} for _ in range(n+1)]; dp[0]["^^"]=(0.0,"")
    for i in range(n):
        for ctx,(score,out) in list(dp[i].items()):
            for token,opts in inv.items():
                if not s.startswith(token,i): continue
                j=i+len(token)
                for plain,lp in opts:
                    sc=score+(lp if mode=="crypto" else 0.0); newctx=ctx
                    for ch in plain:
                        if mode=="language": sc+=lm_log(newctx,ch)
                        newctx=(newctx+ch)[-2:]
                    old=dp[j].get(newctx); cand=(sc,out+plain)
                    if old is None or sc>old[0] or (sc==old[0] and cand[1]<old[1]): dp[j][newctx]=cand
    vals=list(dp[n].values())
    return max(vals,key=lambda x:(x[0],x[1]))[1] if vals else None
def decode(cipher,mode,rng=None): return decode_line(cipher,decode_span,mode,rng)
def edit(a,b):
    prev=list(range(len(b)+1))
    for i,x in enumerate(a,1):
        cur=[i]
        for j,y in enumerate(b,1): cur.append(min(prev[j]+1,cur[j-1]+1,prev[j-1]+(x!=y)))
        prev=cur
    return prev[-1]
modes=("uniform","crypto","language")
results={m:dict(runs=0,letters=0,edits=0,exact_lines=0,no_path=0) for m in modes}; per_seed=[]
for seed in SEEDS:
    random.seed(seed); uniform_rng=random.Random(seed); local={m:dict(runs=0,letters=0,edits=0,exact_lines=0,no_path=0) for m in modes}
    for plain in test:
        tokens=mod.encrypt_naibbe(plain,mod.naibbe_tables,mod.placeholder_to_glyph,use_78=True)
        cipher=mod.respace_line(" ".join(tokens),mod.SPACE_REMOVAL_RATE)
        for mode in modes:
            pred=decode(cipher,mode,uniform_rng if mode=="uniform" else None); st=local[mode]; st["runs"]+=1; st["letters"]+=len(plain)
            if not pred: st["no_path"]+=1; st["edits"]+=len(plain)
            else: st["edits"]+=edit(plain,pred); st["exact_lines"]+=int(pred==plain)
    per_seed.append({"seed":seed,"results":local})
    for mode in modes:
        for k,v in local[mode].items(): results[mode][k]+=v
summary={m:{**v,"letter_error_rate":v["edits"]/v["letters"],"exact_line_rate":v["exact_lines"]/v["runs"]} for m,v in results.items()}
print(json.dumps({"design":"upstream dice respacing, 78-card deck, 3% ciphertext-space deletion; blind inverse sees ciphertext only",
"training":{"author":"Caesar","work":"De Bello Gallico","lines":len(train),"sha256":sha(TRAIN)},
"test":{"author":"Virgil","work":"Aeneid","lines":len(test),"sha256":sha(TEST)},
"source":{"upstream_commit":"5145f526b52741a6dca14201147f687e62c7162e","vendored_sha256":sha(SRC),"table_sha256":sha(TABLE)},
"seeds":SEEDS,"results":summary,"per_seed":per_seed,
"limitations":["Only uniquely invertible emitted token types are decoded.","Uniform samples complete valid segmentations with equal path probability using downstream path counts; crypto uses deck-probability path ranking; language uses Caesar-trained character trigrams.","Original plaintext word boundaries are not scored because upstream removes plaintext spaces.","3% deletion only; no inserted-space noise in this pilot."]},sort_keys=True,indent=2))
