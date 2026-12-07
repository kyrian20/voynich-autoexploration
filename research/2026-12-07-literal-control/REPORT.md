# Literal recovery control — 2026-12-07
Category: direct recovery; exploratory; no EXP. Protocol frozen in d7d9fcad9ed4687a2beb170f067bd3284c2269d4. Results executed in JavaScript tool runtime.
```json
[
  {
    "path": "data/reference_corpora/latin/caesar_de_bello_gallico_latin.txt",
    "anchor": "GALLIA est omnis",
    "blob": "5c97ce10bcc81960dccd440b7a6fefd97b3d4626",
    "dictionary": 1855,
    "out": {
      "7": {
        "n": 3740,
        "unique": 1651,
        "ambiguous": 14,
        "wrongUnique": 3,
        "wrongAmbiguous": 0,
        "zero": 2072
      },
      "8": {
        "n": 3740,
        "unique": 0,
        "ambiguous": 0,
        "wrongUnique": 0,
        "wrongAmbiguous": 0,
        "zero": 3740
      }
    }
  },
  {
    "path": "data/reference_corpora/italian/dante_divina_commedia.txt",
    "anchor": "Nel mezzo del cammin",
    "blob": "97bcdbe34b864bbb2ef4dc31abc39a6005a162c9",
    "dictionary": 1026,
    "out": {
      "7": {
        "n": 2115,
        "unique": 966,
        "ambiguous": 70,
        "wrongUnique": 6,
        "wrongAmbiguous": 0,
        "zero": 1073
      },
      "8": {
        "n": 2115,
        "unique": 0,
        "ambiguous": 0,
        "wrongUnique": 8,
        "wrongAmbiguous": 0,
        "zero": 2107
      }
    }
  }
]
```
Known key only; wrong-key control is shift 8. Normalized exact two-word recovery, not original punctuation or unknown-key decipherment. Sources identity documented in BC-2026-10-22; Gutenberg notices retained upstream; no source text redistributed. Different genres and line geometry, not matched to Voynich. Next: unknown-key recovery with frozen search and held-out evaluation. No claims promoted.
Reproduce with Node: save function below and append `console.log(run(require('fs').readFileSync(process.argv[2], 'utf8'),process.argv[3]))`; supply UTF-8 decoded source (Caesar original ISO-8859-1 must be decoded correctly), first 1100 lines. Git blobs identify inputs.
```js
function run(s,anchor){const lines=s.slice(s.indexOf(anchor)).split(/\r?\n/).slice(0,1000);if(lines.length!==1000)throw Error("short input");const tok=l=>l.normalize("NFD").replace(/\p{M}/gu,"").toLowerCase().match(/[a-z]+/g)||[];const dict=new Set(lines.slice(0,500).flatMap(tok));const shift=(s,k)=>s.replace(/[a-z]/g,c=>String.fromCharCode(97+(c.charCodeAt(0)-97+k+26)%26));let out={};for(const k of [7,8]){let c={n:0,unique:0,ambiguous:0,wrongUnique:0,wrongAmbiguous:0,zero:0};for(const l of lines.slice(500)){let t=tok(l);for(let i=1;i<t.length;i++){let a=t[i-1],b=t[i],x=shift(shift(a+b,7),-k),cuts=[];for(let j=1;j<x.length;j++)if(dict.has(x.slice(0,j))&&dict.has(x.slice(j)))cuts.push(j);let correct=x===a+b&&cuts.includes(a.length);c.n++;c[correct?(cuts.length===1?"unique":"ambiguous"):(cuts.length===0?"zero":cuts.length===1?"wrongUnique":"wrongAmbiguous")]++}}out[k]=c}return {dictionary:dict.size,out}}
```
