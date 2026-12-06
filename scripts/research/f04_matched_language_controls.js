#!/usr/bin/env node
'use strict';
const fs = require('node:fs');
const { createHash } = require('node:crypto');

const VMS_PATH = 'data/transcriptions/eva_zl3b.txt';
const SOURCES = {
  latin: {
    path: 'data/reference_corpora/latin/caesar_de_bello_gallico_latin.txt',
    start: /\*\*\* START OF THIS PROJECT GUTENBERG EBOOK[^\n]*\*\*\*/i,
    end: /\*\*\* END OF THIS PROJECT GUTENBERG EBOOK[^\n]*\*\*\*/i,
    work: /C\. IULI CAESARIS DE BELLO GALLICO COMMENTARIUS PRIMUS/i,
  },
  italian: {
    path: 'data/reference_corpora/italian/dante_divina_commedia.txt',
    start: /\*\*\* START OF THE PROJECT GUTENBERG EBOOK[^\n]*\*\*\*/i,
    end: /\*\*\* END OF THE PROJECT GUTENBERG EBOOK[^\n]*\*\*\*/i,
    work: /\bINFERNO\b/i,
  },
};

function parseVms(source) {
  const lines = [];
  for (const rawLine of source.split(/\r?\n/)) {
    const m = rawLine.match(/^<(f\d+[rv]\d*)\.(\d+),([^>]*)>\s*(.*)$/);
    if (!m || !m[3].includes('P0')) continue;
    const body = m[4];
    const slots = body.replace(/<[%$]>/g, '').replace(/<![^>]*>/g, '!').replace(/<->/g, '.!.')
      .split(/[.,]/).map(token => /^[a-z]+$/.test(token) ? token.length : null);
    lines.push({page:m[1],locus:Number(m[2]),type:m[3],body,slots,hasEnd:body.includes('<$>')});
  }
  return lines;
}
function selectVmsSample(lines, target=20000) {
  const ranked=lines.map((row,index)=>({row,index,hash:createHash('sha256').update(`${row.page}.${row.locus}`).digest('hex')}))
    .sort((a,b)=>a.hash.localeCompare(b.hash));
  const chosen=[];let count=0;
  for(const entry of ranked){
    const n=entry.row.slots.filter(x=>x!==null).length;
    if(count+n<=target){chosen.push(entry);count+=n;}
  }
  if(target-count>200)throw new Error(`sample capacity rule left ${target-count} slots unused`);
  chosen.sort((a,b)=>a.index-b.index);
  const selected=chosen.map(x=>x.row);
  const selectedIdText=selected.map(r=>`${r.page}.${r.locus}`).join('\n')+'\n';
  const within=[],between=[];
  for(let li=0;li<selected.length;li++){
    const row=selected[li];
    for(let i=1;i<row.slots.length;i++)if(row.slots[i-1]!==null&&row.slots[i]!==null)within.push([li,i-1,li,i]);
    const prev=selected[li-1];
    if(prev&&prev.page===row.page&&prev.locus+1===row.locus&&!prev.hasEnd&&!row.body.includes('<%>')&&
       row.type.includes('+P0')&&prev.slots.at(-1)!==null&&row.slots[0]!==null)between.push([li-1,prev.slots.length-1,li,0]);
  }
  return {lines:selected,within,between,valid_words:count,unused_slots:target-count,
    selected_ids_sha256:createHash('sha256').update(selectedIdText).digest('hex'),selected_ids:selected.map(r=>`${r.page}.${r.locus}`)};
}
function extractWords(source, spec) {
  const start=source.match(spec.start), end=source.match(spec.end);
  if(!start||!end||end.index<=start.index) throw new Error('Gutenberg body delimiters missing or reversed');
  const afterStart=source.slice(start.index+start[0].length,end.index);
  const work=afterStart.match(spec.work);
  if(!work) throw new Error('Work-start marker missing');
  const body=afterStart.slice(work.index+work[0].length);
  return body.normalize('NFC').toLocaleLowerCase().match(/[\p{L}\p{M}]+/gu).map(w=>Array.from(w).length);
}
function pearson(pairs, values) {
  let n=0,sx=0,sy=0,sxx=0,syy=0,sxy=0;
  for(const [a,i,b,j] of pairs){const x=values[a][i],y=values[b][j];n++;sx+=x;sy+=y;sxx+=x*x;syy+=y*y;sxy+=x*y;}
  return {n,r:(n*sxy-sx*sy)/Math.sqrt((n*sxx-sx*sx)*(n*syy-sy*sy))};
}
function runControl(name, words, corpus, iterations, initialSeed) {
  const needed=corpus.lines.reduce((n,row)=>n+row.slots.filter(x=>x!==null).length,0);
  if(words.length<needed) throw new Error(`${name}: only ${words.length} words; ${needed} required`);
  let cursor=0;
  const values=corpus.lines.map(row=>row.slots.map(slot=>slot===null?null:words[cursor++]));
  const w=pearson(corpus.within,values), b=pearson(corpus.between,values), delta=w.r-b.r;
  let seed=initialSeed,exceed=0;const nulls=[];
  const rand=()=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed/4294967296;};
  for(let rep=0;rep<iterations;rep++){
    const shuffled=values.map(row=>row.slice());
    for(const row of shuffled){const positions=[];for(let i=0;i<row.length;i++)if(row[i]!==null)positions.push(i);
      const lens=positions.map(i=>row[i]);
      for(let i=lens.length-1;i>0;i--){const j=Math.floor(rand()*(i+1));[lens[i],lens[j]]=[lens[j],lens[i]];}
      positions.forEach((p,i)=>{row[p]=lens[i];});
    }
    const d=pearson(corpus.within,shuffled).r-pearson(corpus.between,shuffled).r;
    nulls.push(d);if(d>=delta)exceed++;
  }
  nulls.sort((a,b)=>a-b);
  return {words_available:words.length,words_used:needed,lines:corpus.lines.length,within_pairs:w.n,between_pairs:b.n,
    observed:{within_r:w.r,between_r:b.r,delta},line_composition_null:{iterations,seed:initialSeed,
      mean_delta:nulls.reduce((a,b)=>a+b,0)/iterations,p95_delta:nulls[Math.floor(.95*(iterations-1))],
      maximum_delta:nulls.at(-1),exceed,plus_one_p:(exceed+1)/(iterations+1)}};
}
const iterations=Number(process.argv[2]||1999);
const vms=fs.readFileSync(VMS_PATH,'utf8');
const allLines=parseVms(vms);
const corpus=selectVmsSample(allLines,20000);
const vmsValues=corpus.lines.map(r=>r.slots.slice());
const vw=pearson(corpus.within,vmsValues),vb=pearson(corpus.between,vmsValues);
const results={protocol:'20,000-slot deterministic SHA-256 line sample; exact P0 line-slot template; word-order corpora tokenized by Unicode letters; punctuation and source line breaks discarded',
  vms:{all_p0_lines:allLines.length,lines:corpus.lines.length,valid_words:corpus.valid_words,unused_slots:corpus.unused_slots,
    selected_ids_sha256:corpus.selected_ids_sha256,selected_line_ids:corpus.selected_ids,
    within_pairs:corpus.within.length,between_pairs:corpus.between.length,
    observed:{within_r:vw.r,between_r:vb.r,delta:vw.r-vb.r}},controls:{}};
for(const [idx,name] of ['latin','italian'].entries()){
  const spec=SOURCES[name],src=fs.readFileSync(spec.path,'utf8');
  const words=extractWords(src,spec);
  results.controls[name]=runControl(name,words,corpus,iterations,name==='latin'?20261207:20261208);
}
console.log(JSON.stringify(results,null,2));
