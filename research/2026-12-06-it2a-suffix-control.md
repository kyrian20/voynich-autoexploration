# IT2a suffix control — 2026-12-06
Exploratory cross-transcription sensitivity; not independent manuscript evidence. Corpus blob 4d6d3f2537b1f507a257529b49c94af7d6e03446. P0 numeric leaves, barriers for invalid tokens, commas split, inline tags stripped (may merge tokens across illustration gaps). Fold leaf modulo 5. Training-only target threshold 5. Both position and suffix levels use 2500 pseudo-counts. 39 training-only permutations per fold within leaf, position and previous-token length; test unchanged. This is a training-context ablation, not an exact permutation significance test. Seed 20261206. No new EXP ID.
Results (nats per transition):
```json
{
  "lines": 3880,
  "out": [
    {
      "f": 0,
      "n": 5187,
      "real": 0.06075330326727269,
      "min": 0.0016665897010057725,
      "max": 0.010468627242002869,
      "mean": 0.007116459891240827,
      "exceed": 0
    },
    {
      "f": 1,
      "n": 6990,
      "real": 0.061067018489310454,
      "min": 0.007579494021381525,
      "max": 0.019615464271102515,
      "mean": 0.012663599499712571,
      "exceed": 0
    },
    {
      "f": 2,
      "n": 4641,
      "real": 0.07428166483898849,
      "min": 0.011200287532121963,
      "max": 0.023185739547909322,
      "mean": 0.017771199484692014,
      "exceed": 0
    },
    {
      "f": 3,
      "n": 6445,
      "real": 0.06490984701807494,
      "min": 0.011524680435915154,
      "max": 0.022692046215676828,
      "mean": 0.016662263980333165,
      "exceed": 0
    },
    {
      "f": 4,
      "n": 5425,
      "real": 0.0534015463722434,
      "min": 0.0048036818818148795,
      "max": 0.016800694618178638,
      "mean": 0.011282566065625544,
      "exceed": 0
    }
  ]
}
```
Reproduce with Node.js: save following as audit.js, run node audit.js data/transcriptions/eva_it2a.txt.
```js
function audit(src){const rows=[];for(const line of src.split("\n")){const m=line.match(/^<f(\d+)[rv]\d*\.\d+,[^>]*P0>\s*(.*)$/);if(!m)continue;const w=m[2].replace(/<[^>]*>/g,"").split(/[.,]/).map(t=>/^[a-z]+$/.test(t)?t:null);if(w.length>1)rows.push([+m[1],w]);}let out=[];let seed=20261206;const rnd=()=>((seed=(Math.imul(seed,1664525)+1013904223)>>>0)/4294967296);const inc=(m,k)=>m.set(k,(m.get(k)||0)+1);for(let f=0;f<5;f++){const freq=new Map(),g=new Map(),p=new Map();let n=0;for(const [leaf,w] of rows)if(leaf%5!==f)for(const t of w)if(t)inc(freq,t);const target=t=>(freq.get(t)||0)>=5?t:"UNK";const train=[],test=[];for(const [leaf,w] of rows)for(let i=1;i<w.length;i++)if(w[i-1]&&w[i]){const pos=i===1?"first":i===w.length-1?"last":"mid";const a=[leaf,pos,w[i-1].slice(-2),target(w[i]),w[i-1].length];(leaf%5===f?test:train).push(a);}for(const [,pos,,y] of train){inc(g,y);inc(p,pos);inc(p,pos+"|"+y);n++;}const groups=new Map();for(let i=0;i<train.length;i++){const [l,pos,,,len]=train[i];const k=l+"|"+pos+"|"+len;if(!groups.has(k))groups.set(k,[]);groups.get(k).push(i);}const score=(shuffle)=>{const s=train.map(a=>a[2]);if(shuffle)for(const ids of groups.values())for(let j=ids.length-1;j>0;j--){const k=Math.floor(rnd()*(j+1));[s[ids[j]],s[ids[k]]]=[s[ids[k]],s[ids[j]]];}const c=new Map();for(let i=0;i<train.length;i++){const [,pos,,y]=train[i],k=pos+"|"+s[i];inc(c,k);inc(c,k+"|"+y);}let gain=0;for(const [,pos,suf,y] of test){const base=((p.get(pos+"|"+y)||0)+2500*((g.get(y)||0)+1)/(n+g.size+1))/((p.get(pos)||0)+2500);const k=pos+"|"+suf;const pred=((c.get(k+"|"+y)||0)+2500*base)/((c.get(k)||0)+2500);gain+=Math.log(pred/base);}return gain/test.length;};const real=score(false),nulls=Array.from({length:39},()=>score(true));out.push({f,n:test.length,real,min:Math.min(...nulls),max:Math.max(...nulls),mean:nulls.reduce((a,b)=>a+b,0)/nulls.length,exceed:nulls.filter(x=>x>=real).length});}return {lines:rows.length,out};}
console.log(JSON.stringify(audit(require('fs').readFileSync(process.argv[2],'utf8')),null,2));
```
Limits: same manuscript, retrospective protocol, 39 not 999 permutations, no bifolio grouping, parser strips tags. Next: preserve illustration gaps and compare length-conditioned baseline with suffix model under bifolio grouping.
