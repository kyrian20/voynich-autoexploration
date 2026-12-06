# Rare-context predictive audit — 2026-12-06

Exploratory follow-up: include rare predecessor tokens and pool rare targets into UNK using training-only frequency <5. Five folds by numeric physical leaf modulo 5; P0 simple/subdivided numeric pages only; excludes fRos. Strict lowercase tokens; discarded ambiguous tokens can bridge gaps (limitation). Position bins first transition, last, middle. Hierarchical smoothing strength 20 fixed, no tuning. Gain ln(Pfull/Psuffix), positive favors full predecessor. No inference or external controls. Git blob 2a4533ab9bdfa85db9bad602d590978953055df1.

Results:
```json
{
  "rows": 3877,
  "folds": [
    {
      "rare": [
        1359,
        -9.348740047818943
      ],
      "common": [
        3728,
        -1258.1570517003995
      ],
      "all": [
        5087,
        -1267.505791748216
      ]
    },
    {
      "rare": [
        1799,
        -23.564158070440726
      ],
      "common": [
        5130,
        -1871.5083424910176
      ],
      "all": [
        6929,
        -1895.0725005614677
      ]
    },
    {
      "rare": [
        1192,
        -9.178644301820915
      ],
      "common": [
        3363,
        -1155.8237966064219
      ],
      "all": [
        4555,
        -1165.0024409082412
      ]
    },
    {
      "rare": [
        1817,
        -26.208667661995985
      ],
      "common": [
        4529,
        -1588.0695770091174
      ],
      "all": [
        6346,
        -1614.2782446711158
      ]
    },
    {
      "rare": [
        1425,
        -16.68330862147099
      ],
      "common": [
        3917,
        -1408.1025624521012
      ],
      "all": [
        5342,
        -1424.7858710735773
      ]
    }
  ]
}
```

Reproduce with Node.js, save source below as audit.js and run `node audit.js data/transcriptions/eva_zl3b.txt`.
```js
function calc(src){
const rows=[];for(const line of src.split("\n")){const m=line.match(/^<f(\d+)[rv]\d*\.\d+,[^>]*P0>\s*(.*)$/);if(!m)continue;const w=m[2].replace(/<[^>]*>/g,"").split(/[.,]/).filter(t=>/^[a-z]+$/.test(t));if(w.length<2)continue;rows.push([+m[1],w]);}
const folds=[];for(let f=0;f<5;f++){const freq=new Map(),base=new Map(),full=new Map();const inc=(map,k,y)=>{if(!map.has(k))map.set(k,new Map());let a=map.get(k);a.set(y,(a.get(y)||0)+1);};const train=rows.filter(([n])=>n%5!==f),test=rows.filter(([n])=>n%5===f);for(const [,w] of train)for(const t of w)freq.set(t,(freq.get(t)||0)+1);
const target=t=>freq.get(t)>=5?t:"<UNK>";for(const [,w] of train)for(let i=1;i<w.length;i++){const p=i===1?"first":i===w.length-1?"last":"mid",k=p+"|"+w[i-1].slice(-2),y=target(w[i]);inc(base,k,y);inc(full,k+"|"+w[i-1],y);}
const global=new Map();for(const [,w] of train)for(let i=1;i<w.length;i++){let y=target(w[i]);global.set(y,(global.get(y)||0)+1);}const total=[...global.values()].reduce((a,b)=>a+b,0),V=global.size+1;let groups={rare:[0,0],common:[0,0],all:[0,0]};for(const [,w] of test)for(let i=1;i<w.length;i++){const p=i===1?"first":i===w.length-1?"last":"mid",k=p+"|"+w[i-1].slice(-2),y=target(w[i]);const b=base.get(k)||new Map(),a=full.get(k+"|"+w[i-1])||new Map();const sum=m=>[...m.values()].reduce((x,z)=>x+z,0);const g=((global.get(y)||0)+1)/(total+V),pb=((b.get(y)||0)+20*g)/(sum(b)+20),pa=((a.get(y)||0)+20*pb)/(sum(a)+20);let d=Math.log(pa/pb);for(const group of ["all",(freq.get(w[i-1])||0)<5?"rare":"common"]){groups[group][0]++;groups[group][1]+=d;}}folds.push(groups);}return {rows:rows.length,folds};}
console.log(JSON.stringify(calc(require('fs').readFileSync(process.argv[2],'utf8')),null,2));
```
