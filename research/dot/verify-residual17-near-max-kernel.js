
"use strict";
const ABC="0123456",H=33,L=123,N=12;
const cls=p=>{const x=p.indexOf("0");return p.slice(x)+p.slice(0,x);};
const tau=p=>p.slice(1,-1)+p[0]+p.at(-1),inverse=p=>p.at(-1)+p.slice(0,-1);
const rename=(e,p)=>[...e].map(c=>p[+c]).join("");
function permutations(p,t,cb){if(!t){cb(p);return;}for(let j=0;j<t.length;j++)permutations(p+t[j],t.slice(0,j)+t.slice(j+1),cb);}
function weight(a,b){for(let j=1;j<=7;j++)if(a.slice(j)===b.slice(0,7-j))return j;}
function successors(a,w){const out=[];permutations(a.slice(w),a.slice(0,w),p=>{if(weight(a,p)!==w)throw Error("bad seam");out.push(p);});return out;}

function shapeOptions(cap){
 const d=Array.from({length:N+1},()=>Array(H+1).fill(-Infinity));d[0][0]=0;
 for(let k=1;k<=N;k++)for(let h=0;h<=H;h++)for(let b=0;b<=h;b++)d[k][h]=Math.max(d[k][h],d[k-1][h-b]+cap[b]);
 if(d[N][H]!==124)throw Error("wrong cap");
 const opts=[];
 for(let h=0;h<=H;h++)for(let l=cap[h];l>=Math.max(1,L-d[N-1][H-h]);l--)opts.push([h,l]);
 if(opts.length!==18)throw Error("wrong shape family");
 return opts;
}

function makeCatalogue(cap,options,intervals){
 const ps=[],ix=new Map();permutations("",ABC,p=>{ix.set(p,ps.length);ps.push(p);});
 const cid=ps.map(p=>ix.get(cls(p))),tw=ps.map(p=>ix.get(tau(p))),links=ps.map(p=>successors(inverse(p),3).map(q=>ix.get(q)));
 const groups=[],db=[];
 for(const [H0,L0] of options){
  const used=new Uint8Array(720),sequence=[],pre=[0],ids=[];
  function grow(first,h,r){
   const saved=sequence.length;
   for(let k=1,p=first;k<=6;k++,p=tw[p]){
    const c=cid[p];if(used[c])break;used[c]=1;sequence.push(p);
    const rest=h-(6-k),left=L0-r-1,prefix=H0-rest;
    if(rest<0||rest>5*left||left>cap[rest])continue;
    if(intervals&&pre.some((old,j)=>r+1-j>cap[prefix-old]))continue;
    if(left===0){
     const es=sequence.map(i=>ps[i]);
     ids.push(db.length);db.push({es,exit:inverse(ps[p]),canonical:new Set(es.map(cls))});
    }else{
     pre.push(prefix);
     for(const q of links[p])if(!used[cid[q]])grow(q,rest,r+1);
     pre.pop();
    }
   }
   while(sequence.length>saved)used[cid[sequence.pop()]]=0;
  }
  grow(0,H0,0);if(ids.some(i=>db[i].es.length!==6*L0-H0))throw Error("chain accounting");
  if(ids.length)groups.push({h:H0,l:L0,ids});
 }
 return {db,groups};
}

function splice({db,groups},optimized){
 const id=new Map();permutations("0","123456",p=>id.set(p,id.size));
 const d=Array.from({length:N+1},()=>Array(H+1).fill(0n));d[0][0]=1n;
 const clip=(1n<<BigInt(L+1))-1n;
 for(let k=1;k<=N;k++)for(let h=0;h<=H;h++)for(const g of groups)if(g.h<=h)d[k][h]|=(d[k-1][h-g.h]<<BigInt(g.l))&clip;
 const has=(k,h,l)=>h>=0&&l>=0&&(d[k][h]&(1n<<BigInt(l)))!==0n;
 const S=new Map(),relative=new Map(),cache=new Map(),used=new Uint8Array(720),depth=Array(N+1).fill(0);
 const next=e=>{if(!S.has(e))S.set(e,successors(e,4));return S.get(e);};
 function geo(i,p){
  const key=i+":"+p;if(cache.has(key))return cache.get(key);
  const es=db[i].es.map(e=>id.get(cls(rename(e,p)))),exit=rename(db[i].exit,p);
  let bits=0n;for(const x of es)bits|=1n<<BigInt(x);
  const state={es,exit,bits};cache.set(key,state);return state;
 }
 function pair(a,i){
  const key=a+":"+i;if(relative.has(key))return relative.get(key);
  const p=next(db[a].exit).filter(q=>db[i].es.every(e=>!db[a].canonical.has(cls(rename(e,q)))));
  relative.set(key,p);return p;
 }
 let full=0;
 function walk(k,a,p,e,h,l,seen){
  depth[k]++;
  if(k===N){if(h||l)throw Error("wrong leaf");full++;return;}
  for(const g of groups)if(has(N-k-1,h-g.h,l-g.l))for(const i of g.ids){
   const list=k===0?[ABC]:optimized?pair(a,i).map(q=>rename(q,p)):next(e);
   for(const q of list){
    const state=geo(i,q);
    if(optimized){
     if(state.bits&seen)continue;
     walk(k+1,i,q,state.exit,h-g.h,l-g.l,seen|state.bits);
    }else{
     if(state.es.some(c=>used[c]))continue;
     for(const c of state.es)used[c]=1;
     walk(k+1,i,q,state.exit,h-g.h,l-g.l,0n);
     for(const c of state.es)used[c]=0;
    }
   }
  }
 }
 walk(0,-1,"","",H,L,0n);
 return {full,depth};
}
function checkNearMax(text){
 const cap=text.trim().split(/\r?\n/).find(s=>s.startsWith("0:")).split(":")[1].trim().split(/\s+/).map(Number);
 if(cap.length<H+1||cap.some(x=>!Number.isSafeInteger(x)))throw Error("invalid cap table");
 const o=shapeOptions(cap),a=makeCatalogue(cap,o,true),b=makeCatalogue(cap,o,false);
 if(JSON.stringify(a.db.map(x=>x.es))!==JSON.stringify(b.db.map(x=>x.es))||JSON.stringify(a.groups)!==JSON.stringify(b.groups))throw Error("catalogue disagreements");
 const fast=splice(a,true),plain=splice(b,false);
 if(JSON.stringify(fast)!==JSON.stringify(plain)||fast.full!==0||fast.depth.reduce((a,b)=>a+b,0)!==355385)throw Error("splice regression");
 return {shapes:a.groups.map(g=>[g.h,g.l,g.ids.length]),normalizedChains:a.db.length,...fast};
}
if(typeof require!=="undefined"&&require.main===module){
 const fs=require("node:fs"),crypto=require("node:crypto"),raw=fs.readFileSync(process.argv[2]);
 const id=crypto.createHash("sha1").update("blob "+raw.length+"\0").update(raw).digest("hex");
 if(id!=="7a586e78788179679737c6ffa961eb1e7fb00abb")throw Error("unexpected source table");
 console.log(JSON.stringify(checkNearMax(raw.toString("utf8"))));
}
if(typeof module!=="undefined")module.exports={checkNearMax,shapeOptions,makeCatalogue,splice};
