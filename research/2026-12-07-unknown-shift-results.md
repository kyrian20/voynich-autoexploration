# Unknown shift recovery — results
Category: direct recovery; no EXP. Frozen protocol: 5c194b101a246dfe48df6d3e9067876a348d6216. Corpus blobs verified against previous report; source identity inherited, not independently reverified. Executed in JS runtime. Scores indexed by inverse shift. Dictionary 0 Latin, 1 Italian.
```json
[
  {
    "sha": "5c97ce10bcc81960dccd440b7a6fefd97b3d4626",
    "key": 7,
    "results": [
      {
        "dictionary": 0,
        "calN": 758,
        "scores": [
          0,
          0,
          0,
          1,
          0,
          0,
          0,
          370,
          0,
          0,
          1,
          0,
          0,
          0,
          0,
          0,
          0,
          0,
          0,
          0,
          0,
          0,
          0,
          0,
          0,
          0
        ],
        "w": [
          7
        ],
        "counts": {
          "n": 2982,
          "unique": 1282,
          "ambiguous": 14,
          "wrongUnique": 2,
          "wrongAmbiguous": 0,
          "zero": 1684
        }
      },
      {
        "dictionary": 1,
        "calN": 758,
        "scores": [
          0,
          1,
          0,
          0,
          0,
          1,
          1,
          10,
          0,
          0,
          0,
          0,
          0,
          0,
          0,
          0,
          0,
          0,
          0,
          2,
          0,
          0,
          2,
          1,
          0,
          0
        ],
        "w": [
          7
        ],
        "counts": {
          "n": 2982,
          "unique": 56,
          "ambiguous": 2,
          "wrongUnique": 6,
          "wrongAmbiguous": 0,
          "zero": 2918
        }
      }
    ]
  },
  {
    "sha": "97bcdbe34b864bbb2ef4dc31abc39a6005a162c9",
    "key": 19,
    "results": [
      {
        "dictionary": 1,
        "calN": 427,
        "scores": [
          2,
          1,
          5,
          0,
          5,
          0,
          0,
          2,
          0,
          6,
          5,
          8,
          5,
          1,
          1,
          0,
          2,
          0,
          1,
          198,
          1,
          0,
          0,
          0,
          0,
          2
        ],
        "w": [
          19
        ],
        "counts": {
          "n": 1688,
          "unique": 769,
          "ambiguous": 57,
          "wrongUnique": 5,
          "wrongAmbiguous": 0,
          "zero": 857
        }
      },
      {
        "dictionary": 0,
        "calN": 427,
        "scores": [
          7,
          0,
          5,
          0,
          5,
          0,
          0,
          0,
          0,
          0,
          0,
          6,
          1,
          0,
          0,
          1,
          0,
          0,
          0,
          25,
          0,
          0,
          1,
          0,
          1,
          0
        ],
        "w": [
          19
        ],
        "counts": {
          "n": 1688,
          "unique": 54,
          "ambiguous": 0,
          "wrongUnique": 5,
          "wrongAmbiguous": 0,
          "zero": 1629
        }
      }
    ]
  }
]
```
Toy known cipher family; not evidence of Voynich plaintext. Calibration and evaluation lines disjoint, but adjacent pairs overlap within lines. Cross-language dictionary is a negative comparator, not guaranteed to fail key recovery. No EXP changes.
Reproduce: save function and invoke `node` with inputs as array of {s,anchor,key,sha} using UTF-8 decoded sources, anchors and shifts in protocol.
```js
function run(data){const tok=l=>l.normalize("NFD").replace(/\p{M}/gu,"").toLowerCase().match(/[a-z]+/g)||[];const shift=(s,k)=>s.replace(/[a-z]/g,c=>String.fromCharCode(97+(c.charCodeAt(0)-97+k+26)%26));const d=data.map(({s,anchor,key,sha})=>{if(!s.includes(anchor))throw Error("anchor");let lines=s.slice(s.indexOf(anchor)).split(/\r?\n/).slice(0,1000);if(lines.length!==1000)throw Error("short");let pairs=ls=>ls.flatMap(l=>{let t=tok(l);return t.slice(1).map((b,i)=>({a:t[i],b,x:shift(t[i]+b,key)}))});return {sha,key,dict:new Set(lines.slice(0,500).flatMap(tok)),cal:pairs(lines.slice(500,600)),test:pairs(lines.slice(600))}});return d.map((v,i)=>({sha:v.sha,key:v.key,results:[i,1-i].map(j=>{let dict=d[j].dict;function cuts(x){let c=[];for(let k=1;k<x.length;k++)if(dict.has(x.slice(0,k))&&dict.has(x.slice(k)))c.push(k);return c}let scores=Array.from({length:26},(_,k)=>v.cal.filter(p=>cuts(shift(p.x,-k)).length===1).length);let max=Math.max(...scores),w=scores.flatMap((s,k)=>s===max?[k]:[]);let counts={n:v.test.length,unique:0,ambiguous:0,wrongUnique:0,wrongAmbiguous:0,zero:0};if(w.length===1)for(let p of v.test){let x=shift(p.x,-w[0]),c=cuts(x),ok=x===p.a+p.b&&c.includes(p.a.length);counts[ok?(c.length===1?"unique":"ambiguous"):c.length===0?"zero":c.length===1?"wrongUnique":"wrongAmbiguous"]++}return {dictionary:j,calN:v.cal.length,scores,w,counts:w.length===1?counts:null}})}))}
```
