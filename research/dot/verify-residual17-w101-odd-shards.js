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
 let full=0,nodes=0,limited=false;const t0=Date.now();
 function walk(k,a,p,e,h,l,seen,quota){
  if(++nodes%4096===0&&(Date.now()-t0>(opts.ms??Infinity)||nodes>(opts.nodes??Infinity)))limited=true;
  if(limited)return;
  depth[k]++;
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
 return {full,depth,nodes,limited,ms:Date.now()-t0};
}

const shardManifest={
 "o2+e2+e1": {
  "labels": [
   "o2",
   "e2",
   "e1"
  ],
  "byHole": {
   "1": {
    "chains": 58,
    "depth": [
     1,
     58,
     1682,
     16809,
     79282,
     221110,
     325967,
     243495,
     119350,
     42696,
     7232,
     0,
     0
    ]
   },
   "3": {
    "chains": 59,
    "depth": [
     1,
     59,
     1714,
     19185,
     98322,
     303858,
     491831,
     360255,
     161836,
     36746,
     4936,
     0,
     0
    ]
   },
   "5": {
    "chains": 60,
    "depth": [
     1,
     60,
     1730,
     17035,
     85160,
     305414,
     616403,
     594319,
     313758,
     112760,
     17056,
     0,
     0
    ]
   }
  }
 },
 "o3+e1+e1": {
  "labels": [
   "o3",
   "e1",
   "e1"
  ],
  "byHole": {
   "1": {
    "chains": 20,
    "depth": [
     1,
     20,
     496,
     6585,
     39024,
     128046,
     222170,
     184820,
     79630,
     16676,
     592,
     0,
     0
    ]
   },
   "3": {
    "chains": 24,
    "depth": [
     1,
     24,
     630,
     7507,
     39496,
     128042,
     229073,
     203300,
     90192,
     15952,
     1768,
     0,
     0
    ]
   },
   "5": {
    "chains": 30,
    "depth": [
     1,
     30,
     784,
     8655,
     43816,
     157458,
     338539,
     359887,
     208040,
     59496,
     5376,
     0,
     0
    ]
   },
   "7": {
    "chains": 32,
    "depth": [
     1,
     32,
     690,
     5863,
     24264,
     72578,
     148291,
     149569,
     75654,
     14746,
     544,
     0,
     0
    ]
   },
   "9": {
    "chains": 30,
    "depth": [
     1,
     30,
     612,
     4813,
     19232,
     57538,
     121925,
     141226,
     90380,
     28552,
     3392,
     0,
     0
    ]
   },
   "11": {
    "chains": 24,
    "depth": [
     1,
     24,
     370,
     2179,
     8546,
     25708,
     55501,
     81170,
     68716,
     25016,
     1960,
     0,
     0
    ]
   }
  }
 }
};

function checkW101Shards(text,part,holes,tool){
 const target={H:35,L:125,N:12,capSum:128,shapes:53},gap=(h,l)=>5+2*h-l,key=(h,l)=>(h%2?"o":"e")+gap(h,l);
 const cap=text.trim().split(/\r?\n/).find(s=>s.startsWith("0:")).split(":")[1].trim().split(/\s+/).map(Number);
 if(cap.length<36||cap.some(x=>!Number.isSafeInteger(x)))throw Error("invalid cap table");
 const o=tool.shapeOptions(cap,target),A=tool.makeCatalogue(cap,o,true),B=tool.makeCatalogue(cap,o,false);
 if(JSON.stringify(A.db.map(q=>q.es))!==JSON.stringify(B.db.map(q=>q.es)))throw Error("literal catalogues disagree");
 const keys=part?[part]:Object.keys(shardManifest),out=[];
 const makeShared=()=>Object.fromEntries(["S","relative","directPairs","cache","maps"].map(k=>[k,new Map()]));
 const left=makeShared(),right=makeShared();
 for(const k of keys){
  const r=shardManifest[k];if(!r)throw Error("unknown quota");
  const odd=r.labels.find(x=>x.startsWith("o"));
  const all=[...new Set(o.filter(([h,l])=>key(h,l)===odd).map(([h])=>h))].sort((a,b)=>a-b);
  if(String(all)!==String(Object.keys(r.byHole).map(Number)))throw Error("odd-hole coverage");
  const idx=new Map([...new Set(r.labels)].map((x,i)=>[x,i+1])),quota=r.labels.map(x=>idx.get(x));
  const selection=holes===null?all:[holes];
  for(const h of selection){
   const e=r.byHole[h];if(!e)throw Error("unsupported odd-hole count");
   function select(t){
    const groups=t.groups.flatMap(g=>{const label=key(g.h,g.l);
     return label==="e0"||idx.has(label)&&(g.h%2===0||g.h===h)?[{...g,d:idx.get(label)??0}]:[];
    });
    if(groups.reduce((n,g)=>n+g.ids.length,0)!==e.chains)throw Error("catalogue count");
    return {db:t.db,groups};
   }
   const x=spliceQuota(select(A),true,target,quota,{shared:left}),y=spliceQuota(select(B),false,target,quota,{shared:right});
   if(x.limited||y.limited||x.full||y.full||String(x.depth)!==String(y.depth)||String(x.depth)!==String(e.depth)||x.depth[11]||x.depth[12])throw Error("splice replay");
   out.push({part:k,oddHoles:h,chains:e.chains,prefixes:x.nodes,depth:x.depth});
  }
 }
 return out;
}
if(typeof require!=="undefined"&&require.main===module){
 const fs=require("node:fs"),crypto=require("node:crypto"),tool=require("./verify-residual17-near-max-kernel.js"),raw=fs.readFileSync(process.argv[2]);
 const id=crypto.createHash("sha1").update("blob "+raw.length+"\0").update(raw).digest("hex");
 if(id!=="7a586e78788179679737c6ffa961eb1e7fb00abb")throw Error("unexpected source table");
 for(const r of checkW101Shards(raw.toString("utf8"),process.argv[3]??null,process.argv[4]===undefined?null:Number(process.argv[4]),tool))console.log(JSON.stringify(r));
}
if(typeof module!=="undefined")module.exports={checkW101Shards};
