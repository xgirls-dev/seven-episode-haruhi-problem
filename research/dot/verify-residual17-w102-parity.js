"use strict";
const ABC="0123456";const cls=p=>{const x=p.indexOf("0");return p.slice(x)+p.slice(0,x);};const rename=(e,p)=>[...e].map(c=>p[+c]).join("");
function permutations(p,t,cb){if(!t){cb(p);return;}for(let j=0;j<t.length;j++)permutations(p+t[j],t.slice(0,j)+t.slice(j+1),cb);}
function weight(a,b){for(let j=1;j<=7;j++)if(a.slice(j)===b.slice(0,7-j))return j;}
function successors(a,w){const out=[];permutations(a.slice(w),a.slice(0,w),p=>{if(weight(a,p)!==w)throw Error("bad seam");out.push(p);});return out;}
function spliceQuota({db,groups},optimized,{H,L,N},initial,opts={}){
 const id=new Map();permutations("0","123456",p=>id.set(p,id.size));
 const reserve=new Map(),shifts=[0,0,3,6];
 const rows=opts.rows??null,ends=Boolean(opts.ends),ph=new Int16Array(N+1),pr=new Int16Array(N+1);
 const intervalCuts=Array(N+1).fill(0),endCuts=Array(N+1).fill(0),futureCuts=Array(N+1).fill(0);
 function endpoint(g){return !ends||L-g.l<=rows[N-2][H-g.h];}
 function admissible(g,k,h,l){
  if((k===0||k===N-1)&&!endpoint(g)){endCuts[k]++;return false;}
  if(opts.future&&k+1<N&&l-g.l>rows[N-k-2][h-g.h]){futureCuts[k]++;return false;}
  if(rows&&opts.interval!==false){
   const x=H-h+g.h,y=L-l+g.l;
   for(let j=0;j<=k;j++)if(y-pr[j]>rows[k-j][x-ph[j]]){intervalCuts[k]++;return false;}
  }
  return true;
 }
 const quotas=initial.reduce((a,d)=>a+(1<<shifts[d]),0),hasSlot=(q,d)=>d===0||((q>>shifts[d])&7)>0;
 const pay=(q,d)=>d===0?q:q-(1<<shifts[d]);
 const gapOf=[0,null,null,null];
 for(const g of groups){const d=5+2*g.h-g.l;if(gapOf[g.d]!==null&&gapOf[g.d]!==d)throw Error("quota gap");gapOf[g.d]=d;}
 let suffixDPReject=0;
 function can(k,h,q){
  if(h<0)return false;
  if(!k)return h===0&&q===0;
  const key=(k*(H+1)+h)*512+q;
  if(reserve.has(key))return reserve.get(key);
  if(opts.future&&opts.futureDP){
   let delta=0;for(let d=1;d<=3;d++)delta+=((q>>shifts[d])&7)*(gapOf[d]??0);
   if(5*k+2*h-delta>rows[k-1][h]){suffixDPReject++;reserve.set(key,false);return false;}
  }
  const possible=groups.some(g=>hasSlot(q,g.d)&&(k!==1||endpoint(g))&&can(k-1,h-g.h,pay(q,g.d)));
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
  depth[k]++;ph[k]=H-h;pr[k]=L-l;
  if(k===N-1){const key=h+":"+l+":"+quota;tails[key]=(tails[key]??0)+1;}
  if(k===N){if(h||l||quota)throw Error("wrong leaf");full++;return;}

  if(!optimized){
   const valid=groups.filter(g=>hasSlot(quota,g.d)&&can(N-k-1,h-g.h,pay(quota,g.d))&&admissible(g,k,h,l));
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
  for(const g of groups)if(hasSlot(quota,g.d)&&can(N-k-1,h-g.h,pay(quota,g.d))&&admissible(g,k,h,l))for(const i of g.ids){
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
 return {full,depth,nodes,limited,tails,intervalCuts,endCuts,futureCuts,suffixDPReject,ms:Date.now()-t0};
}

const verifiedCaps={
 "o2+o2+e1+e1": {
  "labels": [
   "o2",
   "o2",
   "e1",
   "e1"
  ],
  "chains": 27,
  "whole": true,
  "depth": [
   1,
   18,
   359,
   4491,
   26680,
   117796,
   231498,
   276410,
   40434,
   7802,
   1644,
   0,
   0
  ],
  "tails": {},
  "intervalCuts": [
   0,
   7,
   69,
   690,
   3394,
   12393,
   28883,
   38394,
   8943,
   3392,
   16,
   0,
   0
  ],
  "endCuts": [
   0,
   0,
   0,
   0,
   0,
   0,
   0,
   0,
   0,
   0,
   0,
   0,
   0
  ],
  "futureCuts": [
   0,
   0,
   0,
   0,
   0,
   0,
   0,
   0,
   0,
   0,
   0,
   0,
   0
  ],
  "suffixDPReject": 245
 },
 "e4+e1+e1/h0": {
  "labels": [
   "e4",
   "e1",
   "e1"
  ],
  "chains": 19,
  "whole": true,
  "depth": [
   1,
   19,
   370,
   3279,
   10669,
   27844,
   26106,
   16393,
   1174,
   24,
   0,
   0,
   0
  ],
  "tails": {},
  "intervalCuts": [
   0,
   5,
   51,
   400,
   1469,
   3626,
   4578,
   4231,
   1295,
   0,
   0,
   0,
   0
  ],
  "endCuts": [
   0,
   0,
   0,
   0,
   0,
   0,
   0,
   0,
   0,
   0,
   0,
   0,
   0
  ],
  "futureCuts": [
   0,
   0,
   0,
   0,
   0,
   0,
   0,
   0,
   0,
   0,
   0,
   0,
   0
  ],
  "suffixDPReject": 219,
  "fixedHole": 0
 },
 "e4+e1+e1/h2": {
  "labels": [
   "e4",
   "e1",
   "e1"
  ],
  "chains": 26,
  "whole": true,
  "depth": [
   1,
   18,
   398,
   5312,
   22254,
   70087,
   82783,
   74899,
   3643,
   792,
   32,
   0,
   0
  ],
  "tails": {},
  "intervalCuts": [
   0,
   5,
   45,
   335,
   2415,
   6967,
   11250,
   7985,
   1979,
   280,
   0,
   0,
   0
  ],
  "endCuts": [
   0,
   0,
   0,
   0,
   0,
   0,
   0,
   0,
   0,
   0,
   0,
   0,
   0
  ],
  "futureCuts": [
   0,
   0,
   0,
   0,
   0,
   0,
   0,
   0,
   0,
   0,
   0,
   0,
   0
  ],
  "suffixDPReject": 194,
  "fixedHole": 2
 },
 "e4+e1+e1/h4": {
  "labels": [
   "e4",
   "e1",
   "e1"
  ],
  "chains": 39,
  "whole": true,
  "depth": [
   1,
   18,
   429,
   6065,
   25910,
   79349,
   107160,
   88506,
   9010,
   1722,
   584,
   0,
   0
  ],
  "tails": {},
  "intervalCuts": [
   0,
   5,
   45,
   307,
   1898,
   4998,
   9585,
   8672,
   2974,
   444,
   72,
   0,
   0
  ],
  "endCuts": [
   0,
   0,
   0,
   0,
   0,
   0,
   0,
   0,
   0,
   0,
   0,
   0,
   0
  ],
  "futureCuts": [
   0,
   0,
   0,
   0,
   0,
   0,
   0,
   0,
   0,
   0,
   0,
   0,
   0
  ],
  "suffixDPReject": 169,
  "fixedHole": 4
 },
 "e4+e1+e1/h6": {
  "labels": [
   "e4",
   "e1",
   "e1"
  ],
  "chains": 59,
  "whole": true,
  "depth": [
   1,
   18,
   549,
   6986,
   32116,
   104201,
   162743,
   172292,
   20032,
   4648,
   1032,
   0,
   0
  ],
  "tails": {},
  "intervalCuts": [
   0,
   5,
   45,
   288,
   1608,
   5563,
   11671,
   10687,
   4314,
   616,
   0,
   0,
   0
  ],
  "endCuts": [
   0,
   0,
   0,
   0,
   0,
   0,
   0,
   0,
   0,
   0,
   0,
   0,
   0
  ],
  "futureCuts": [
   0,
   0,
   0,
   0,
   0,
   0,
   0,
   0,
   0,
   0,
   0,
   0,
   0
  ],
  "suffixDPReject": 146,
  "fixedHole": 6
 },
 "e4+e1+e1/h8": {
  "labels": [
   "e4",
   "e1",
   "e1"
  ],
  "chains": 64,
  "whole": true,
  "depth": [
   1,
   18,
   601,
   5582,
   22013,
   63649,
   111853,
   116749,
   32372,
   6692,
   128,
   0,
   0
  ],
  "tails": {},
  "intervalCuts": [
   0,
   5,
   45,
   331,
   1356,
   3500,
   5558,
   5607,
   3564,
   1016,
   0,
   0,
   0
  ],
  "endCuts": [
   0,
   0,
   0,
   0,
   0,
   0,
   0,
   0,
   0,
   0,
   0,
   0,
   0
  ],
  "futureCuts": [
   0,
   0,
   0,
   0,
   0,
   0,
   0,
   0,
   0,
   0,
   0,
   0,
   0
  ],
  "suffixDPReject": 125,
  "fixedHole": 8
 },
 "e4+e1+e1/h10": {
  "labels": [
   "e4",
   "e1",
   "e1"
  ],
  "chains": 62,
  "whole": true,
  "depth": [
   1,
   18,
   622,
   4818,
   17916,
   48030,
   96108,
   116221,
   45522,
   15452,
   1088,
   0,
   0
  ],
  "tails": {},
  "intervalCuts": [
   0,
   5,
   45,
   282,
   875,
   2024,
   3599,
   4102,
   3380,
   2028,
   0,
   0,
   0
  ],
  "endCuts": [
   0,
   0,
   0,
   0,
   0,
   0,
   0,
   0,
   0,
   0,
   0,
   0,
   0
  ],
  "futureCuts": [
   0,
   0,
   0,
   0,
   0,
   0,
   0,
   0,
   0,
   0,
   0,
   0,
   0
  ],
  "suffixDPReject": 106,
  "fixedHole": 10
 },
 "e4+e1+e1/h12": {
  "labels": [
   "e4",
   "e1",
   "e1"
  ],
  "chains": 46,
  "whole": true,
  "depth": [
   1,
   18,
   514,
   2890,
   10807,
   31169,
   66853,
   95856,
   65824,
   24568,
   2008,
   0,
   0
  ],
  "tails": {},
  "intervalCuts": [
   0,
   5,
   45,
   259,
   704,
   1430,
   2018,
   2282,
   2960,
   1932,
   0,
   0,
   0
  ],
  "endCuts": [
   0,
   0,
   0,
   0,
   0,
   0,
   0,
   0,
   0,
   0,
   0,
   0,
   0
  ],
  "futureCuts": [
   0,
   0,
   0,
   0,
   0,
   0,
   0,
   0,
   0,
   0,
   0,
   0,
   0
  ],
  "suffixDPReject": 91,
  "fixedHole": 12
 },
 "e4+e1+e1/h14": {
  "labels": [
   "e4",
   "e1",
   "e1"
  ],
  "chains": 39,
  "whole": true,
  "depth": [
   1,
   18,
   422,
   2178,
   8198,
   24764,
   54325,
   90896,
   85092,
   40280,
   8408,
   0,
   0
  ],
  "tails": {},
  "intervalCuts": [
   0,
   5,
   46,
   232,
   582,
   1169,
   1572,
   1684,
   2454,
   1596,
   0,
   0,
   0
  ],
  "endCuts": [
   0,
   0,
   0,
   0,
   0,
   0,
   0,
   0,
   0,
   0,
   0,
   0,
   0
  ],
  "futureCuts": [
   0,
   0,
   0,
   0,
   0,
   0,
   0,
   0,
   0,
   0,
   0,
   0,
   0
  ],
  "suffixDPReject": 81,
  "fixedHole": 14
 },
 "e4+e1+e1/h16": {
  "labels": [
   "e4",
   "e1",
   "e1"
  ],
  "chains": 31,
  "whole": true,
  "depth": [
   1,
   18,
   356,
   2029,
   8067,
   24504,
   54197,
   90794,
   85492,
   66184,
   13356,
   0,
   0
  ],
  "tails": {},
  "intervalCuts": [
   0,
   7,
   96,
   302,
   627,
   1068,
   1142,
   1048,
   1838,
   1420,
   0,
   0,
   0
  ],
  "endCuts": [
   0,
   0,
   0,
   0,
   0,
   0,
   0,
   0,
   0,
   0,
   0,
   0,
   0
  ],
  "futureCuts": [
   0,
   0,
   0,
   0,
   0,
   0,
   0,
   0,
   0,
   0,
   0,
   0,
   0
  ],
  "suffixDPReject": 74,
  "fixedHole": 16
 }
};

function checkW102Caps(text,rows,label,near){
 const e=verifiedCaps[label];if(!e)throw Error("unknown verified quota");
 const t={H:36,L:126,N:12,capSum:132,shapes:73};
 const cap=text.trim().split(/\r?\n/).find(s=>s.startsWith("0:")).split(":")[1].trim().split(/\s+/).map(Number);
 if(cap.length<37||cap.some(x=>!Number.isSafeInteger(x)))throw Error("invalid cap");
 const tags=(h,l)=>(h%2?"o":"e")+(5+2*h-l),all=near.shapeOptions(cap,t);
 if(all.some(([h,l])=>5+2*h-l<0||h%2&&5+2*h-l<2))throw Error("shortfall envelope");
 const idx=new Map([...new Set(e.labels)].map((x,i)=>[x,i+1])),init=e.labels.map(x=>idx.get(x));
 const shapes=all.filter(([h,l])=>(tags(h,l)==="e0"||idx.has(tags(h,l)))&&(e.fixedHole===undefined||5+2*h-l!==4||h===e.fixedHole));
 if(e.fixedHole!==undefined){const allowed=all.filter(([h,l])=>h%2===0&&5+2*h-l===4).map(([h])=>h).sort((a,b)=>a-b);const covered=Object.values(verifiedCaps).flatMap(r=>r.fixedHole===undefined?[]:[r.fixedHole]).sort((a,b)=>a-b);if(String(allowed)!==String(covered))throw Error("incomplete e4 holes");}
 const a=near.makeCatalogue(cap,shapes,true),b=near.makeCatalogue(cap,shapes,false);
 if(a.db.length!==e.chains||JSON.stringify(a.db.map(x=>x.es))!==JSON.stringify(b.db.map(x=>x.es)))throw Error("literal catalogue");
 for(const c of [a,b])c.groups=c.groups.map(g=>({...g,d:idx.get(tags(g.h,g.l))??0}));
 const flags={rows,ends:e.whole,future:e.whole,futureDP:true},p=spliceQuota(a,true,t,init,flags),q=spliceQuota(b,false,t,init,flags);
 const h=x=>JSON.stringify(Object.entries(x).sort());
 for(const x of [p,q]){
  if(x.limited||x.full||String(x.depth)!==String(e.depth)||h(x.tails)!==h(e.tails)||String(x.intervalCuts)!==String(e.intervalCuts)||String(x.endCuts)!==String(e.endCuts)||String(x.futureCuts)!==String(e.futureCuts)||x.suffixDPReject!==e.suffixDPReject)throw Error("splice regression");
 }
 return {label,depth:p.depth,tails:p.tails,intervalCuts:p.intervalCuts,endpointCuts:p.endCuts,futureCuts:p.futureCuts,suffixDPReject:p.suffixDPReject};
}
if(typeof require!=="undefined"&&require.main===module){
 const screen=require("./screen-defect17-complements.js"),sat=require("./verify-residual17-max-link-kernels.js"),near=require("./verify-residual17-near-max-kernel.js"),overlay=require("./verify-defect17-sequence-cap-overlay.js");
 const D=screen.read(process.argv[2],"7a586e78788179679737c6ffa961eb1e7fb00abb"),RX=screen.read(process.argv[3],"11a13730ed6624e7c5708348976bcbb304bada02");
 const table=D.replace(/^R:.*$/m,RX.match(/^R:.*$/m)[0]),{combined}=overlay.deriveAll(table,D,screen,near,sat),{P}=screen.capRows(table);
 for(const [s,p]of Object.entries(combined))for(const [h,v]of Object.entries(p))P[s][h]=Math.min(P[s][h],+h+5*s+v);
 for(const k of process.argv[4]?[process.argv[4]]:Object.keys(verifiedCaps))console.log(JSON.stringify(checkW102Caps(D,P,k,near)));
}
if(typeof module!=="undefined")module.exports={checkW102Caps};
