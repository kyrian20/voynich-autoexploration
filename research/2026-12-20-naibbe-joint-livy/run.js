// Joint word-aware pilot, Node.js >=20. Mapping derived from prior frozen Sallust test. Naibbe MIT; Perseus CC BY-SA 4.0 unless noted.
function runModels(alphabet,forward,inverse,trainingXml,testXml){
  const assert=(ok,msg)=>{if(!ok)throw Error(msg)};
  const inc=(m,k,v=1)=>m.set(k,(m.get(k)||0)+v);
  const alphabetSet=new Set(alphabet);
  const norm=s=>s.toLowerCase().normalize("NFD").replace(/\p{M}/gu,"").replace(/æ/g,"ae").replace(/œ/g,"oe").replace(/j/g,"i").replace(/k/g,"c").replace(/w/g,"v").match(/\p{L}+/gu)||[];
  const eligible=ws=>ws.length&&ws.every(w=>[...w].every(c=>alphabetSet.has(c)));
  const rows=s=>[...s.matchAll(/<p\b[^>]*>([\s\S]*?)<\/p>/g)].filter(m=>!/[<&]/.test(m[1])).map(m=>norm(m[1])).filter(eligible);
  const train=rows(trainingXml.slice(trainingXml.indexOf("<body")));
  assert(train.length>=500,"expected >=500 eligible training paragraphs");
  const book=testXml.indexOf('subtype="book" n="1"');
  assert(book>=0,"book I not found");
  const test=rows(testXml.slice(book)).filter(ws=>ws.length>=10&&ws.length<=80).slice(0,30);
  assert(test.length===30,"test size");
  const N=train.flat().length,C=train.flat().join("").length,words=new Map(),chars=new Map(),trans=new Map(),out=new Map();
  for(const row of train){for(const w of row)inc(words,w);let prev="^";for(const c of row.join("")){inc(chars,c);inc(trans,prev+c);inc(out,prev);prev=c;}}
  const lchar=c=>Math.log(((chars.get(c)||0)+.5)/(C+.5*alphabet.length));
  const ltrans=(prev,c)=>Math.log(((trans.get(prev+c)||0)+.5)/((out.get(prev)||0)+.5*alphabet.length));
  function segmentLex(s){
    const dp=Array(s.length+1).fill(-Infinity),back=Array(s.length+1).fill(0);dp[0]=0;
    for(let i=0;i<s.length;i++){let lp=0;for(let j=i+1;j<=s.length&&j-i<=20;j++){
      lp+=lchar(s[j-1]);const w=s.slice(i,j),f=words.get(w)||0;
      const score=dp[i]+(f?Math.log(.99*f/N):Math.log(.01*.2)+(j-i-1)*Math.log(.8)+lp);
      if(score>dp[j]){dp[j]=score;back[j]=i;}
    }}
    let ws=[];for(let e=s.length;e>0;){const a=back[e];assert(a<e,"segment");ws.push(s.slice(a,e));e=a;}return ws.reverse();
  }
  // Frozen hierarchical interpolated character 4-gram, including real spaces and
  // EOS, with backoff count 5. No tuning on test authors. Prevent leading/consecutive/trailing spaces.
  const nextChars=[...alphabet," ","$"],hist=Array.from({length:4},()=>new Map()),cnt=Array.from({length:4},()=>new Map());
  for(const ws of train){
    let h="^^^";for(const ch of ws.join(" ")+"$"){for(let n=0;n<=3;n++){const ctx=n?h.slice(-n):"";inc(hist[n],ctx);inc(cnt[n],ctx+"\x01"+ch);}h=(h+ch).slice(-3);}
  }
  const lmCache=new Map();
  function prob(h,ch){
    const key=h+"\x01"+ch;if(lmCache.has(key))return lmCache.get(key);
    let p=((cnt[0].get("\x01"+ch)||0)+.5)/((hist[0].get("")||0)+.5*nextChars.length);
    for(let n=1;n<=3;n++){const ctx=h.slice(-n);p=((cnt[n].get(ctx+"\x01"+ch)||0)+5*p)/((hist[n].get(ctx)||0)+5);}
    const log=Math.log(p);lmCache.set(key,log);return log;
  }
  function advance(h,c){return [(h+c).slice(-3),prob(h,c)]}
  const letterCache=new Map();
  function emit(h,p,initial){
    const key=h+"\x01"+p+"\x01"+initial;if(letterCache.has(key))return letterCache.get(key);
    let states=[{h,s:0,t:""}];
    for(let k=0;k<p.length;k++){
      const nxt=[];
      for(const path of states)for(const space of (initial&&k===0?[false]:[false,true])){
        let h0=path.h,s=path.s,t=path.t;
        if(space){const [h1,l]=advance(h0," ");h0=h1;s+=l;t+=" ";}
        const [h1,l]=advance(h0,p[k]);nxt.push({h:h1,s:s+l,t:t+p[k]});
      }
      states=nxt;
    }
    letterCache.set(key,states);return states;
  }
  function keep(map,h,x){const old=map.get(h);if(!old||x.score>old.score)map.set(h,x);}
  function best(states,final){return [...states.values()].sort((a,b)=>(b.score+(final?prob(b.h,"$"):0))-(a.score+(final?prob(a.h,"$"):0)))[0]}
  // Exact oracle word segmentation under the spaced character model.
  function segmentLM(s){
    let S=new Map([["^^^",{h:"^^^",score:0,plain:""}]]);
    for(let i=0;i<s.length;i++){const T=new Map();for(const a of S.values())for(const b of emit(a.h,s[i],i===0))keep(T,b.h,{h:b.h,score:a.score+b.s,plain:a.plain+b.t});S=T;}
    return best(S,true).plain.split(" ");
  }
  const rng=seed=>()=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed/4294967296};
  const sample=(opts,random)=>{let x=random();for(const [g,p] of opts){x-=p;if(x<0)return g;}return opts.at(-1)[0];};
  const bound=xs=>{let i=0;return xs.slice(0,-1).map(w=>i+=w.length)};
  const spans=xs=>{let i=0;return xs.map(w=>{const a=i;i+=w.length;return a+":"+i+":"+w})};
  function distance(a,b){let p=Array.from({length:b.length+1},(_,i)=>i);for(let i=1;i<=a.length;i++){const q=[i];for(let j=1;j<=b.length;j++)q[j]=Math.min(p[j]+1,q[j-1]+1,p[j-1]+(a[i-1]!==b[j-1]));p=q;}return p[b.length];}
  const maxGlyph=Math.max(...[...inverse.keys()].map(g=>g.length));
  // Known pairwise toy generator; same observation channel as previous frozen test.
  // Exact bigram Viterbi for baseline, 64-state beam for joint 4-gram (at each offset).
  function decode(cipher,marks,r,joint,beam=64){
    const n=cipher.length,S=Array.from({length:n+1},()=>new Map());let h0=joint?"^^^":"^";
    S[0].set(h0,{h:h0,score:0,plain:"",tokens:[]});
    for(let i=0;i<n;i++){
      if(!S[i].size)continue;
      let states=[...S[i].values()];
      if(joint&&states.length>beam)states=states.sort((a,b)=>b.score-a.score).slice(0,beam);
      let internal=0;
      for(let j=i+1;j<=n&&j-i<=maxGlyph;j++){
        if(j>i+1){const p=marks.has(j-1)?r:1-r;if(!p)break;internal+=Math.log(p);}
        const g=cipher.slice(i,j),opts=inverse.get(g);if(!opts)continue;
        const edge=j===n?1:(marks.has(j)?1-r:r);if(!edge)continue;
        const common=internal+Math.log(edge);
        for(const a of states)for(const [p,w] of opts){
          if(j!==n&&p.length!==2)continue;
          if(joint){
            for(const b of emit(a.h,p,i===0))keep(S[j],b.h,{h:b.h,score:a.score+common+Math.log(w)+b.s,plain:a.plain+b.t,tokens:[...a.tokens,g]});
          }else{
            let h=a.h,l=0;for(const c of p){l+=ltrans(h,c);h=c;}
            keep(S[j],h,{h,score:a.score+common+Math.log(w)+l,plain:a.plain+p,tokens:[...a.tokens,g]});
          }
        }
      }
      S[i].clear(); // earlier offsets are never revisited.
    }
    assert(S[n].size,"no decoding path");
    return best(S[n],joint);
  }
  const blank=()=>({runs:0,letters:0,letterEdits:0,exactLetters:0,words:0,wordEdits:0,exactSpaced:0,wordRefBounds:0,wordPredBounds:0,wordTrueBounds:0,wordRefSpans:0,wordPredSpans:0,wordTrueSpans:0,glyphRefBounds:0,glyphPredBounds:0,glyphTrueBounds:0,examples:[]});
  function add(m,ref,ws,tokens,predTokens){
    const a=ref.join(""),b=ws.join("");m.runs++;m.letters+=a.length;m.letterEdits+=distance(a,b);m.exactLetters+=+(a===b);m.words+=ref.length;m.wordEdits+=distance(ref,ws);m.exactSpaced+=+(ref.join(" ")===ws.join(" "));
    for(const [name,func] of [["wordBound",bound],["wordSpan",spans]]){const s=new Set(func(ref)),t=func(ws),base=name==="wordBound"?"word":"word";if(name==="wordBound"){m.wordRefBounds+=s.size;m.wordPredBounds+=t.length;m.wordTrueBounds+=t.filter(v=>s.has(v)).length;}else{m.wordRefSpans+=s.size;m.wordPredSpans+=t.length;m.wordTrueSpans+=t.filter(v=>s.has(v)).length;}}
    if(tokens){const s=new Set(bound(tokens)),t=bound(predTokens);m.glyphRefBounds+=s.size;m.glyphPredBounds+=t.length;m.glyphTrueBounds+=t.filter(v=>s.has(v)).length;}
    if(m.examples.length<2)m.examples.push({ref:ref.join(" "),pred:ws.join(" ")});
  }
  const F=(i,a,b)=>a+b?2*i/(a+b):null;
  const score=s=>({...s,letterError:s.letterEdits/s.letters,wordError:s.wordEdits/s.words,wordBoundaryF1:F(s.wordTrueBounds,s.wordRefBounds,s.wordPredBounds),wordSpanF1:F(s.wordTrueSpans,s.wordRefSpans,s.wordPredSpans),glyphBoundaryF1:F(s.glyphTrueBounds,s.glyphRefBounds,s.glyphPredBounds)});
  const m={oracleLex:blank(),oracleLM:blank()};
  const rates=[0,.25,.5];for(const r of rates)for(const k of ["baseline","twoStageLM","jointLM"])m[k+"_"+r]=blank();
  for(const row of test){const t=row.join("");add(m.oracleLex,row,segmentLex(t));add(m.oracleLM,row,segmentLM(t));}
  const noiseCounts={};
  for(const r of rates)noiseCounts[r]={inserted:0,deleted:0};
  for(const seed of [19,2706,20261216]){
    const enc=rng(seed),noise=rng(seed^0x4e6f6973);
    for(const row of test){
      const truth=row.join(""),blocks=truth.match(/.{1,2}/g),tokens=blocks.map(p=>sample(forward.get(p),enc)),cipher=tokens.join(""),marks=new Set(bound(tokens));
      assert(tokens.every((g,i)=>inverse.get(g).some(([p])=>p===blocks[i])),"true block absent");
      const random=Array.from({length:cipher.length},()=>noise());
      for(const r of rates){
        const noisy=new Set();for(let q=1;q<cipher.length;q++)if(marks.has(q)!==(random[q]<r))noisy.add(q);
        noiseCounts[r].inserted+=[...noisy].filter(q=>!marks.has(q)).length;noiseCounts[r].deleted+=[...marks].filter(q=>!noisy.has(q)).length;
        const a=decode(cipher,noisy,r,false),b=decode(cipher,noisy,r,true);
        assert(a.tokens.join("")===cipher&&b.tokens.join("")===cipher,"invalid token partition");
        if(r===0)assert(a.tokens.join("|")===tokens.join("|")&&b.tokens.join("|")===tokens.join("|"),"zero noise partition");
        const joint=b.plain.split(" ");
        assert(!joint.some(w=>!w),"invalid joint spaces");
        add(m["baseline_"+r],row,segmentLex(a.plain),tokens,a.tokens);
        add(m["twoStageLM_"+r],row,segmentLM(a.plain),tokens,a.tokens);
        add(m["jointLM_"+r],row,joint,tokens,b.tokens);
      }
    }
  }
  return {protocol:"Joint spaced character 4-gram decoder versus two-stage baseline; Caesar training, Livy held-out author",sourceRef:"ec4cd4eacc2fb15239e769bb45e8cc4770ee2412",tableRef:"5145f526b52741a6dca14201147f687e62c7162e",parameters:{nGram:4,backoff:5,beam:64,noiseRates:rates,seeds:[19,2706,20261216],noiseSeedXor:"0x4e6f6973",trainingFirstLines:2000,testFirstLines:1500},train:{rows:train.length,letters:C,words:N},test:{rows:test.length,letters:test.flat().join("").length,words:test.flat().length,outOfVocabularyWords:test.flat().filter(x=>!words.has(x)).length},noiseCounts,results:Object.fromEntries(Object.entries(m).map(([k,v])=>[k,score(v)])),limitations:["Toy cipher with known plaintext pair rule; decoder receives correct noise rate.","Same 30 texts across three seeds; no independence claim.","Oracle segmentation tested once per text; cipher recovery tested 90 times.","Joint algorithm beam approximation, not guaranteed maximum.","F1 uses absolute plaintext offsets and may penalize displacement; edit distances are separately reported.","No historical Voynich folios processed."]};
}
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
  return runModels(alphabet,forward,inverse,trainingXml,testXml);
}
if(typeof module!=='undefined')module.exports=experiment;
if(typeof require!=='undefined'&&require.main===module){const fs=require('node:fs');console.log(JSON.stringify(experiment(...process.argv.slice(2).map(p=>fs.readFileSync(p,'utf8'))),null,2));}
