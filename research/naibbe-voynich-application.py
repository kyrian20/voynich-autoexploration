#!/usr/bin/env python3
"""Exploratory blind application of pinned Naibbe inverse to EVA Voynich tokens.
This is a falsification probe, not a claimed decipherment."""
import importlib.util, json, math, pathlib, re
from collections import Counter, defaultdict
ROOT=pathlib.Path(__file__).resolve().parents[1]
SRC=ROOT/"research/vendor/naibbe-v2-5145f526.py"
TRAIN=ROOT/"data/reference_corpora/latin/caesar_de_bello_gallico_latin.txt"
EVA=ROOT/"data/transcriptions/eva_zl3b.txt"
spec=importlib.util.spec_from_file_location("naibbe_pinned",SRC)
mod=importlib.util.module_from_spec(spec); spec.loader.exec_module(mod)
def read_training():
    rows=[]
    for line in TRAIN.read_text(encoding="utf-8",errors="replace").splitlines():
        s=mod.clean_line(line)
        if 35<=len(s)<=220 and len(set(s))>8 and set(s)<=set(mod.ALPHABET): rows.append(s)
    return rows[:500]
tri=Counter(); bi=Counter(); alphabet=set(mod.ALPHABET)|{"$"}
for s in read_training():
    x="^^"+s+"$"
    for i in range(2,len(x)): tri[x[i-2:i+1]]+=1; bi[x[i-2:i]]+=1
def lm(ctx,c): return math.log((tri[ctx[-2:]+c]+.25)/(bi[ctx[-2:]]+.25*len(alphabet)))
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
def decode_word(word,mode):
    n=len(word); dp=[{} for _ in range(n+1)]; dp[0]["^^"]=(0.0,"")
    for i in range(n):
        for ctx,(score,out) in list(dp[i].items()):
            for token,opts in inv.items():
                if not word.startswith(token,i): continue
                j=i+len(token)
                for plain,lp in opts:
                    sc=score+(lp if mode=="crypto" else 0.0); nc=ctx
                    for ch in plain:
                        if mode=="language": sc+=lm(nc,ch)
                        nc=(nc+ch)[-2:]
                    old=dp[j].get(nc); cand=(sc,out+plain)
                    if old is None or sc>old[0] or (sc==old[0] and cand[1]<old[1]): dp[j][nc]=cand
    vals=list(dp[n].values())
    return max(vals,key=lambda x:(x[0],x[1]))[1] if vals else None
records=[]; current=None
for raw in EVA.read_text(encoding="utf-8",errors="replace").splitlines():
    m=re.match(r"^<(f\\d+[rv]\\d*)\\.(\\d+),([^>]*)>\\s*(.*)$",raw)
    if not m: continue
    folio,line_no,flags,body=m.groups()
    if "P0" not in flags: continue
    tokens=re.findall(r"(?<![A-Za-z])[a-z]+(?![A-Za-z])",re.sub(r"<[^>]*>|[{}\\[\\]]"," ",body.lower()))
    tokens=[t for t in tokens if t]
    if len(tokens)>=3: records.append({"folio":folio,"line":int(line_no),"tokens":tokens})
# A fixed small sample from the first 40 eligible P0 lines, preserving order.
sample=records[:40]
modes=("uniform","crypto","language")
out=[]
for row in sample:
    words={}
    for mode in modes:
        decoded=[decode_word(w,mode) for w in row["tokens"]]
        words[mode]=decoded
    out.append({"folio":row["folio"],"line":row["line"],"eva":" ".join(row["tokens"]),
                "uniform":" ".join(x if x is not None else "?" for x in words["uniform"]),
                "crypto":" ".join(x if x is not None else "?" for x in words["crypto"]),
                "language":" ".join(x if x is not None else "?" for x in words["language"]),
                "decodable_fraction":sum(x is not None for x in words["crypto"])/len(row["tokens"])})
print(json.dumps({"task":"apply Naibbe v2 blind inverse to actual EVA P0 lines",
 "upstream_commit":"5145f526b52741a6dca14201147f687e62c7162e",
 "training":"500 Caesar De bello Gallico lines; no Voynich tuning",
 "sample_lines":len(sample),"unique_inverse_glyph_tokens":len(inv),
 "coverage":sum(sum(x is not None for x in (decode_word(w,"crypto"),)) for r in sample for w in r["tokens"])/max(1,sum(len(r["tokens"]) for r in sample)),
 "results":out,
 "limitations":["Naibbe is a proposed cipher model, not an established Voynich encoding.",
 "Only uniquely invertible emitted glyph tokens are admitted; ambiguous and unmatched material becomes ?. ",
 "Language ranking is trained only on Caesar and resets at EVA word boundaries.",
 "No spaces, word meanings, images, or folio labels were used as cribs.",
 "A plausible-looking output is not evidence without held-out plaintext recovery and independent validation."]},ensure_ascii=False,indent=2))
