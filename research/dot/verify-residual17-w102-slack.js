"use strict";
const ABC="0123456";const cls=p=>{const x=p.indexOf("0");return p.slice(x)+p.slice(0,x);};const rename=(e,p)=>[...e].map(c=>p[+c]).join("");
function permutations(p,t,cb){if(!t){cb(p);return;}for(let j=0;j<t.length;j++)permutations(p+t[j],t.slice(0,j)+t.slice(j+1),cb);}
function weight(a,b){for(let j=1;j<=7;j++)if(a.slice(j)===b.slice(0,7-j))return j;}
function successors(a,w){const out=[];permutations(a.slice(w),a.slice(0,w),p=>{if(weight(a,p)!==w)throw Error("bad seam");out.push(p);});return out;}
function spliceQuota({db,groups},optimized,{H,L,N},initial,opts={}){
 const id=new Map();permutations("0","123456",p=>id.set(p,id.size));
 const reserve=new Map(),shifts=[0,0,3,6];
 const quotas=initial.reduce((a,d)=>a+(1<<shifts[d]),0),hasSlot=(q,d)=>d===0||((q>>shifts[d])&7)>0;
 const pay=(q,d)=>d===0?q:q-(1<<shifts[d]);
 function can(k,h,q){
  if(h<0)return false;
  if(!k)return h===0&&q===0;
  const key=(k*(H+1)+h)*512+q;
  if(reserve.has(key))return reserve.get(key);
  const possible=groups.some(g=>hasSlot(q,g.d)&&can(k-1,h-g.h,pay(q,g.d)));
  reserve.set(key,possible);return possible;
 }
 const shared=opts.shared??{},S=shared.S??new Map(),relative=shared.relative??new Map(),cache=shared.cache??new Map(),maps=shared.maps??new Map(),used=new Uint8Array(720),depth=Array(N+1).fill(0);
 const words=[...id.keys()], canonical=db.map(t=>t.es.map(e=>id.get(cls(e)))),one=words.map((_,i)=>1n<<BigInt(i));
 const next=e=>{if(!S.has(e))S.set(e,successors(e,4));return S.get(e);};
 function literalMap(p){if(!maps.has(p))maps.set(p,Uint16Array.from(words,e=>id.get(cls(rename(e,p)))));return maps.get(p);}
 function geo(i,p){
  const key=i+":"+p;if(cache.has(key))return cache.get(key);
  const table=literalMap(p),es=optimized?null:Uint16Array.from(canonical[i],x=>table[x]),exit=rename(db[i].exit,p);
  let bits=0n;if(optimized)for(const x of canonical[i])bits|=one[table[x]];
  const state={es:optimized?null:es,exit,bits};if(cache.size>=180000)cache.clear();cache.set(key,state);return state;
 }
 function pair(a,i){
  const key=a+":"+i;if(relative.has(key))return relative.get(key);
  const base=geo(a,ABC).bits,p=next(db[a].exit).filter(q=>(base&geo(i,q).bits)===0n);
  relative.set(key,p);return p;
 }
 const directPairs=shared.directPairs??new Map(),previous=canonical.map(a=>new Set(a));
 function plainPair(a,i){
  const key=a+':'+i;if(directPairs.has(key))return directPairs.get(key);
  const pairs=[];
  for(const q of next(db[a].exit)){
   const table=literalMap(q);
   if(canonical[i].every(x=>!previous[a].has(table[x])))pairs.push(q);
  }
  directPairs.set(key,pairs);return pairs;
 }
 let full=0,nodes=0,limited=false;const tails={};const t0=Date.now();
 function walk(k,a,p,e,h,l,seen,quota){
  if(++nodes%4096===0&&(Date.now()-t0>(opts.ms??Infinity)||nodes>(opts.nodes??Infinity)))limited=true;
  if(limited)return;
  depth[k]++;
  if(k===N-1){const key=h+":"+l+":"+quota;tails[key]=(tails[key]??0)+1;}
  if(k===N){if(h||l||quota)throw Error("wrong leaf");full++;return;}

  if(!optimized){
   const valid=groups.filter(g=>hasSlot(quota,g.d)&&can(N-k-1,h-g.h,pay(quota,g.d)));
   for(const g of valid)for(const i of g.ids){
    const list=k===0?[ABC]:plainPair(a,i).map(q=>rename(q,p));
    for(const q of list){
     const table=literalMap(q),row=canonical[i];let clash=false;
     for(const x of row)if(used[table[x]]){clash=true;break;}
     if(clash)continue;
     for(const x of row)used[table[x]]=1;
     walk(k+1,i,q,rename(db[i].exit,q),h-g.h,l-g.l,0n,pay(quota,g.d));
     for(const x of row)used[table[x]]=0;
     if(limited)return;
    }
   }
   return;
  }
  for(const g of groups)if(hasSlot(quota,g.d)&&can(N-k-1,h-g.h,pay(quota,g.d)))for(const i of g.ids){
   const list=k===0?[ABC]:optimized?pair(a,i).map(q=>rename(q,p)):next(e);
   for(const q of list){
    const state=geo(i,q);
    if(optimized){
     if(state.bits&seen)continue;
     walk(k+1,i,q,state.exit,h-g.h,l-g.l,seen|state.bits,pay(quota,g.d));
    }else{
     if(state.es.some(c=>used[c]))continue;
     for(const c of state.es)used[c]=1;
     walk(k+1,i,q,state.exit,h-g.h,l-g.l,0n,pay(quota,g.d));
     for(const c of state.es)used[c]=0;
    }
    if(limited)return;
   }
  }
 }
 walk(0,-1,"","",H,L,0n,quotas);
 return {full,depth,nodes,limited,tails,ms:Date.now()-t0};
}

