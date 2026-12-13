# Naibbe bigram inverse audit — 2026-12-13
Category: direct recovery, structural diagnostic only; no EXP ID. Extends preceding unigram audit. Implements distinct prefix/suffix combinations and exclusion of unigram collisions as in pinned contextual run.py; weights ignored because only support is tested. No held-out folios or linguistic controls. Duplicate status not exhaustively checked; F04 correction not verified.
Source: https://github.com/greshko/naibbe-cipher/blob/5145f526b52741a6dca14201147f687e62c7162e/references/naibbe_tables.csv
Git blob: 5cd34fb81d80faf3b4d57dbf1719c05ffde25302
```js
function audit(s){const groups=new Map(),inv=new Map(),u=new Set();for(const line of s.trim().split(/\r?\n/).slice(1)){const [k,v]=line.split(","),[state,card,a]=k.split("_");const key=state+"_"+a;if(!groups.has(key))groups.set(key,new Set());groups.get(key).add(v);if(state==="unigram")u.add(v)}const letters=[...groups.keys()].filter(k=>k.startsWith("unigram_")).map(k=>k.split("_")[1]);let excluded=0,empty=0;for(const a of letters)for(const b of letters){const c=new Set();for(const p of groups.get("prefix_"+a))for(const q of groups.get("suffix_"+b)){if(u.has(p+q)){excluded++;continue}c.add(p+q)}if(!c.size)empty++;for(const v of c){if(!inv.has(v))inv.set(v,new Set());inv.get(v).add(a+b)}}const hist={};for(const v of inv.values())hist[v.size]=(hist[v.size]||0)+1;return {letters:letters.length,bigramTypes:letters.length**2,excludedDistinctPairs:excluded,empty,bigramTokens:inv.size,hist,examples:[...inv].filter(([k,v])=>v.size>1).slice(0,5).map(([k,v])=>[k,[...v]])}}
console.log(audit(require('fs').readFileSync(process.argv[2],'utf8')));
```
Command: node audit.js naibbe_tables.csv
Executed result:
```json
{
  "letters": 23,
  "bigramTypes": 529,
  "excludedDistinctPairs": 131,
  "empty": 0,
  "bigramTokens": 18810,
  "hist": {
    "1": 18711,
    "2": 95,
    "3": 4
  },
  "examples": [
    [
      "lsaiin",
      [
        "aa",
        "mg"
      ]
    ],
    [
      "lsdy",
      [
        "ai",
        "mv"
      ]
    ],
    [
      "lsd",
      [
        "an",
        "mv"
      ]
    ],
    [
      "lsy",
      [
        "at",
        "mv"
      ]
    ],
    [
      "alyl",
      [
        "ay",
        "hb"
      ]
    ]
  ]
}
```
Next: reconstruct unsegmented character streams and test word boundaries on independently verified controls. No decipherment claim.
