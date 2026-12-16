# F04 barrier regression, 2026-12-16
Category: audit, engineering only; no EXP ID or completed scientific experiment. First 500 source lines, blob 2a4533ab9bdfa85db9bad602d590978953055df1. Conservative reset on every nonmatching record; require consecutive numeric loci and same page. This may discard valid pairs; no significance or position-matched null, no held-out inference. Naibbe not evaluated.

Results: {"within":{"n":1241,"r":0.05986161095302483},"between":{"n":196,"r":-0.05085543042937409}}; six synthetic tests passed.

Reproduce with Node: save below as f04-regression.js, run `node f04-regression.js data/transcriptions/eva_zl3b.txt`.
```js
function pairs(s){let a=[],b=[],prev=null;for(const line of s.split(/\r?\n/)){const m=line.match(/^<(f\d+[rv]\d*)\.(\d+),[^>]*P0>\s*(.*)$/);if(!m){prev=null;continue}let t=m[3].replace(/<[%$]>/g,'').replace(/<![^>]*>|<->|,/g,'.!.').split('.').map(x=>/^[a-z]+$/.test(x)?x.length:null);for(let i=1;i<t.length;i++)if(t[i-1]!=null&&t[i]!=null)a.push([t[i-1],t[i]]);if(prev&&prev.page===m[1]&&prev.num+1===+m[2]&&prev.last!=null&&t[0]!=null)b.push([prev.last,t[0]]);prev={page:m[1],num:+m[2],last:t.at(-1)}}return {a,b}}
function stat(p){let n=p.length,x=0,y=0,xx=0,yy=0,xy=0;for(const [u,v] of p){x+=u;y+=v;xx+=u*u;yy+=v*v;xy+=u*v}return {n,r:(n*xy-x*y)/Math.sqrt((n*xx-x*x)*(n*yy-y*y))}}
const tests=[["<f1r.1,P0> aa.<!x>.bbb",0,0],["<f1r.1,P0> aa,bbb",0,0],["<f1r.1,P0> aa.bbb\n<f1r.2,P0> c.dd",2,1],["<f1r.1,P0> aa\n<f1r.3,P0> bbb",0,0],["<f1r.1,P0> aa\n<f1r.2,X0> z\n<f1r.3,P0> bbb",0,0],["<f1r.1,P0> aa\n<f2r.2,P0> bbb",0,0]];
for(const [x,a,b] of tests){const p=pairs(x);if(p.a.length!==a||p.b.length!==b)throw Error('test failed')}
const p=pairs(require('fs').readFileSync(process.argv[2],'utf8').split(/\r?\n/).slice(0,500).join('\n'));console.log({within:stat(p.a),between:stat(p.b)});
```
