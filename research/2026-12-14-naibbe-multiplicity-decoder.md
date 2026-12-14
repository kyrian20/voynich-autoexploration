# Naibbe multiplicity decoder — 2026-12-14
Category: direct text recovery. No EXP ID. Question: does multiplicity of table pairs improve decoding over uniform candidate selection? Uniform admissible table-pair prior, not actual deck or language prior. Source commit 5145f526b52741a6dca14201147f687e62c7162e, blob 5cd34fb81d80faf3b4d57dbf1719c05ffde25302. No held-out folios, no F04 rerun, no language controls. Prior reports reviewed partially; historical overlap not exhaustively excluded. Executed JS result:
```json
{
  "n": 18913,
  "distinct": 18810,
  "ambiguous": 99,
  "unequalMultiplicity": 0,
  "uniformCandidateExpectedCorrect": 18810,
  "mapCorrect": 18810,
  "mapAccuracy": 0.9945540104689896,
  "uniformAccuracy": 0.9945540104689896
}
```
Reproduce: node audit.js naibbe_tables.csv
```js
function audit(s){const g={unigram:[],prefix:[],suffix:[]};for(const row of s.replace(/^\uFEFF/,'').trim().split(/\r?\n/).slice(1)){const [k,v]=row.split(',');const [kind,variant,l]=k.split('_');g[kind].push([v,l]);}const u=new Set(g.unigram.map(x=>x[0])),m=new Map();for(const [p,a] of g.prefix)for(const [q,b] of g.suffix){const w=p+q;if(u.has(w))continue;if(!m.has(w))m.set(w,new Map());const z=m.get(w);z.set(a+b,(z.get(a+b)||0)+1);}let n=0,uniform=0,map=0,amb=0,improved=0;for(const z of m.values()){const v=[...z.values()],t=v.reduce((a,b)=>a+b,0);n+=t;uniform+=t/v.length;map+=Math.max(...v);if(v.length>1){amb++;if(new Set(v).size>1)improved++;}}return {n,distinct:m.size,ambiguous:amb,unequalMultiplicity:improved,uniformCandidateExpectedCorrect:uniform,mapCorrect:map,mapAccuracy:map/n,uniformAccuracy:uniform/n};}
console.log(JSON.stringify(audit(require('fs').readFileSync(process.argv[2],'utf8')),null,2));
```
