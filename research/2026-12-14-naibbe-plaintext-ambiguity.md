# Naibbe plaintext-specific ambiguity — 2026-12-14
Category: direct text recovery. No EXP ID. New diagnostic: conditional ambiguity by plaintext bigram, not global average. Input commit 5145f526b52741a6dca14201147f687e62c7162e, Git blob 5cd34fb81d80faf3b4d57dbf1719c05ffde25302. MIT LICENSE blob 6570cbe139bc3530b7d5f6f73d9aa8bc796950e5 (software license; no source tables redistributed). Counts unweighted admissible table pairs; numerator counts distinct ambiguous strings per plaintext bigram. No language controls, no held-out folios, F04 not rerun. Prior overlap not exhaustively excluded. Results executed in JS:
```json
{
  "bigrams": 529,
  "affected": 118,
  "unaffected": 411,
  "max": {
    "b": "my",
    "n": 36,
    "amb": 10
  },
  "top": [
    {
      "b": "my",
      "n": 36,
      "amb": 10
    },
    {
      "b": "mq",
      "n": 36,
      "amb": 8
    },
    {
      "b": "mb",
      "n": 36,
      "amb": 6
    },
    {
      "b": "mt",
      "n": 34,
      "amb": 5
    },
    {
      "b": "dy",
      "n": 36,
      "amb": 5
    },
    {
      "b": "dr",
      "n": 36,
      "amb": 4
    },
    {
      "b": "dv",
      "n": 36,
      "amb": 4
    },
    {
      "b": "ev",
      "n": 36,
      "amb": 4
    },
    {
      "b": "ty",
      "n": 36,
      "amb": 4
    },
    {
      "b": "ms",
      "n": 34,
      "amb": 3
    },
    {
      "b": "mn",
      "n": 35,
      "amb": 3
    },
    {
      "b": "ta",
      "n": 35,
      "amb": 3
    }
  ],
  "zeroAdmissible": 0
}
```
Reproduce: node audit.js naibbe_tables.csv
```js
function audit(s){const g={unigram:[],prefix:[],suffix:[]};for(const row of s.replace(/^\uFEFF/,'').trim().split(/\r?\n/).slice(1)){const [k,v]=row.split(',');const [kind,variant,l]=k.split('_');g[kind].push([v,l]);}const u=new Set(g.unigram.map(x=>x[0])),m=new Map(),all=new Map();for(const [p,a] of g.prefix)for(const [q,b] of g.suffix){const w=p+q;if(u.has(w))continue;if(!m.has(w))m.set(w,new Set());m.get(w).add(a+b);all.set(a+b,(all.get(a+b)||0)+1);}const risk=new Map();for(const v of m.values())if(v.size>1)for(const b of v)risk.set(b,(risk.get(b)||0)+1);const rows=[...all].map(([b,n])=>({b,n,amb:risk.get(b)||0})).sort((a,b)=>b.amb/b.n-a.amb/a.n||a.b.localeCompare(b.b));return {bigrams:rows.length,affected:rows.filter(x=>x.amb).length,unaffected:rows.filter(x=>!x.amb).length,max:rows[0],top:rows.slice(0,12),zeroAdmissible:23*23-rows.length};}
console.log(JSON.stringify(audit(require('fs').readFileSync(process.argv[2],'utf8')),null,2));
```
