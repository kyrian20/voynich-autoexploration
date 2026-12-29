#!/usr/bin/env python3
"""Exploratory two-predecessor residual pilot; consumes frozen inputs.json."""
import json, hashlib, math, collections, random, argparse
from pathlib import Path
ALPHA=.1; TAU=20.; GRID=(0,.01,.025,.05,.1,.25,.5,1)
SEED=20261230

def bucket(group):
    return int(hashlib.sha256(group.encode()).hexdigest()[:8],16)%5

class Model:
    def __init__(self, rows, cap=2000):
        vc=collections.Counter(w for r in rows for w in r["tokens"])
        order=sorted(vc,key=lambda w:(-vc[w],w))
        self.v=set(order if cap is None else order[:cap])
        self.events=sorted(self.v)+["<UNK>"]
        self.uni=collections.Counter()
        self.tabs=[collections.defaultdict(collections.Counter) for _ in range(3)]
        self.tots=[collections.Counter() for _ in range(3)]
        self.n=0
        for row in rows:
            t=row["tokens"]
            for i in range(2,len(t)):
                a,b,y=t[i-2:i+1]; yy=self.map(y)
                self.uni[yy]+=1; self.n+=1
                for k,key in enumerate(self.keys(a,b)):
                    self.tabs[k][key][yy]+=1; self.tots[k][key]+=1
    def map(self,w): return w if w in self.v else "<UNK>"
    def keys(self,a,b):
        return ((b[0],b[-1],len(b)),self.map(b),(self.map(a),self.map(b)))
    def probs(self,a,b,y):
        yy=self.map(y); p=(self.uni[yy]+ALPHA)/(self.n+ALPHA*len(self.events))
        out=[p]
        for k,key in enumerate(self.keys(a,b)):
            raw=(self.tabs[k].get(key,{}).get(yy,0)+TAU*p)/(self.tots[k][key]+TAU)
            w=self.weights[k]; p=(1-w)*p+w*raw; out.append(p)
        return out
    def calibrate(self,dev):
        self.weights=[0.,0.,0.]; self.dev_scores=[]
        for k in range(3):
            vals=[]
            for row in dev:
                t=row["tokens"]
                for i in range(2,len(t)):
                    a,b,y=t[i-2:i+1]; parent=self.probs(a,b,y)[k]
                    key=self.keys(a,b)[k]; yy=self.map(y)
                    raw=(self.tabs[k][key].get(yy,0)+TAU*parent)/(self.tots[k][key]+TAU)
                    vals.append((parent,raw))
            best=(float("inf"),0)
            for w in GRID:
                loss=-sum(math.log2((1-w)*p+w*q) for p,q in vals)/len(vals)
                if (loss,w)<best: best=(loss,w)
            self.weights[k]=best[1]
            self.dev_scores.append({"layer":k+1,"weight":best[1],"development_bits":best[0]})
    def score(self,rows):
        losses=[0.]*4; groups=collections.defaultdict(lambda:[0.]*5); n=0
        for row in rows:
            t=row["tokens"]
            for i in range(2,len(t)):
                ps=self.probs(t[i-2],t[i-1],t[i])
                for j,p in enumerate(ps):
                    v=-math.log2(p); losses[j]+=v; groups[row["group"]][j]+=v
                groups[row["group"]][4]+=1; n+=1
        gains=[]
        rng=random.Random(SEED)
        for _ in range(2000):
            sampled=[rng.choice(list(groups.values())) for _ in groups]
            gains.append(sum(g[2]-g[3] for g in sampled)/sum(g[4] for g in sampled))
        gains.sort()
        return {"transitions":n,"test_groups":len(groups),
                "loss_bits_U_edge_identity_pair":[v/n for v in losses],
                "gain_pair_identity_vs_one_predecessor":(losses[2]-losses[3])/n,
                "paired_group_bootstrap_95":[gains[49],gains[1949]]}

def main():
    parser=argparse.ArgumentParser()
    parser.add_argument("--inputs",default=str(Path(__file__).with_name("inputs.json")))
    args=parser.parse_args()
    data=json.loads(Path(args.inputs).read_text())
    out={"status":"EXPLORATORY_NOT_CONFIRMATORY","seed":SEED,"grid":GRID,"tau":TAU,"alpha":ALPHA,"results":[]}
    for src in data["sources"]:
        if src["label"] not in ("ZL3b_split","IT2a_split","Latin_Caesar_218","Italian_Dante_1012"): continue
        rows=src["records"]
        train=[r for r in rows if bucket(r["group"])>=2]
        dev=[r for r in rows if bucket(r["group"])==1]
        test=[r for r in rows if bucket(r["group"])==0]
        model=Model(train); model.calibrate(dev); result=model.score(test)
        result.update({"label":src["label"],"weights":model.weights,"development":model.dev_scores})
        out["results"].append(result)
    print(json.dumps(out,indent=2))
if __name__=="__main__": main()
