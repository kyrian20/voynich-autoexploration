#!/usr/bin/env node
const fs=require("node:fs");
const V="aeiou", F="eioua", TRUE="uaeio";
const C=[
{name:"Latin",path:"data/reference_corpora/latin/caesar_de_bello_gallico_latin.txt",anchor:"GALLIA est omnis",encoding:"latin1",blob:"5c97ce10bcc81960dccd440b7a6fefd97b3d4626"},
{name:"Italian",path:"data/reference_corpora/italian/dante_divina_commedia.txt",anchor:"Nel mezzo del cammin",encoding:"utf8",blob:"97bcdbe34b864bbb2ef4dc31abc39a6005a162c9"}];
function tok(s){return s.normalize("NFD").replace(/\p{M}/gu,"").toLowerCase().match(/[a-z]+/g)||[]}
function perms(s){return s.length<2?[s]:[...s].flatMap((c,i)=>perms(s.slice(0,i)+s.slice(i+1)).map(x=>c+x))}
const K=perms(V);
function enc(s){return s.replace(/[aeiou]/g,c=>F[V.indexOf(c)])}
function dec(s,k){return s.replace(/[aeiou]/g,c=>k[V.indexOf(c)])}
function cuts(s,d){let a=[];for(let i=1;i<s.length;i++)if(d.has(s.slice(0,i))&&d.has(s.slice(i)))a.push(i);return a}
function pairs(lines){return lines.flatMap(l=>{let w=tok(l);return w.slice(1).map((b,i)=>({a:w[i],b,c:enc(w[i]+b)}))})}
function empty(){return{n:0,unique:0,ambiguous:0,wrongUnique:0,wrongAmbiguous:0,zero:0}}
function evaluate(test,d,k){let o=empty(),exact=0,keyLetters=0;for(let i=0;i<5;i++)if(k[i]===TRUE[i])keyLetters++;for(const p of test){let x=dec(p.c,k),orig=p.a+p.b;if(x===orig)exact++;let z=cuts(x,d);o.n++;if(x===orig&&z.includes(p.a.length))o[z.length===1?"unique":"ambiguous"]++;else o[z.length===0?"zero":z.length===1?"wrongUnique":"wrongAmbiguous"]++}return{key_letters_correct:keyLetters,exact_decrypted_pairs:exact,heldout_counts:o}}
function run(cal,test,d,name){let scores=K.map(k=>cal.reduce((n,p)=>n+(cuts(dec(p.c,k),d).length===1),0)),m=Math.max(...scores),w=scores.flatMap((s,i)=>s===m?[i]:[]),o={dictionary:name,dictionary_size:d.size,calibration_pairs:cal.length,max_score:m,tied_indices:w,score_vector:scores};if(w.length!==1)return{...o,status:"ABSTAIN_TIE",selected_decode:null};let key=K[w[0]];return{...o,status:"SELECTED",selected_decode:key,true_inverse:key===TRUE,...evaluate(test,d,key)}}
function load(c){let s=fs.readFileSync(c.path,c.encoding),at=s.indexOf(c.anchor);if(at<0)throw Error("anchor");let l=s.slice(at).split(/\r?\n/).slice(0,1000);if(l.length!==1000)throw Error("lines");return{c,l,d:new Set(l.slice(0,500).flatMap(tok)),cal:pairs(l.slice(500,600)),test:pairs(l.slice(600))}}
let D=C.map(load);
console.log(JSON.stringify(D.map((x,i)=>({corpus:x.c.name,source_blob:x.c.blob,lines:1000,dictionary_size:x.d.size,calibration_pairs:x.cal.length,heldout_pairs:x.test.length,own_dictionary:run(x.cal,x.test,x.d,x.c.name),cross_language_dictionary:run(x.cal,x.test,D[1-i].d,D[1-i].c.name)})),null,2));
