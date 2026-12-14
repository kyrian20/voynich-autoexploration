# Naibbe table collision audit — 2026-12-14
Category: direct text recovery; component diagnostic, not plaintext recovery. No EXP ID. Source: https://github.com/greshko/naibbe-cipher/blob/5145f526b52741a6dca14201147f687e62c7162e/references/naibbe_tables.csv ; Git blob 5cd34fb81d80faf3b4d57dbf1719c05ffde25302. Within each table kind, count distinct glyph strings and distinct plaintext letters per glyph. No held-out folios accessed. Does not test cross-kind or concatenation collisions, weighted probabilities, or language controls. External license not independently checked; no source table redistributed. Prior overlap not exhaustively checked. F04 not rerun.

Executed JS result:
```json
{
  "unigram": {
    "rows": 138,
    "distinct": 137,
    "ambiguous": [],
    "repeatedSameLetter": 1
  },
  "prefix": {
    "rows": 138,
    "distinct": 138,
    "ambiguous": [],
    "repeatedSameLetter": 0
  },
  "suffix": {
    "rows": 138,
    "distinct": 138,
    "ambiguous": [],
    "repeatedSameLetter": 0
  }
}
```
Reproduce: save as audit.js and run `node audit.js naibbe_tables.csv` with the pinned input.
```js
function audit(s){const groups={};for(const row of s.replace(/^\uFEFF/,'').trim().split(/\r?\n/).slice(1)){const [key,glyph]=row.split(',');const [kind,variant,letter]=key.split('_');if(!groups[kind])groups[kind]=[];groups[kind].push({glyph,letter});}const out={};for(const [kind,rows] of Object.entries(groups)){const m=new Map();for(const {glyph,letter} of rows){if(!m.has(glyph))m.set(glyph,new Set());m.get(glyph).add(letter);}out[kind]={rows:rows.length,distinct:m.size,ambiguous:[...m].filter(([g,l])=>l.size>1).map(([g,l])=>[g,[...l].sort()]),repeatedSameLetter:rows.length-[...m.values()].reduce((a,l)=>a+l.size,0)};}return out;}
console.log(JSON.stringify(audit(require('fs').readFileSync(process.argv[2],'utf8')),null,2));
```
