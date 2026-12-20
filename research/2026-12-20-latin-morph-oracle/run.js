// Oracle segmentation control under frozen protocol, Node >=20. Perseus CC BY-SA 4.0; no texts redistributed here.
function oracleMorph(trainingXml,testXml){
  "use strict";
  const assert=(ok,msg)=>{if(!ok)throw Error(msg)};
  const inc=(m,k,v=1)=>m.set(k,(m.get(k)||0)+v);
  const alphabet=[..."abcdefghilmnopqrstuvxyz"],allowed=new Set(alphabet);
  const norm=s=>s.toLowerCase().normalize("NFD").replace(/\p{M}/gu,"").replace(/æ/g,"ae").replace(/œ/g,"oe").replace(/j/g,"i").replace(/k/g,"c").replace(/w/g,"v").match(/\p{L}+/gu)||[];
  const eligible=ws=>ws.length&&ws.every(w=>[...w].every(c=>allowed.has(c)));
  const rows=s=>[...s.slice(s.indexOf("<body")).matchAll(/<p\b[^>]*>([\s\S]*?)<\/p>/g)].filter(m=>!/[<&]/.test(m[1])).map(m=>norm(m[1])).filter(eligible);
  const a=rows(trainingXml),train=a.slice(0,1600);
  const validLen=ws=>ws.length>=10&&ws.length<=80;
  const dev=a.slice(1600).filter(validLen).slice(0,60),test=rows(testXml).filter(validLen).slice(0,30);
  assert(train.length===1600&&dev.length===60&&test.length===30,"corpus count");
  const wCounts=new Map(),charCounts=new Map(),biCounts=new Map(),prevCounts=new Map();
  let N=0,C=0;
  for(const ws of train){
    let prev="^";for(const w of [...ws,"$"]){inc(wCounts,w);N++;inc(biCounts,prev+"\x01"+w);inc(prevCounts,prev);prev=w;}
    for(const c of ws.join("")){inc(charCounts,c);C++;}
  }
  const vocab=[...wCounts.keys()].filter(w=>w!=="$").sort();
  const logChar=c=>Math.log(((charCounts.get(c)||0)+.5)/(C+.5*alphabet.length));
  // Original lexicon unigram baseline, trained on the same larger corpus.
  function lex(s){
    const dp=Array(s.length+1).fill(-Infinity),back=Array(s.length+1).fill(0);dp[0]=0;
    for(let i=0;i<s.length;i++){let lp=0;for(let j=i+1;j<=s.length&&j-i<=20;j++){
      lp+=logChar(s[j-1]);const w=s.slice(i,j),f=wCounts.get(w)||0;
      const score=dp[i]+(f?Math.log(.99*f/(N-train.length)):Math.log(.01*.2)+(j-i-1)*Math.log(.8)+lp);
      if(score>dp[j]){dp[j]=score;back[j]=i;}
    }}
    let ws=[];for(let e=s.length;e>0;){const k=back[e];assert(k<e,"lex backtrace");ws.push(s.slice(k,e));e=k;}return ws.reverse();
  }
  // Spaced character 4-gram, same model as the frozen Livy experiment.
  const nextChars=[...alphabet," ","$"],hist=Array.from({length:4},()=>new Map()),cnt=Array.from({length:4},()=>new Map());
  for(const ws of train){let h="^^^";for(const c of ws.join(" ")+"$"){for(let n=0;n<=3;n++){const ctx=n?h.slice(-n):"";inc(hist[n],ctx);inc(cnt[n],ctx+"\x01"+c);}h=(h+c).slice(-3);}}
  const lmCache=new Map();
  function logLM(h,c){const key=h+"\x01"+c;if(lmCache.has(key))return lmCache.get(key);
    let p=((cnt[0].get("\x01"+c)||0)+.5)/((hist[0].get("")||0)+.5*nextChars.length);
    for(let n=1;n<=3;n++){const ctx=h.slice(-n);p=((cnt[n].get(ctx+"\x01"+c)||0)+5*p)/((hist[n].get(ctx)||0)+5);}
    const l=Math.log(p);lmCache.set(key,l);return l;
  }
  function spaced(s){
    let S=new Map([["^^^",{score:0,plain:""}]]);
    for(let i=0;i<s.length;i++){
      const T=new Map();for(const [h,a] of S)for(const addSpace of (i===0?[false]:[false,true])){
        let h0=h,score=a.score,plain=a.plain;
        if(addSpace){score+=logLM(h0," ");h0=(h0+" ").slice(-3);plain+=" ";}
        score+=logLM(h0,s[i]);const h1=(h0+s[i]).slice(-3);const q=T.get(h1);
        if(!q||score>q.score)T.set(h1,{score,plain:plain+s[i]});
      }S=T;
    }
    const best=[...S].sort((a,b)=>b[1].score+logLM(b[0],"$")-a[1].score-logLM(a[0],"$"))[0];
    return best[1].plain.split(" ");
  }
  // Open-vocabulary probability model. Train on types (not token frequencies).
  // Character trigrams with beginning/end markers and normalized backoff, no
  // hand-selected Latin suffix list. Stem/ending factorization is a statistical
  // morphological proxy, not a linguistic annotation or lemmatizer.
  function spellingModel(weighted){
    const H=Array.from({length:3},()=>new Map()),T=Array.from({length:3},()=>new Map());
    for(const [w,weight] of weighted){let h="^^";for(const c of w+"$"){for(let n=0;n<=2;n++){const k=n?h.slice(-n):"";inc(H[n],k,weight);inc(T[n],k+"\x01"+c,weight);}h=(h+c).slice(-2);}}
    const cache=new Map();
    function prob(h,c){const key=h+"\x01"+c;if(cache.has(key))return cache.get(key);
      let p=((T[0].get("\x01"+c)||0)+.5)/((H[0].get("")||0)+.5*(alphabet.length+1));
      for(let n=1;n<=2;n++){const k=h.slice(-n);p=((T[n].get(k+"\x01"+c)||0)+5*p)/((H[n].get(k)||0)+5);}
      cache.set(key,p);return p;
    }
    const wc=new Map();return w=>{if(wc.has(w))return wc.get(w);let h="^^",p=1;for(const c of w+"$"){p*=prob(h,c);h=(h+c).slice(-2);}wc.set(w,p);return p;};
  }
  const spell=spellingModel(vocab.map(w=>[w,1]));
  const stems=new Map(),suffixes=new Map();let morphMass=0;
  for(const w of vocab){const k=Math.min(4,w.length-3);if(k<=0)continue;for(let n=1;n<=k;n++){const p=1/k;inc(stems,w.slice(0,-n),p);inc(suffixes,w.slice(-n),p);morphMass+=p;}}
  assert(morphMass>0,"morph mass");
  const stemSpell=spellingModel([...stems]),morphCache=new Map();
  function morph(w){
    if(morphCache.has(w))return morphCache.get(w);
    let p=0;for(let n=1;n<=Math.min(4,w.length-3);n++){
      const h=w.slice(0,-n),e=w.slice(-n);
      p+=(.8*(stems.get(h)||0)/morphMass+.2*stemSpell(h))*(suffixes.get(e)||0)/morphMass;
    }
    const q=.5*spell(w)+.5*p;morphCache.set(w,q);return q;
  }
  // Each candidate shares the same lexicon and corpus. Base distribution combines
  // empirical token frequency with an open spelling (or stem/ending) distribution.
  // Local word bigram uses interpolated count + k*base, including end of sentence.
  const configs=[
    {name:"spell_u",kind:"spell",k:0},{name:"morph_u",kind:"morph",k:0},
    {name:"spell_b20",kind:"spell",k:20},{name:"morph_b20",kind:"morph",k:20},
    {name:"spell_b5",kind:"spell",k:5},{name:"morph_b5",kind:"morph",k:5}
  ];
  const lambda=.2,baseCache=new Map();
  function base(w,kind){const key=kind+"\x01"+w;if(baseCache.has(key))return baseCache.get(key);
    const open=w==="$"?0:(kind==="morph"?morph(w):spell(w));
    const q=(1-lambda)*(wCounts.get(w)||0)/N+lambda*open;
    baseCache.set(key,q);return q;
  }
  function transition(prev,w,config){
    const b=base(w,config.kind);
    const p=config.k?((biCounts.get(prev+"\x01"+w)||0)+config.k*b)/((prevCounts.get(prev)||0)+config.k):b;
    return Math.log(p);
  }
  // Exact word-level Viterbi with previous word as state; bound word length 20
  // (same limit as original lexicon baseline), and a proper final end transition.
  function segment(s,config){
    const S=Array.from({length:s.length+1},()=>new Map());S[0].set("^",{score:0,ws:[]});
    for(let i=0;i<s.length;i++){
      if(!S[i].size)continue;
      for(let j=i+1;j<=s.length&&j-i<=20;j++){
        const w=s.slice(i,j);let best=null;
        for(const [prev,a] of S[i]){const score=a.score+transition(prev,w,config);if(!best||score>best.score)best={score,ws:a.ws.concat(w)};}
        S[j].set(w,best);
      }
    }
    const end=[...S[s.length]].sort((a,b)=>b[1].score+transition(b[0],"$",config)-a[1].score-transition(a[0],"$",config))[0];
    assert(end,"no path");return end[1].ws;
  }
  const distance=(a,b)=>{let p=Array.from({length:b.length+1},(_,i)=>i);for(let i=1;i<=a.length;i++){const q=[i];for(let j=1;j<=b.length;j++)q[j]=Math.min(p[j]+1,q[j-1]+1,p[j-1]+(a[i-1]!==b[j-1]));p=q;}return p[b.length];};
  const bounds=ws=>{let i=0;return ws.slice(0,-1).map(w=>i+=w.length)};
  function spans(ws,k){let offset=0,a=[];for(let i=0;i<ws.length;i++){if(i+k<=ws.length){const part=ws.slice(i,i+k);a.push(offset+":"+(offset+part.join("").length)+":"+part.join(" "));}offset+=ws[i].length;}return a;}
  const blank=()=>({passages:0,words:0,wordEdits:0,exactPassages:0,bRef:0,bPred:0,bTrue:0,wRef:0,wPred:0,wTrue:0,pRef:0,pPred:0,pTrue:0,examples:[]});
  function add(m,ref,pred){assert(ref.join("")===pred.join(""),"oracle letters changed");m.passages++;m.words+=ref.length;m.wordEdits+=distance(ref,pred);m.exactPassages+=+(ref.join(" ")===pred.join(" "));
    for(const [key,f] of [["b",bounds],["w",s=>spans(s,1)],["p",s=>spans(s,3)]]){let a=new Set(f(ref)),b=f(pred);m[key+"Ref"]+=a.size;m[key+"Pred"]+=b.length;m[key+"True"]+=b.filter(q=>a.has(q)).length;}
    if(m.examples.length<2)m.examples.push({reference:ref.join(" "),predicted:pred.join(" ")});
  }
  const F=(i,a,b)=>a+b?2*i/(a+b):null;
  const score=m=>({...m,wordError:m.wordEdits/m.words,wordBoundaryF1:F(m.bTrue,m.bRef,m.bPred),wordSpanF1:F(m.wTrue,m.wRef,m.wPred),threeWordSpanF1:F(m.pTrue,m.pRef,m.pPred)});
  function evaluate(data,methods){const m={};for(const [name,fn] of Object.entries(methods)){const x=blank();for(const row of data)add(x,row,fn(row.join("")));m[name]=score(x);}return m;}
  const devMethods={lex,spaced,...Object.fromEntries(configs.map(c=>[c.name,s=>segment(s,c)]))};
  const devResults=evaluate(dev,devMethods);
  const rank=(a,b)=>devResults[a.name].wordError-devResults[b.name].wordError||a.name.localeCompare(b.name);
  // Select only the contextual strength on Caesar dev, then freeze the same
  // strength in the spelling/morphology ablation on Tacitus.
  const chosen=[...configs.filter(c=>c.kind==="morph")].sort(rank)[0];
  const matched=configs.find(c=>c.kind==="spell"&&c.k===chosen.k);
  const testMethods={lex,spaced,spellMatched:s=>segment(s,matched),morphChosen:s=>segment(s,chosen)};
  const testResults=evaluate(test,testMethods);
  const improvement=testResults.spaced.wordError-testResults.morphChosen.wordError;
  const phraseGain=testResults.morphChosen.threeWordSpanF1-testResults.spaced.threeWordSpanF1;
  return {protocol:"Oracle Latin word segmentation, type spelling and learned stem-ending mixture; no ciphertext",versions:{corpus:"ec4cd4eacc2fb15239e769bb45e8cc4770ee2412",prior:"36e132a50204005901cf02a134f45355de86abb1"},parameters:{trainingFirstLines:6000,trainRows:1600,devRows:60,heldoutRows:30,maxWordLength:20,openMass:lambda,stemFallback:.2,morphMix:.5,backoff:5,contextCandidates:[0,5,20],primaryGate:">=0.05 absolute WER reduction vs spaced and >=0.05 three-word span F1 improvement; exact passages reported separately"},train:{rows:train.length,words:N-train.length,letters:C,vocab:vocab.length,stems:stems.size,suffixes:suffixes.size},dev:{rows:dev.length,words:dev.flat().length,author:"Caesar, subsequent disjoint passages"},test:{rows:test.length,author:"Tacitus, Agricola",words:test.flat().length,letters:test.flat().join("").length,oov:test.flat().filter(w=>!wCounts.has(w)).length},chosen,matched,devResults,testResults,primary:{improvement,phraseGain,passed:improvement>=.05&&phraseGain>=.05},limitations:["Statistical stem/ending proxy; not true linguistic morphology or lemmatization.","Oracle receives correct letters; no inference about the cipher.","No test hyperparameter selection; one new author, 30 passages, no uncertainty estimate.","Word length capped at 20; references may exceed it.","Word span and three-word span F1 use exact offsets and exact strings.","No Voynich folios or ciphertext evaluated."]};
}
if(typeof module!=='undefined')module.exports=oracleMorph;
if(typeof require!=='undefined'&&require.main===module){const fs=require('node:fs');console.log(JSON.stringify(oracleMorph(...process.argv.slice(2).map(p=>fs.readFileSync(p,'utf8'))),null,2));}
