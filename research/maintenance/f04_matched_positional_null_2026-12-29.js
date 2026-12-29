#!/usr/bin/env node
// Exploratory F04 matched positional null; no EXP ID.
// Run from repository root: node research/maintenance/f04_matched_positional_null_2026-12-29.js
const fs = require("node:fs");
const SOURCE = "data/transcriptions/eva_zl3b.txt";
const SEED = 20261229;
const REPS = 2000;
function segmentsOf(body) {
  const out=[]; let segment=[], word="";
  const flushWord=()=>{if(word){segment.push(word.length);word="";}};
  const flushSegment=()=>{flushWord();if(segment.length){out.push(segment);segment=[];}};
  for(let i=0;i<body.length;) {
    const c=body[i];
    if(c>="a"&&c<="z"){word+=c;i++;continue;}
    if(c==="."){flushWord();i++;continue;}
    if(/\\s/.test(c)){i++;continue;}
    if(c==="<"){const j=body.indexOf(">",i+1);flushSegment();i=j<0?body.length:j+1;continue;}
    if(c==="["||c==="{"){const j=body.indexOf(c==="["?"]":"}",i+1);flushSegment();i=j<0?body.length:j+1;continue;}
    if(c==="@"){const m=body.slice(i).match(/^@\\d{3};/);i+=m?m[0].length:1;flushSegment();continue;}
    flushSegment();i++;
  }
  flushSegment();return out;
}
const locus=/^<(f\\d+[rv]\\d*)\\.(\\d+),[^>]*P0>\\s*(.*)$/;
const pages=new Map();
for(const line of fs.readFileSync(SOURCE,"utf8").split(/\\r?\\n/)){
  const m=line.trim().match(locus);if(!m)continue;
  const page=m[1],number=+m[2],segments=segmentsOf(m[3]);
  if(segments.length){if(!pages.has(page))pages.set(page,[]);pages.get(page).push({number,segments});}
}
const slots=[],pairs=[];
for(const [page,rows] of pages){
  rows.sort((a,b)=>a.number-b.number);
  const maxLine=Math.max(...rows.map(row=>row.number));
  for(const row of rows){
    const lineBin=row.number<=Math.ceil(maxLine/3)?"early":row.number<=Math.ceil(2*maxLine/3)?"middle":"late";
    for(const segment of row.segments){
      const start=slots.length;
      for(let i=0;i<segment.length;i++){
        const relative=Math.floor(10*i/segment.length);
        const lengthBin=segment.length<=3?"short":segment.length<=7?"medium":"long";
        slots.push({value:segment[i],key:[page,lineBin,lengthBin,relative].join("|")});
      }
      for(let i=0;i<segment.length-1;i++)pairs.push([start+i,start+i+1]);
    }
  }
}
function correlation(values){
  const n=pairs.length;let sx=0,sy=0,sxx=0,syy=0,sxy=0;
  for(const [i,j] of pairs){const x=values[i],y=values[j];sx+=x;sy+=y;sxx+=x*x;syy+=y*y;sxy+=x*y;}
  return (n*sxy-sx*sy)/Math.sqrt((n*sxx-sx*sx)*(n*syy-sy*sy));
}
const observed=correlation(slots.map(s=>s.value));
const map=new Map();
slots.forEach((slot,i)=>{if(!map.has(slot.key))map.set(slot.key,[]);map.get(slot.key).push(i);});
const groups=[...map.values()].filter(g=>g.length>1);
const values=slots.map(s=>s.value);
let state=SEED>>>0;
const random=()=>{state=(1664525*state+1013904223)>>>0;return state/4294967296;};
let sum=0,extreme=0;
for(let r=0;r<REPS;r++){
  for(const group of groups){
    for(let j=group.length-1;j>0;j--){
      const k=Math.floor(random()*(j+1));
      [values[group[j]],values[group[k]]]=[values[group[k]],values[group[j]]];
    }
  }
  const value=correlation(values);sum+=value;
  if(Math.abs(value)>=Math.abs(observed))extreme++;
}
console.log(JSON.stringify({
  source:SOURCE,seed:SEED,permutations:REPS,folios:pages.size,slots:slots.length,
  adjacent_pairs:pairs.length,matched_strata:map.size,movable_strata:groups.length,
  observed_r:observed,matched_null_mean:sum/REPS,
  empirical_two_sided_p:(extreme+1)/(REPS+1),extreme_count:extreme,
  matching:"within folio × early/middle/late line position × segment-length class × within-segment decile",
  limitations:["exploratory; no EXP ID","coarse positional bins","single EVA ZL3b transcription","simplified barrier parser; not a full IVTFF validator","length covariance is not linguistic decoding"]
},null,2));
