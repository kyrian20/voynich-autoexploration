// Node.js, no dependencies. Usage: node run.js naibbe_tables.csv aeneid.xml caesar.xml
function experiment(csv,trainingXml,testXml) {
  "use strict";
  const assert=(ok,msg)=>{if(!ok)throw Error(msg)};
  const weights={alpha:20,beta1:8,beta2:8,beta3:8,gamma1:4,gamma2:4};
  const groups=new Map();
  for(const row of csv.trim().split(/\r?\n/).slice(1)){
    const [code,glyph]=row.split(","),[role,deck,letter]=code.split("_");
    assert(weights[deck]&&glyph&&letter,"bad table");
    const key=role+":"+letter;
    if(!groups.has(key))groups.set(key,[]);
    groups.get(key).push([glyph,weights[deck]]);
  }
  const alphabet=[...new Set([...groups.keys()].map(x=>x.split(":")[1]))].sort();
  assert(alphabet.length===23&&groups.size===69,"table alphabet");
  const singleton=new Set(alphabet.flatMap(a=>groups.get("unigram:"+a).map(x=>x[0])));
  const forward=new Map(),inverse=new Map();
  for(const a of alphabet)for(const b of ["",...alphabet]){
    const p=a+b,counts=new Map();
    const add=(g,w)=>counts.set(g,(counts.get(g)||0)+w);
    if(!b)for(const [g,w] of groups.get("unigram:"+a))add(g,w);
    else for(const [g,w] of groups.get("prefix:"+a))for(const [h,v] of groups.get("suffix:"+b))if(!singleton.has(g+h))add(g+h,w*v);
    let z=[...counts.values()].reduce((s,w)=>s+w,0);
    assert(z>0,"empty options");
    forward.set(p,[...counts].sort((a,b)=>a[0].localeCompare(b[0])).map(([g,w])=>[g,w/z]));
    for(const [g,w] of forward.get(p)){
      if(!inverse.has(g))inverse.set(g,[]);
      inverse.get(g).push([p,w]);
    }
  }
  assert(forward.size===552&&inverse.size===18947,"unexpected mapping counts");
  const letters=new Set(alphabet);
  function extract(xml,tag,n){
    const body=xml.slice(xml.indexOf("<body"));
    const matched=[...body.matchAll(new RegExp(`<${tag}\\b[^>]*>([\\s\\S]*?)</${tag}>`,"g"))];
    const rows=[];
    for(const m of matched){
      if(/[<&]/.test(m[1]))continue; // exclude inline editorial tags/entities entirely
      const s=m[1].toLowerCase().normalize("NFD").replace(/\p{M}/gu,"").replace(/æ/g,"ae").replace(/œ/g,"oe").replace(/j/g,"i").replace(/k/g,"c").replace(/w/g,"v");
      const words=s.match(/\p{L}+/gu)||[];
      if(words.length&&words.every(w=>[...w].every(c=>letters.has(c))))rows.push(words);
      if(rows.length===n)break;
    }
    assert(rows.length===n,"not enough clean rows");
    return rows;
  }
  const train=extract(trainingXml,"l",1500);
  const test=extract(testXml,"p",200);
  let charCount=new Map(),trans=new Map(),out=new Map(),words=new Map(),N=0,C=0;
  const inc=(m,k)=>m.set(k,(m.get(k)||0)+1);
  for(const row of train){
    for(const w of row){inc(words,w);N++}
    let prev="^";
    for(const c of row.join("")){
      inc(charCount,c);C++;inc(trans,prev+c);inc(out,prev);prev=c;
    }
  }
  const logTrans=(prev,c)=>Math.log(((trans.get(prev+c)||0)+.5)/((out.get(prev)||0)+.5*alphabet.length));
  const logChar=c=>Math.log(((charCount.get(c)||0)+.5)/(C+.5*alphabet.length));
  function segment(s){
    const dp=Array(s.length+1).fill(-Infinity), back=Array(s.length+1).fill(0);
    dp[0]=0;
    for(let i=0;i<s.length;i++){
      let lp=0;
      for(let j=i+1;j<=s.length&&j-i<=20;j++){
        lp+=logChar(s[j-1]);const w=s.slice(i,j), f=words.get(w)||0;
        const unknown=Math.log(.01*.2)+(j-i-1)*Math.log(.8)+lp;
        const score=dp[i]+(f?Math.log(.99*f/N):unknown);
        if(score>dp[j]){dp[j]=score;back[j]=i}
      }
    }
    const result=[];for(let end=s.length;end>0;){const start=back[end];result.push(s.slice(start,end));end=start}
    return result.reverse();
  }
  function rng(seed){return()=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed/4294967296}}
  const sample=(options,random)=>{let t=random();for(const [g,p] of options){t-=p;if(t<0)return g}return options.at(-1)[0]};
  function linguistic(tokens){
    let states=new Map([["^",{score:0,plain:""}]]);
    for(const g of tokens){
      const next=new Map();
      for(const [last,path] of states)for(const [p,prob] of inverse.get(g)){
        let score=path.score+Math.log(prob),prev=last;
        for(const c of p){score+=logTrans(prev,c);prev=c}
        const curr=next.get(prev);
        if(!curr||score>curr.score)next.set(prev,{score,plain:path.plain+p});
      }
      states=next;
    }
    return [...states.values()].sort((a,b)=>b.score-a.score)[0].plain;
  }
  function spans(ws){let i=0;return ws.map(w=>{const start=i;i+=w.length;return `${start}:${i}:${w}`})}
  function boundaries(ws){let i=0;return ws.slice(0,-1).map(w=>i+=w.length)}
  function stats(){return {chars:0,correctChars:0,blocks:0,correctBlocks:0,paragraphs:0,exactChars:0,exactSpaced:0,refBoundaries:0,predBoundaries:0,correctBoundaries:0,refWords:0,predWords:0,correctWordSpans:0,ambiguousBlocks:0,correctAmbiguousBlocks:0}}
  function add(stat,pred,truth,plainBlocks,tokens){
    const original=truth.join("");
    assert(pred.length===original.length,"unexpected length");
    stat.paragraphs++;stat.chars+=original.length;stat.exactChars+=+(original===pred);
    for(let i=0;i<original.length;i++)stat.correctChars+=+(original[i]===pred[i]);
    let offset=0;
    for(let i=0;i<plainBlocks.length;i++){
      const p=plainBlocks[i],ok=pred.slice(offset,offset+p.length)===p;
      offset+=p.length;stat.blocks++;stat.correctBlocks+=+ok;
      if(inverse.get(tokens[i]).length>1){stat.ambiguousBlocks++;stat.correctAmbiguousBlocks+=+ok}
    }
    const ws=segment(pred);assert(ws.join("")===pred,"bad segmentation");
    stat.exactSpaced+=+(ws.join(" ")===truth.join(" "));
    const b=new Set(boundaries(truth)),pb=boundaries(ws);
    stat.refBoundaries+=b.size;stat.predBoundaries+=pb.length;stat.correctBoundaries+=pb.filter(x=>b.has(x)).length;
    const a=new Set(spans(truth)),pa=spans(ws);
    stat.refWords+=a.size;stat.predWords+=pa.length;stat.correctWordSpans+=pa.filter(x=>a.has(x)).length;
  }
  function scores(s){
    return {...s,characterAccuracy:s.correctChars/s.chars,blockAccuracy:s.correctBlocks/s.blocks,ambiguousAccuracy:s.correctAmbiguousBlocks/s.ambiguousBlocks,boundaryF1:2*s.correctBoundaries/(s.predBoundaries+s.refBoundaries),wordSpanF1:2*s.correctWordSpans/(s.predWords+s.refWords)};
  }
  // Preselected seeds and fixed normalization, sampling, smoothing and segmentation parameters.
  const results=[];
  for(const seed of [19,2706,20261216]){
    const enc=rng(seed),uniform=rng(seed^0x9e3779b9);
    const metrics={uniform:stats(),weighted:stats(),linguistic:stats(),oracle:stats()};
    for(const row of test){
      const truth=row.join(""),blocks=truth.match(/.{1,2}/g);
      const tokens=blocks.map(p=>sample(forward.get(p),enc));
      assert(tokens.every((g,i)=>inverse.get(g).some(([p])=>p===blocks[i])),"true block absent");
      const predictions={
        uniform:tokens.map(g=>{const c=inverse.get(g);return c[Math.floor(uniform()*c.length)][0]}).join(""),
        weighted:tokens.map(g=>[...inverse.get(g)].sort((a,b)=>b[1]-a[1]||a[0].localeCompare(b[0]))[0][0]).join(""),
        linguistic:linguistic(tokens),
        oracle:truth
      };
      for(const [m,p] of Object.entries(predictions))add(metrics[m],p,row,blocks,tokens);
    }
    results.push({seed,metrics:Object.fromEntries(Object.entries(metrics).map(([m,s])=>[m,scores(s)]))});
  }
  return {category:"literal recovery",status:"exploratory control, no Voynich evaluated",training:{work:"Aeneid",rows:train.length,words:N,characters:C,vocabulary:words.size},test:{work:"De bello Gallico",rows:test.length,words:test.flat().length,characters:test.map(r=>r.join("").length).reduce((a,b)=>a+b,0),outOfVocabularyWords:test.flat().filter(w=>!words.has(w)).length},results};
}
const fs=require('node:fs'); console.log(JSON.stringify(experiment(...process.argv.slice(2).map(p=>fs.readFileSync(p,'utf8'))),null,2));
