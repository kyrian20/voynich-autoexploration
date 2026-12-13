# Naibbe unigram inverse collision audit — 2026-12-13
Category: direct recovery (preliminary structural control; not plaintext recovery). No EXP ID. Source pinned: https://raw.githubusercontent.com/greshko/naibbe-cipher/5145f526b52741a6dca14201147f687e62c7162e/references/naibbe_tables.csv
Question: does the unigram inverse alone uniquely identify letters? Excludes prefix/suffix combinations and context; not a full decoder. No held-out folios evaluated. Duplicate status not fully checked.
Executed JS:
```js
function audit(s){const rows=s.trim().split(/\r?\n/).slice(1).map(x=>x.split(","));const u=new Map();for(const [k,v] of rows){if(!k.startsWith("unigram_"))continue;const a=k.split("_").at(-1);if(!u.has(v))u.set(v,new Set());u.get(v).add(a)}return {rows:rows.length,unigramTokens:u.size,ambiguous:[...u].filter(([k,v])=>v.size>1).map(([k,v])=>[k,[...v]]),maxCandidates:Math.max(...[...u.values()].map(v=>v.size))}}
```
Run with source CSV as s, or append console.log(audit(require('fs').readFileSync(process.argv[2],'utf8'))); node audit.js naibbe_tables.csv
Result:
```json
{
  "rows": 414,
  "unigramTokens": 137,
  "ambiguous": [],
  "maxCandidates": 1
}
```
Next: include bigram construction and verified linguistic controls; verify F04 correction separately. Source SHA-256 not computed in this run.
