# Naibbe ambiguity graph — 2026-12-14
Category: direct text recovery. Exploratory, no EXP ID. Question: which plaintext bigrams are connected by shared admissible ciphertexts? This identifies independent ambiguity groups for future language-prior evaluation, not a translation. Source commit 5145f526b52741a6dca14201147f687e62c7162e, blob 5cd34fb81d80faf3b4d57dbf1719c05ffde25302. Prior documents reviewed partially; historical duplication not exhaustively excluded. No held-out folios or F04 rerun. Unweighted graph, unigram collisions excluded. Executed result:
```json
{
  "ambiguous": 99,
  "affected": 118,
  "components": [
    56,
    7,
    5,
    4,
    4,
    4,
    4,
    4,
    4,
    3,
    3,
    3,
    3,
    2,
    2,
    2,
    2,
    2,
    2,
    2
  ],
  "sameFirst": 0
}
```
Reproduce: node audit.js naibbe_tables.csv
```js
function audit(s){const g={unigram:[],prefix:[],suffix:[]};for(const row of s.replace(/^\uFEFF/,'').trim().split(/\r?\n/).slice(1)){const [k,v]=row.split(',');const [kind,variant,l]=k.split('_');g[kind].push([v,l]);}const u=new Set(g.unigram.map(x=>x[0])),m=new Map();for(const [p,a] of g.prefix)for(const [q,b] of g.suffix){const w=p+q;if(u.has(w))continue;if(!m.has(w))m.set(w,new Set());m.get(w).add(a+b);}const edges=new Map();for(const z of m.values())if(z.size>1)for(const a of z){if(!edges.has(a))edges.set(a,new Set());for(const b of z)if(a!==b)edges.get(a).add(b);}const seen=new Set(),sizes=[];for(const a of edges.keys()){if(seen.has(a))continue;let stack=[a],n=0;seen.add(a);while(stack.length){let b=stack.pop();n++;for(const c of edges.get(b))if(!seen.has(c)){seen.add(c);stack.push(c);}}sizes.push(n);}return {ambiguous:[...m.values()].filter(z=>z.size>1).length,affected:edges.size,components:sizes.sort((a,b)=>b-a),sameFirst:[...m.values()].filter(z=>z.size>1&&new Set([...z].map(x=>x[0])).size===1).length};}
console.log(JSON.stringify(audit(require('fs').readFileSync(process.argv[2],'utf8')),null,2));
```
