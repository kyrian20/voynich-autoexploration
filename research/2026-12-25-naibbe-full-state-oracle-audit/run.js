// Full-state Naibbe forward/oracle audit. Node >=20, no dependencies.
// Reimplements naibbe.py at pinned commit 5145f526b52741a6dca14201147f687e62c7162e.
// The inverse is deliberately given the true card-deck draws: this is a forward-model
// validation and an oracle upper bound, NOT a blind decipherment.
"use strict";
const fs=require("node:fs"), crypto=require("node:crypto"), assert=require("node:assert/strict");
const [csvPath,xmlPath]=process.argv.slice(2);
if(!csvPath||!xmlPath) throw Error("usage: node full_state_audit.js tables.csv tacitus.xml");
const csv=fs.readFileSync(csvPath,"utf8"), xml=fs.readFileSync(xmlPath,"utf8");
const sha=s=>crypto.createHash("sha256").update(s).digest("hex");
const weights={alpha:20,beta1:8,beta2:8,beta3:8,gamma1:4,gamma2:4};
const glyph=new Map();
for(const line of csv.trim().split(/\r?\n/).slice(1)){
  const [code,g]=line.split(",");
  assert(code&&g,"bad Naibbe table CSV row"); glyph.set(code,g);
}
const decks=Object.keys(weights), letters="abcdefghijklmnopqrstuvwxyz".replace(/[jkw]/g,"").split("");
assert.equal(letters.length,23);
for(const role of ["unigram","prefix","suffix"]) for(const d of decks) for(const c of letters)
  assert(glyph.has(role+"_"+d+"_"+c),"missing table row "+role+"_"+d+"_"+c);
const unigramGlyphs=new Set([...glyph].filter(([k])=>k.startsWith("unigram_")).map(([,v])=>v));
function norm(s){
  return s.toLowerCase().normalize("NFD").replace(/\p{M}/gu,"")
    .replace(/æ/g,"ae").replace(/œ/g,"oe").replace(/ð/g,"d").replace(/þ/g,"th")
    .replace(/ł/g,"l").replace(/ß/g,"ss").replace(/ø/g,"o")
    .replace(/j/g,"i").replace(/k/g,"c").replace(/w/g,"uu")
    .match(/\p{L}+/gu)||[];
}
function eligible(ws){return ws.length>0&&ws.every(w=>[...w].every(c=>letters.includes(c)));}
const body=xml.slice(xml.indexOf("<body"));
const rows=[...body.matchAll(/<div\b(?=[^>]*subtype="section")(?=[^>]*\bn="\d+")([^>]*)>\s*<p\b[^>]*>([\s\S]*?)<\/p>\s*<\/div>/g)]
  .map(m=>norm(m[2].replace(/<[^>]+>/g," "))).filter(ws=>ws.length>=10&&ws.length<=80&&eligible(ws)).slice(0,30);
assert.equal(rows.length,30,"expected 30 eligible Tacitus sections");
function rng(seed){return ()=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed/4294967296;};}
function shuffledDeck(random){
  const d=[]; for(const [name,n] of Object.entries(weights)) for(let i=0;i<n;i++) d.push(name);
  for(let i=d.length-1;i>0;i--){const j=Math.floor(random()*(i+1));[d[i],d[j]]=[d[j],d[i]];}
  return d;
}
function tokenize(s,random){
  const out=[];let i=0;
  while(i<s.length){if(i===s.length-1||random()<17/36){out.push(s[i]);i++;}else{out.push(s.slice(i,i+2));i+=2;}}
  return out;
}
function runSeed(seed){
  const random=rng(seed);let deck=shuffledDeck(random),deckIndex=0,deckCycles=1,retries=0,draws=0;
  function draw(){if(deckIndex>=deck.length){deck=shuffledDeck(random);deckIndex=0;deckCycles++;}
    draws++;return deck[deckIndex++];}
  const out=[];
  for(const row of rows){
    const plain=row.join(""),tokens=tokenize(plain,random),cipher=[],trace=[];
    for(const t of tokens){
      if(t.length===1){const d=draw(),g=glyph.get("unigram_"+d+"_"+t);assert(g);cipher.push(g);trace.push({g,ds:[d],truth:t});}
      else{
        let accepted=false;
        while(!accepted){
          const d1=draw(),d2=draw(),g1=glyph.get("prefix_"+d1+"_"+t[0]),g2=glyph.get("suffix_"+d2+"_"+t[1]),g=g1+g2;
          if(!unigramGlyphs.has(g)){cipher.push(g);trace.push({g,ds:[d1,d2],truth:t});accepted=true;}
          else retries++;
        }
      }
    }
    // Oracle inverse: same true card draws, but invert the published table rather than
    // reusing plaintext labels. This verifies the table wiring and ambiguity barrier.
    let recovered="",candidateCounts=[];
    for(const x of trace){
      const candidates=[];
      if(x.ds.length===1){
        for(const c of letters) if(glyph.get("unigram_"+x.ds[0]+"_"+c)===x.g)candidates.push(c);
      } else {
        for(const a of letters) for(const b of letters)
          if(glyph.get("prefix_"+x.ds[0]+"_"+a)+glyph.get("suffix_"+x.ds[1]+"_"+b)===x.g)candidates.push(a+b);
      }
      assert(candidates.includes(x.truth),"oracle failed to recover true token");
      recovered+=candidates[0];candidateCounts.push(candidates.length);
    }
    assert.equal(recovered,plain,"oracle exact plaintext mismatch");
    out.push({plainLetters:plain.length,glyphTokens:trace.length,deckDraws:draws,deckCycles,retries,
      oracleExact:true,oracleMeanCandidates:candidateCounts.reduce((a,b)=>a+b,0)/candidateCounts.length,
      oracleMaxCandidates:Math.max(...candidateCounts)});
  }
  return {seed,sections:out.length,plainLetters:out.reduce((a,x)=>a+x.plainLetters,0),
    glyphTokens:out.reduce((a,x)=>a+x.glyphTokens,0),deckDraws:draws,deckCycles,retries,
    oracleExactSections:out.filter(x=>x.oracleExact).length,
    oracleMeanCandidates:out.reduce((a,x)=>a+x.oracleMeanCandidates*x.glyphTokens,0)/out.reduce((a,x)=>a+x.glyphTokens,0),
    oracleMaxCandidates:Math.max(...out.map(x=>x.oracleMaxCandidates))};
}
const results=[19,2706,20261216].map(runSeed);
assert(results.every(x=>x.oracleExactSections===30));
console.log(JSON.stringify({protocol:"full Naibbe 52-card deck, RESPACING=17/36, UNAMBIGUOUS=true; oracle inversion conditioned on true deck draws",
  modelCommit:"5145f526b52741a6dca14201147f687e62c7162e",contextCommit:"aaf31b50f549b7f987a9c20e24f420c4656b7432",
  source:"Tacitus Agricola, first 30 eligible sections",sourceRows:rows.length,
  hashes:{tables:sha(csv),tacitus:sha(xml)},parameters:{deck:weights,deckSize:52,respacing:17/36,unambiguous:true,seeds:[19,2706,20261216]},
  results,limitations:["Oracle inverse is supplied the exact deck draws and therefore is not a blind attack.",
    "This validates the full forward state machine and table inversion only; no Voynich folio is tested.",
    "Space-noise insertion/deletion and blind deck-state inference are not yet included.",
    "The 30 sections are reused across seeds; repetitions are not independent texts."]},null,2));