const expected={
 "o3+o3": {
  "labels": [
   "o3",
   "o3"
  ],
  "chains": 55,
  "depth": [
   1,
   55,
   2966,
   22847,
   98368,
   281270,
   412435,
   220206,
   49505,
   4576,
   16,
   0,
   0
  ],
  "tails": {}
 },
 "e3+e3": {
  "labels": [
   "e3",
   "e3"
  ],
  "chains": 84,
  "depth": [
   1,
   84,
   6374,
   44996,
   172882,
   405176,
   468485,
   247308,
   124823,
   46220,
   7328,
   128,
   0
  ],
  "tails": {
   "16:34:1": 128
  }
 },
 "o2+o4": {
  "labels": [
   "o2",
   "o4"
  ],
  "chains": 243,
  "depth": [
   1,
   243,
   6874,
   42871,
   170780,
   460151,
   619957,
   299614,
   54864,
   11704,
   160,
   0,
   0
  ],
  "tails": {}
 }
};

function checkW102(text,label,tool){
 const e=expected[label];if(!e)throw Error("unknown verified quota");
 const cap=text.trim().split(/\r?\n/).find(s=>s.startsWith("0:")).split(":")[1].trim().split(/\s+/).map(Number),t={H:36,L:126,N:12,capSum:132,shapes:73};
 if(cap.length<37||cap.some(x=>!Number.isSafeInteger(x)))throw Error("invalid cap");
 const key=(h,l)=>(h%2?"o":"e")+(5+2*h-l),all=tool.shapeOptions(cap,t);
 if(all.some(([h,l])=>5+2*h-l<0||h%2&&5+2*h-l<2))throw Error("invalid arithmetic envelope");
 const idx=new Map([...new Set(e.labels)].map((x,i)=>[x,i+1])),init=e.labels.map(x=>idx.get(x));
 const shapes=all.filter(([h,l])=>key(h,l)==="e0"||idx.has(key(h,l)));
 const a=tool.makeCatalogue(cap,shapes,true),b=tool.makeCatalogue(cap,shapes,false);
 if(a.db.length!==e.chains||JSON.stringify(a.db.map(x=>x.es))!==JSON.stringify(b.db.map(x=>x.es)))throw Error("catalogue mismatch");
 for(const c of [a,b])c.groups=c.groups.map(g=>({...g,d:idx.get(key(g.h,g.l))??0}));
 const left=spliceQuota(a,true,t,init),right=spliceQuota(b,false,t,init),hash=x=>JSON.stringify(Object.entries(x).sort());
 if([left,right].some(x=>x.limited||x.full||String(x.depth)!==String(e.depth)||hash(x.tails)!==hash(e.tails)))throw Error("splice mismatch");
 return {label,chains:e.chains,depth:e.depth,tails:e.tails};
}
if(typeof require!=="undefined"&&require.main===module){
 const fs=require("node:fs"),crypto=require("node:crypto"),tool=require("./verify-residual17-near-max-kernel.js"),raw=fs.readFileSync(process.argv[2]);
 const id=crypto.createHash("sha1").update("blob "+raw.length+"\0").update(raw).digest("hex");
 if(id!=="7a586e78788179679737c6ffa961eb1e7fb00abb")throw Error("unexpected source table");
 for(const label of process.argv[3]?[process.argv[3]]:Object.keys(expected))console.log(JSON.stringify(checkW102(raw.toString("utf8"),label,tool)));
}
if(typeof module!=="undefined")module.exports={checkW102};
