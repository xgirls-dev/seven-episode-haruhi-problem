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
 const S=new Map(),relative=new Map(),cache=new Map(),maps=new Map(),used=new Uint8Array(720),depth=Array(N+1).fill(0);
 const words=[...id.keys()], canonical=db.map(t=>t.es.map(e=>id.get(cls(e))));
 const next=e=>{if(!S.has(e))S.set(e,successors(e,4));return S.get(e);};
 function literalMap(p){if(!maps.has(p))maps.set(p,Uint16Array.from(words,e=>id.get(cls(rename(e,p)))));return maps.get(p);}
 function geo(i,p){
  const key=i+":"+p;if(cache.has(key))return cache.get(key);
  const table=literalMap(p),es=Uint16Array.from(canonical[i],x=>table[x]),exit=rename(db[i].exit,p);
  let bits=0n;if(optimized)for(const x of es)bits|=1n<<BigInt(x);
  const state={es:optimized?null:es,exit,bits};if(cache.size>=120000)cache.clear();cache.set(key,state);return state;
 }
 function pair(a,i){
  const key=a+":"+i;if(relative.has(key))return relative.get(key);
  const p=next(db[a].exit).filter(q=>db[i].es.every(e=>!db[a].canonical.has(cls(rename(e,q)))));
  relative.set(key,p);return p;
 }
 let full=0,nodes=0,limited=false;const t0=Date.now();
 function walk(k,a,p,e,h,l,seen,quota){
  if(++nodes%4096===0&&(Date.now()-t0>(opts.ms??Infinity)||nodes>(opts.nodes??Infinity)))limited=true;
  if(limited)return;
  depth[k]++;
  if(k===N){if(h||l||quota)throw Error("wrong leaf");full++;return;}

  if(!optimized){
   const valid=groups.filter(g=>hasSlot(quota,g.d)&&can(N-k-1,h-g.h,pay(quota,g.d)));
   const literal=k===0?[ABC]:next(e);
   for(const q of literal){
    const table=literalMap(q);
    if(used[table[0]])continue; // every local chain starts in class 0123456
    for(const g of valid)for(const i of g.ids){
     const row=canonical[i];let clash=false;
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
 return {full,depth,nodes,limited,ms:Date.now()-t0};
}

const specification={H:34,L:124,N:12,capSum:128,shapes:38};
const expected={
 "3+1":{d:[3,1],chains:99,prefixes:901274,atTen:4792},
 "2+2":{d:[2,2],chains:41,prefixes:569413,atTen:6288},
 "2+1+1":{d:[2,1,1],chains:56,prefixes:2388199,atTen:28028},
};
function checkQuotaWork(text,which,tool){
 const st=expected[which];if(!st)throw Error("expected 3+1, 2+2, or 2+1+1");
 const cap=text.trim().split(/\r?\n/).find(s=>s.startsWith("0:")).split(":")[1].trim().split(/\s+/).map(Number);
 if(cap.length<35||cap.some(x=>!Number.isSafeInteger(x)))throw Error("invalid cap table");
 const gap=(h,l)=>5+2*h-l;
 const options=tool.shapeOptions(cap,specification);
 if(options.some(([h,l])=>gap(h,l)<0||h%2&&gap(h,l)!==2))throw Error("invalid shortfall envelope");
 const subset=options.filter(([h,l])=>h%2===0&&[0,...st.d].includes(gap(h,l)));
 const a=tool.makeCatalogue(cap,subset,true),b=tool.makeCatalogue(cap,subset,false);
 if(a.db.length!==st.chains||JSON.stringify(a.db.map(x=>x.es))!==JSON.stringify(b.db.map(x=>x.es)))throw Error("local catalogue disagreement");
 for(const t of [a,b])t.groups=t.groups.map(g=>({...g,d:gap(g.h,g.l)}));
 const x=spliceQuota(a,true,specification,st.d),y=spliceQuota(b,false,specification,st.d);
 if(x.limited||y.limited||x.full||y.full||x.nodes!==st.prefixes||y.nodes!==st.prefixes||String(x.depth)!==String(y.depth)||x.depth[10]!==st.atTen||x.depth[11]||x.depth[12])throw Error("quota replay disagreement");
 return {part:which,chains:a.db.length,prefixes:x.nodes,depth:x.depth};
}
if(typeof require!=="undefined"&&require.main===module){
 const fs=require("node:fs"),crypto=require("node:crypto"),tool=require("./verify-residual17-near-max-kernel.js"),raw=fs.readFileSync(process.argv[2]);
 const id=crypto.createHash("sha1").update("blob "+raw.length+"\0").update(raw).digest("hex");
 if(id!=="7a586e78788179679737c6ffa961eb1e7fb00abb")throw Error("unexpected source table");
 for(const mode of process.argv[3]?[process.argv[3]]:Object.keys(expected))console.log(JSON.stringify(checkQuotaWork(raw.toString("utf8"),mode,tool)));
}
if(typeof module!=="undefined")module.exports={checkQuotaWork,spliceQuota};
