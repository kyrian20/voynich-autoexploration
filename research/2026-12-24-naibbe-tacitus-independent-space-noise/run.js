// Independent transfer test, no dependencies. Node >=20.
// Deletion and insertion probabilities are estimated separately by the frozen grid.
// Derived from frozen Naibbe Latin control 8712063, new input and noise decoder.
// Naibbe mapping: greshko/naibbe-cipher MIT. Perseus texts: CC BY-SA 4.0 unless indicated.
function experiment(csv,trainingXml,testXml) {
  "use strict";
  const ensure=(ok,msg)=>{if(!ok)throw Error(msg)};
  const inc=(m,k,v=1)=>m.set(k,(m.get(k)||0)+v);
  const W={alpha:20,beta1:8,beta2:8,beta3:8,gamma1:4,gamma2:4};
  const groups=new Map();
  for(const row of csv.trim().split(/\r?\n/).slice(1)){
    const [code,glyph]=row.split(","),[role,deck,letter]=code.split("_");
    ensure(W[deck]&&glyph&&letter,"bad CSV");
    const key=role+":"+letter;
    if(!groups.has(key))groups.set(key,[]);
    groups.get(key).push([glyph,W[deck]]);
  }
  const alphabet=[...new Set([...groups.keys()].map(x=>x.split(":")[1]))].sort();
  ensure(alphabet.length===23&&groups.size===69,"table alphabet");
  const singleton=new Set(alphabet.flatMap(a=>groups.get("unigram:"+a).map(x=>x[0])));
  const forward=new Map(),inverse=new Map();
  for(const a of alphabet)for(const b of ["",...alphabet]){
    const p=a+b,counts=new Map();
    if(!b)for(const [g,w] of groups.get("unigram:"+a))inc(counts,g,w);
    else for(const [g,w] of groups.get("prefix:"+a))for(const [h,v] of groups.get("suffix:"+b))if(!singleton.has(g+h))inc(counts,g+h,w*v);
    let z=[...counts.values()].reduce((s,w)=>s+w,0);
    ensure(z>0,"empty table");
    forward.set(p,[...counts].sort((a,b)=>a[0].localeCompare(b[0])).map(([g,w])=>[g,w/z]));
    for(const [g,w] of forward.get(p)){if(!inverse.has(g))inverse.set(g,[]);inverse.get(g).push([p,w]);}
  }
  ensure(forward.size===552&&inverse.size===18947,"unexpected mapping counts");
  const alphabetSet=new Set(alphabet);
  const norm=s=>s.toLowerCase().normalize("NFD").replace(/\p{M}/gu,"").replace(/æ/g,"ae").replace(/œ/g,"oe").replace(/j/g,"i").replace(/k/g,"c").replace(/w/g,"v").match(/\p{L}+/gu)||[];
  const eligible=ws=>ws.length&&ws.every(w=>[...w].every(c=>alphabetSet.has(c)));
  const train=[...trainingXml.slice(trainingXml.indexOf("<body")).matchAll(/<l\b[^>]*>([\s\S]*?)<\/l>/g)].filter(m=>!/[<&]/.test(m[1])).map(m=>norm(m[1])).filter(eligible).slice(0,1500);
  // First thirty eligible Tacitus Agricola sections in document order; omit editorial material,
  // permit only page-break tags inside a section. No tuning on this test author.
  // Tacitus Agricola TEI: one paragraph within each section div; first 30 eligible sections.
  const test=[...testXml.slice(testXml.indexOf("<body")).matchAll(/<div\b(?=[^>]*subtype="section")(?=[^>]*\bn="\d+")([^>]*)>\s*<p\b[^>]*>([\s\S]*?)<\/p>\s*<\/div>/g)].map(m=>norm(m[2].replace(/<[^>]+>/g," "))).filter(ws=>ws.length>=10&&ws.length<=80&&eligible(ws)).slice(0,30);
  ensure(train.length===1500&&test.length===30,"corpus count");
  const C=train.flat().join("").length,N=train.flat().length,chars=new Map(),trans=new Map(),out=new Map(),words=new Map();
  for(const row of train){
    for(const w of row)inc(words,w);
    let prev="^";for(const c of row.join("")){inc(chars,c);inc(trans,prev+c);inc(out,prev);prev=c;}
  }
  const logTrans=(prev,c)=>Math.log(((trans.get(prev+c)||0)+.5)/((out.get(prev)||0)+.5*alphabet.length));
  const logChar=c=>Math.log(((chars.get(c)||0)+.5)/(C+.5*alphabet.length));
  // Original frozen segmentation and hyperparameters unchanged.
  function segment(s){
    const dp=Array(s.length+1).fill(-Infinity),back=Array(s.length+1).fill(0);dp[0]=0;
    for(let i=0;i<s.length;i++){
      let lp=0;for(let j=i+1;j<=s.length&&j-i<=20;j++){
        lp+=logChar(s[j-1]);const w=s.slice(i,j),f=words.get(w)||0;
        const unknown=Math.log(.01*.2)+(j-i-1)*Math.log(.8)+lp;
        const score=dp[i]+(f?Math.log(.99*f/N):unknown);
        if(score>dp[j]){dp[j]=score;back[j]=i;}
      }
    }
    const result=[];for(let end=s.length;end>0;){const start=back[end];ensure(start<end,"segment stuck");result.push(s.slice(start,end));end=start;}
    return result.reverse();
  }
  const rng=seed=>()=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed/4294967296};
  const sample=(options,random)=>{let t=random();for(const [g,p] of options){t-=p;if(t<0)return g;}return options.at(-1)[0];};
  const boundaries=xs=>{let i=0;return xs.slice(0,-1).map(w=>i+=w.length)};
  const spans=xs=>{let i=0;return xs.map(w=>{const a=i;i+=w.length;return a+":"+i+":"+w})};
  const distance=(a,b)=>{let prev=Array.from({length:b.length+1},(_,i)=>i);for(let i=1;i<=a.length;i++){const cur=[i];for(let j=1;j<=b.length;j++)cur[j]=Math.min(prev[j]+1,cur[j-1]+1,prev[j-1]+(a[i-1]!==b[j-1]));prev=cur;}return prev[b.length];};
  // Semi-Markov exact Viterbi. Fixed block length 2 except possibly final block,
  // reflecting the toy encoder (not assumed to be the original Voynich mechanism).
  // Observation channel flips independently each between-glyph space at rate r.
  const maxGlyph=Math.max(...[...inverse.keys()].map(g=>g.length));
  function decode(cipher,marks,pDel,pIns,useLanguage){
    const n=cipher.length,S=Array.from({length:n+1},()=>new Map());S[0].set("^",{score:0,plain:"",tokens:[]});
    const internalProb=q=>marks.has(q)?pIns:1-pIns;
    const externalProb=q=>marks.has(q)?1-pDel:pDel;
    for(let i=0;i<n;i++){
      if(!S[i].size)continue;
      let internal=0;
      for(let j=i+1;j<=n&&j-i<=maxGlyph;j++){
        if(j>i+1){const p=internalProb(j-1);if(p===0)break;internal+=Math.log(p);}
        const candidates=inverse.get(cipher.slice(i,j));if(!candidates)continue;
        const edge=j===n?1:externalProb(j);if(edge===0)continue;
        const channel=internal+Math.log(edge);
        for(const [prev,path] of S[i])for(const [p,prob] of candidates){
          if(j!==n&&p.length!==2)continue;
          let last=prev,score=path.score+Math.log(prob)+channel;
          if(useLanguage)for(const c of p){score+=logTrans(last,c);last=c;} 
          if(!useLanguage)last="^";
          const incumbent=S[j].get(last);
          if(!incumbent||score>incumbent.score)S[j].set(last,{score,plain:path.plain+p,tokens:[...path.tokens,cipher.slice(i,j)]});
        }
      }
    }
    ensure(S[n].size,"no decoding path");
    return [...S[n].values()].sort((a,b)=>b.score-a.score)[0];
  }
  const newStats=()=>({runs:0,letters:0,letterEdits:0,exactLetters:0,refWords:0,wordEdits:0,exactWords:0,refGlyphBounds:0,predGlyphBounds:0,correctGlyphBounds:0,refWordBounds:0,predWordBounds:0,correctWordBounds:0,refWordSpans:0,predWordSpans:0,correctWordSpans:0,ambiguousBlocks:0,correctAmbiguousBlocks:0,deletedSpaces:0,insertedSpaces:0,examples:[]});
  function add(stat,pred,predTokens,truth,tokens,marks,originalBlocks,known){
    const plaintext=truth.join(""),ws=segment(pred);
    stat.runs++;stat.letters+=plaintext.length;stat.letterEdits+=distance(plaintext,pred);stat.exactLetters+=+(pred===plaintext);
    stat.refWords+=truth.length;stat.wordEdits+=distance(truth,ws);stat.exactWords+=+(truth.join(" ")===ws.join(" "));
    const gb=new Set(boundaries(tokens)),pgb=boundaries(predTokens);
    stat.refGlyphBounds+=gb.size;stat.predGlyphBounds+=pgb.length;stat.correctGlyphBounds+=pgb.filter(x=>gb.has(x)).length;
    stat.deletedSpaces+=[...gb].filter(x=>!marks.has(x)).length;
    stat.insertedSpaces+=[...marks].filter(x=>!gb.has(x)).length;
    const wb=new Set(boundaries(truth)),pwb=boundaries(ws);
    stat.refWordBounds+=wb.size;stat.predWordBounds+=pwb.length;stat.correctWordBounds+=pwb.filter(x=>wb.has(x)).length;
    const wspan=new Set(spans(truth)),pwspan=spans(ws);
    stat.refWordSpans+=wspan.size;stat.predWordSpans+=pwspan.length;stat.correctWordSpans+=pwspan.filter(x=>wspan.has(x)).length;
    if(known&&pred.length===plaintext.length){let off=0;for(let k=0;k<tokens.length;k++){const p=originalBlocks[k];if(inverse.get(tokens[k]).length>1){stat.ambiguousBlocks++;stat.correctAmbiguousBlocks+=+(pred.slice(off,off+p.length)===p);}off+=p.length;}}
    if(stat.examples.length<2)stat.examples.push({referenceWords:truth.join(" "),decodedWords:ws.join(" "),exactLetters:pred===plaintext});
  }
  const f1=(k,a,b)=>a+b?2*k/(a+b):1;
  const score=s=>({...s,letterErrorRate:s.letterEdits/s.letters,wordErrorRate:s.wordEdits/s.refWords,glyphBoundaryF1:f1(s.correctGlyphBounds,s.refGlyphBounds,s.predGlyphBounds),wordBoundaryF1:f1(s.correctWordBounds,s.refWordBounds,s.predWordBounds),wordSpanF1:f1(s.correctWordSpans,s.refWordSpans,s.predWordSpans),ambiguousAccuracy:s.ambiguousBlocks?s.correctAmbiguousBlocks/s.ambiguousBlocks:null});
  const metrics={uniform:newStats(),weightedKnown:newStats(),linguisticKnown:newStats(),oracle:newStats()};
  const spaceGrid=[[0,0],[.1,0],[0,.1],[.25,0],[0,.25],[.25,.25]];
  for(const [pDel,pIns] of spaceGrid){const key=`d${pDel}_i${pIns}`;metrics["weighted_"+key]=newStats();metrics["linguistic_"+key]=newStats();}
  for(const seed of [19,2706,20261216]){
    const enc=rng(seed),unif=rng(seed^0x9e3779b9),noise=rng(seed^0x4e6f6973);
    for(const row of test){
      const truth=row.join(""),blocks=truth.match(/.{1,2}/g),tokens=blocks.map(p=>sample(forward.get(p),enc)),cipher=tokens.join(""),marks=new Set(boundaries(tokens));
      ensure(tokens.every((g,i)=>inverse.get(g).some(([p])=>p===blocks[i])),"true block absent");
      const uniform=tokens.map(g=>{const c=inverse.get(g);return c[Math.floor(unif()*c.length)][0]}).join("");
      const weighted=tokens.map(g=>[...inverse.get(g)].sort((a,b)=>b[1]-a[1]||a[0].localeCompare(b[0]))[0][0]).join("");
      const d0=decode(cipher,marks,0,0,true),w0=decode(cipher,marks,0,0,false);
      ensure(d0.tokens.join("|")===tokens.join("|")&&w0.plain===weighted,"zero-noise decoder invariant");
      for(const [k,p] of [["uniform",uniform],["weightedKnown",weighted],["linguisticKnown",d0.plain],["oracle",truth]])add(metrics[k],p,tokens,row,tokens,marks,blocks,true);
      // Common random numbers across rates (nested flips); same ciphertext for each decoder.
      const random=Array.from({length:cipher.length},()=>noise());
      for(const [pDel,pIns] of spaceGrid){
        const noisy=new Set(marks);
        for(let q=1;q<cipher.length;q++){
          const u=random[q];
          if(marks.has(q)){if(u<pDel)noisy.delete(q);}
          else if(u<pIns)noisy.add(q);
        }
        const key=`d${pDel}_i${pIns}`;
        for(const [name,lm] of [["weighted",false],["linguistic",true]]){
          const d=decode(cipher,noisy,pDel,pIns,lm);
          ensure(d.tokens.join("")===cipher,"invalid ciphertext partition");
          add(metrics[name+"_"+key],d.plain,d.tokens,row,tokens,noisy,blocks,false);
        }
      }
    }
  }
  return {protocol:"Naibbe simplified fixed-digraph transfer with independently varied deletion/insertion of interglyph spaces",frozenBase:"8712063e93e63edf864a293d739ab2cc75293052",modelSource:"5145f526b52741a6dca14201147f687e62c7162e",contextRef:"aaf31b50f549b7f987a9c20e24f420c4656b7432",corpusRef:"ec4cd4eacc2fb15239e769bb45e8cc4770ee2412",training:{work:"Vergil Aeneid",rows:train.length,letters:C,words:N},test:{work:"Tacitus Agricola, first 30 eligible sections",rows:test.length,letters:test.flat().join("").length,words:test.flat().length},seeds:[19,2706,20261216],spaceErrorGrid:spaceGrid.map(([pDel,pIns])=>({pDel,pIns})),results:Object.fromEntries(Object.entries(metrics).map(([m,s])=>[m,score(s)])),limitations:["Toy encoder pairs letters from plaintext start and emits independently with known Naibbe options; not full Naibbe or a model of historical Voynich spacing.","Viterbi is told the true noise rate and fixed digraph rule; weighted-only has no priors on plaintext and may favor fewer emitted blocks.","Insertion and deletion rates are now independent; the grid isolates each direction and one combined condition.","Repeated seeds reuse sections: 90 repetitions are not 90 independent texts.","Word-boundary and word-span F1 use absolute plaintext offsets and are conservative when letter lengths differ; edit rates separately allow insertions and deletions.","No Voynich folios evaluated."]};
}
if(typeof module!=='undefined')module.exports=experiment;
if(typeof require!=='undefined'&&require.main===module){const fs=require('node:fs');console.log(JSON.stringify(experiment(...process.argv.slice(2).map(p=>fs.readFileSync(p,'utf8'))),null,2));}

// 2026-12-29 reproducibility dispatch: execute the pre-registered Tacitus holdout after parser correction.
