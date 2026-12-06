# Suffix length audit — 2026-12-06
Exploratory follow-up to rare-context predictive audit. Numeric physical leaf modulo five; P0 only; fRos excluded. Invalid tokens retained as barriers, comma treated as separator (uncertain). Training-only target frequency threshold 5, smoothing 20, nested suffix models 0–4 EVA characters, position baseline. No shuffle or external controls yet; no inference. Git blob 2a4533ab9bdfa85db9bad602d590978953055df1. Loss in nats, lower better. 

```json
[
  {
    "f": 0,
    "count": 4971,
    "loss": [
      24100.82035649655,
      24828.038711566067,
      26809.486931749034,
      29114.912720867444,
      31511.295008911147
    ]
  },
  {
    "f": 1,
    "count": 6760,
    "loss": [
      32279.454335401,
      33125.765289361785,
      35753.77544960442,
      38934.65424067479,
      42245.99610737771
    ]
  },
  {
    "f": 2,
    "count": 4445,
    "loss": [
      21224.376244171777,
      21712.511142543975,
      23310.414131883947,
      25260.91646156361,
      27264.850335989373
    ]
  },
  {
    "f": 3,
    "count": 6199,
    "loss": [
      28702.017161447133,
      29604.91132029825,
      31933.841048996015,
      34559.88504010171,
      37234.27824069099
    ]
  },
  {
    "f": 4,
    "count": 5222,
    "loss": [
      24700.72501444152,
      25451.456360472323,
      27304.75037194921,
      29675.909729930165,
      32106.10331381127
    ]
  }
]
```

Reproduce: save as audit.js, run node audit.js data/transcriptions/eva_zl3b.txt.
```js
function audit(src){const rows=[];for(const line of src.split("\n")){const m=line.match(/^<f(\d+)[rv]\d*\.\d+,[^>]*P0>\s*(.*)$/);if(!m)continue;const w=m[2].replace(/<[^>]*>/g,"").split(/[.,]/).map(t=>/^[a-z]+$/.test(t)?t:null);if(w.length>1)rows.push([+m[1],w]);}let out=[];for(let f=0;f<5;f++){const freq=new Map(),global=new Map(),maps=Array.from({length:5},()=>new Map());const inc=(m,k)=>m.set(k,(m.get(k)||0)+1);const train=rows.filter(([n])=>n%5!==f),test=rows.filter(([n])=>n%5===f);for(const [,w] of train)for(const t of w)if(t)inc(freq,t);const target=t=>(freq.get(t)||0)>=5?t:"UNK";const key=(w,i,k)=> (i===1?"first":i===w.length-1?"last":"mid")+"|"+(k?w[i-1].slice(-k):"");const visit=(rs,fn)=>{for(const [,w] of rs)for(let i=1;i<w.length;i++)if(w[i-1]&&w[i])fn(w,i,target(w[i]));};let n=0;visit(train,(w,i,y)=>{inc(global,y);n++;for(let k=0;k<5;k++){const a=key(w,i,k);inc(maps[k],a);inc(maps[k],a+"|"+y);}});let count=0,loss=[0,0,0,0,0];visit(test,(w,i,y)=>{count++;let p=((global.get(y)||0)+1)/(n+global.size+1);for(let k=0;k<5;k++){let a=key(w,i,k);p=((maps[k].get(a+"|"+y)||0)+20*p)/((maps[k].get(a)||0)+20);loss[k]-=Math.log(p);}});out.push({f,count,loss});}return out;}
console.log(JSON.stringify(audit(require('fs').readFileSync(process.argv[2],'utf8')),null,2));
```
