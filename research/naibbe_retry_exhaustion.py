#!/usr/bin/env python3
"""Exact DP for probability that all 10,000 Naibbe bigram attempts are rejected."""
import argparse,csv,hashlib,json,math
from collections import defaultdict
from pathlib import Path
C=("alpha","beta1","beta2","beta3","gamma1","gamma2")
D=(28,14,11,11,7,7)
def load(p):
 raw=p.read_bytes()
 with p.open(newline="",encoding="utf-8-sig") as f: rows=list(csv.DictReader(f))
 m={r["code"]:r["glyphs"] for r in rows}
 a=tuple(sorted({r["code"].rsplit("_",1)[-1] for r in rows}))
 return m,a,hashlib.sha256(raw).hexdigest(),len(rows)
def bad_pairs(m,a,x,y):
 u={v for k,v in m.items() if k.startswith("unigram_")}
 p={(c,z):m[f"prefix_{c}_{z}"] for c in C for z in a}
 s={(c,z):m[f"suffix_{c}_{z}"] for c in C for z in a}
 cat=defaultdict(set)
 for c in C:
  for z in a:
   for d in C:
    for w in a: cat[p[c,z]+s[d,w]].add((c,z,d,w))
 return {(c,d) for c in C for d in C if p[c,x]+s[d,y] in u or len(cat[p[c,x]+s[d,y]])!=1}
def cycle(bad,n):
 states={D:1.0}
 for _ in range(n):
  nxt=defaultdict(float)
  for rem,prob in states.items():
   total=sum(rem)
   for i,ci in enumerate(C):
    if not rem[i]: continue
    for j,cj in enumerate(C):
     if (ci,cj) not in bad: continue
     second=rem[j]-(i==j)
     if second<=0: continue
     q=prob*rem[i]/total*second/(total-1)
     v=list(rem);v[i]-=1;v[j]-=1;nxt[tuple(v)]+=q
  states=nxt
  if not states:return 0.0
 return math.fsum(states.values())
def calc(m,a,pair):
 bad=bad_pairs(m,a,*pair); full,rem=divmod(10000,39)
 p39=cycle(bad,39);p16=cycle(bad,rem)
 logp=full*math.log(p39) + math.log(p16) if p39>0 and p16>0 else float("-inf")
 return {"pair":pair,"rejected_class_pairs":len(bad),"full_78_card_decks":full,"final_partial_deck_attempts":rem,"p_39_rejects_one_deck":p39,"p_16_rejects_final_deck":p16,"log_p_all_10000_rejected":logp,"p_all_10000_rejected":math.exp(logp) if logp>-745 else 0.0,"method":"Exact DP over remaining counts of six card classes; 39 disjoint ordered pairs per independently shuffled 78-card deck."}
def main():
 ap=argparse.ArgumentParser();ap.add_argument("--mapping",default="research/vendor/naibbe-tables-5145f526.csv");ap.add_argument("--pair",default="ue");ap.add_argument("--output",default="naibbe-10000-retry-exhaustion.json");z=ap.parse_args()
 m,a,h,n=load(Path(z.mapping));r=calc(m,a,z.pair);r.update(mapping_sha256=h,mapping_rows=n,alphabet="".join(a),total_attempts=10000,deck=dict(zip(C,D)))
 Path(z.output).write_text(json.dumps(r,indent=2,sort_keys=True)+"\n");print(json.dumps(r,indent=2,sort_keys=True))
if __name__=="__main__":main()
