# Naibbe concatenation audit — 2026-12-14
Category: direct text recovery. No EXP ID. Exhaustive unweighted prefix × suffix Cartesian product, excluding unigram collisions as in contextual report. Input pinned commit 5145f526b52741a6dca14201147f687e62c7162e, blob 5cd34fb81d80faf3b4d57dbf1719c05ffde25302. Counts distinct plaintext bigrams per ciphertext string. No reserved folios or language controls. Not actual weighted deck probabilities; prior overlap not exhaustively checked; license not verified, no table redistributed. F04 not rerun. Results executed in JS:
```json
{
  "pairs": 19044,
  "excluded": 131,
  "distinct": 18810,
  "ambiguous": 99,
  "hist": {
    "1": 18711,
    "2": 95,
    "3": 4
  }
}
```
Reproduce with node audit.js naibbe_tables.csv:
```js
function audit(s){const g={unigram:[],prefix:[],suffix:[]};for(const row of s.replace(/^\uFEFF/,'').trim().split(/\r?\n/).slice(1)){const [k,v]=row.split(',');const [kind,variant,l]=k.split('_');g[kind].push([v,l]);}const u=new Set(g.unigram.map(x=>x[0])),m=new Map();let excluded=0;for(const [p,a] of g.prefix)for(const [q,b] of g.suffix){const w=p+q;if(u.has(w)){excluded++;continue;}if(!m.has(w))m.set(w,new Set());m.get(w).add(a+b);}const hist={};let ambiguous=0;for(const v of m.values()){hist[v.size]=(hist[v.size]||0)+1;if(v.size>1)ambiguous++;}return {pairs:g.prefix.length*g.suffix.length,excluded,distinct:m.size,ambiguous,hist};}
console.log(JSON.stringify(audit(require('fs').readFileSync(process.argv[2],'utf8')),null,2));
```
