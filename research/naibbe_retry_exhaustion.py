#!/usr/bin/env python3
"""Exact integer-DP for exhaustion of all 10,000 Naibbe v2 bigram attempts."""
import argparse,csv,hashlib,json,math
from collections import defaultdict
from fractions import Fraction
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
def cycle_count(bad,n):
 # Integer multiplicities: every ordered physical-card permutation is equally likely.
 states={D:1}
 for _ in range(n):
  nxt=defaultdict(int)
  for rem,count in states.items():
   for i,ci in enumerate(C):
    if not rem[i]: continue
    for j,cj in enumerate(C):
     if (ci,cj) not in bad: continue
     ways=rem[i]*(rem[j]-(i==j))
     if ways<=0: continue
     v=list(rem);v[i]-=1;v[j]-=1;nxt[tuple(v)]+=count*ways
  states=nxt
  if not states:return 0
 return sum(states.values())
def falling(n,k):
 r=1
 for x in range(n-k+1,n+1):r*=x
 return r
def calc(m,a,pair):
 bad=bad_pairs(m,a,*pair); full,rem=divmod(10000,39)
 n39=cycle_count(bad,39); n16=cycle_count(bad,rem)
 p39=Fraction(n39,math.factorial(78));p16=Fraction(n16,falling(78,2*rem))
 if n39==0: logp=float("-inf"); ptotal=0.0
 elif n16==0: logp=float("-inf");ptotal=0.0
 else:
  logp=full*(math.log(n39)-math.lgamma(79))+math.log(n16)-math.log(falling(78,2*rem))
  ptotal=math.exp(logp) if logp>-745 else 0.0
 return {"pair":pair,"rejected_class_pairs":len(bad),"full_78_card_decks":full,"final_partial_deck_attempts":rem,"p39_exact_numerator":n39,"p39_exact_denominator":math.factorial(78),"p_39_rejects_one_deck":float(p39),"p16_exact_numerator":n16,"p16_exact_denominator":falling(78,2*rem),"p_16_rejects_final_deck":float(p16),"log_p_all_10000_rejected":logp,"p_all_10000_rejected":ptotal,"impossible_to_reject_all_39_attempts_in_one_deck":n39==0,"method":"Exact integer DP over remaining counts of six card classes; transition multiplicities count physical ordered card draws, eliminating floating-point underflow."}
def main():
 ap=argparse.ArgumentParser()
 ap.add_argument("--mapping",default="research/vendor/naibbe-tables-5145f526.csv")
 ap.add_argument("--pair",default="ue")
 ap.add_argument("--all-pairs",action="store_true")
 ap.add_argument("--output",default="naibbe-10000-retry-exhaustion.json")
 z=ap.parse_args()
 m,a,h,n=load(Path(z.mapping))
 pairs=[x+y for x in a for y in a] if z.all_pairs else [z.pair]
 if any(len(p)!=2 or any(c not in a for c in p) for p in pairs):
  raise SystemExit("pair must contain two letters in the pinned 23-letter alphabet")
 results=[calc(m,a,p) for p in pairs]
 summary={"mapping_sha256":h,"mapping_rows":n,"alphabet":"".join(a),"alphabet_size":len(a),"pairs_tested":len(results),"pairs_with_nonzero_39_rejection_probability":[r["pair"] for r in results if r["p39_exact_numerator"]>0],"pairs_where_39_rejections_are_impossible":[r["pair"] for r in results if r["p39_exact_numerator"]==0],"all_pairs_39_rejection_impossible":all(r["p39_exact_numerator"]==0 for r in results),"total_attempts":10000,"deck":dict(zip(C,D)),"results":results}
 Path(z.output).write_text(json.dumps(summary,indent=2,sort_keys=True)+"\\n")
 print(json.dumps({k:v for k,v in summary.items() if k!="results"},indent=2,sort_keys=True))
if __name__=="__main__":main()
