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
 "e6": {
  "labels": [
   "e6"
  ],
  "chains": 2651,
  "whole": false,
  "depth": [
   1,
   2651,
   17600,
   65695,
   190660,
   406950,
   482479,
   220793,
   28408,
   4664,
   1728,
   32,
   0
  ],
  "tails": {
   "22:43:1": 32
  },
  "intervalCuts": [
   0,
   0,
   0,
   10,
   342,
   562,
   789,
   871,
   1076,
   912,
   976,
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
  ]
 },
 "e4+e2": {
  "labels": [
   "e4",
   "e2"
  ],
  "chains": 264,
  "whole": true,
  "depth": [
   1,
   27,
   1228,
   6473,
   23915,
   67937,
   138381,
   179086,
   51944,
   25980,
   7456,
   64,
   0
  ],
  "tails": {
   "14:31:8": 64
  },
  "intervalCuts": [
   0,
   3,
   58,
   160,
   1233,
   4037,
   6171,
   7819,
   3348,
   2468,
   352,
   0,
   0
  ],
  "endCuts": [
   11,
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
   123,
   7160,
   35386,
   108899,
   232867,
   299528,
   605722,
   19118,
   1472,
   0,
   0,
   0
  ]
 },
 "e5+e1": {
  "labels": [
   "e5",
   "e1"
  ],
  "chains": 727,
  "whole": true,
  "depth": [
   1,
   24,
   785,
   8301,
   33091,
   89316,
   123149,
   132166,
   30124,
   26908,
   10760,
   0,
   0
  ],
  "tails": {},
  "intervalCuts": [
   0,
   11,
   23,
   148,
   1743,
   4739,
   10289,
   5416,
   1838,
   2436,
   800,
   0,
   0
  ],
  "endCuts": [
   9,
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
   107,
   2753,
   36487,
   125740,
   319071,
   235758,
   447768,
   10250,
   5832,
   0,
   0,
   0
  ]
 },
 "o2+o2+e2": {
  "labels": [
   "o2",
   "o2",
   "e2"
  ],
  "chains": 50,
  "whole": true,
  "depth": [
   1,
   26,
   295,
   4273,
   16837,
   61337,
   88466,
   78819,
   18126,
   5716,
   1580,
   0,
   0
  ],
  "tails": {},
  "intervalCuts": [
   0,
   0,
   27,
   101,
   285,
   742,
   1739,
   2141,
   2218,
   2244,
   0,
   0,
   0
  ],
  "endCuts": [
   6,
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
   65,
   127,
   12097,
   38985,
   163100,
   201104,
   292070,
   25020,
   0,
   0,
   0,
   0
  ]
 },
 "e2+e2+e2": {
  "labels": [
   "e2",
   "e2",
   "e2"
  ],
  "chains": 41,
  "whole": true,
  "depth": [
   1,
   26,
   688,
   6731,
   31728,
   103378,
   239329,
   268603,
   64074,
   41238,
   6944,
   16,
   0
  ],
  "tails": {
   "14:31:1": 16
  },
  "intervalCuts": [
   0,
   48,
   333,
   1912,
   4523,
   10574,
   14994,
   18557,
   8692,
   2760,
   396,
   0,
   0
  ],
  "endCuts": [
   3,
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
   2545,
   28991,
   132641,
   342775,
   560675,
   1049285,
   87864,
   79160,
   0,
   0,
   0
  ]
 },
 "o2+o3+e1": {
  "labels": [
   "o2",
   "o3",
   "e1"
  ],
  "chains": 79,
  "whole": true,
  "dp": true,
  "depth": [
   1,
   18,
   206,
   7126,
   41807,
   162327,
   249635,
   230732,
   31910,
   6590,
   256,
   0,
   0
  ],
  "tails": {},
  "intervalCuts": [
   0,
   8,
   69,
   507,
   3409,
   12406,
   23162,
   25312,
   7080,
   4576,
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
  "suffixDPReject": 304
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
 const shapes=all.filter(([h,l])=>tags(h,l)==="e0"||idx.has(tags(h,l)));
 const a=near.makeCatalogue(cap,shapes,true),b=near.makeCatalogue(cap,shapes,false);
 if(a.db.length!==e.chains||JSON.stringify(a.db.map(x=>x.es))!==JSON.stringify(b.db.map(x=>x.es)))throw Error("literal catalogue");
 for(const c of [a,b])c.groups=c.groups.map(g=>({...g,d:idx.get(tags(g.h,g.l))??0}));
 const flags={rows,ends:e.whole,future:e.whole,futureDP:Boolean(e.dp)},p=spliceQuota(a,true,t,init,flags),q=spliceQuota(b,false,t,init,flags);
 const h=x=>JSON.stringify(Object.entries(x).sort());
 for(const x of [p,q]){
  if(x.limited||x.full||String(x.depth)!==String(e.depth)||h(x.tails)!==h(e.tails)||String(x.intervalCuts)!==String(e.intervalCuts)||String(x.endCuts)!==String(e.endCuts)||String(x.futureCuts)!==String(e.futureCuts)||x.suffixDPReject!==(e.suffixDPReject??0))throw Error("splice regression");
 }
 return {label,depth:p.depth,tails:p.tails,intervalCuts:p.intervalCuts,endpointCuts:p.endCuts,futureCuts:p.futureCuts};
}
if(typeof require!=="undefined"&&require.main===module){
 const screen=require("./screen-defect17-complements.js"),sat=require("./verify-residual17-max-link-kernels.js"),near=require("./verify-residual17-near-max-kernel.js"),overlay=require("./verify-defect17-sequence-cap-overlay.js");
 const D=screen.read(process.argv[2],"7a586e78788179679737c6ffa961eb1e7fb00abb"),RX=screen.read(process.argv[3],"11a13730ed6624e7c5708348976bcbb304bada02");
 const table=D.replace(/^R:.*$/m,RX.match(/^R:.*$/m)[0]),{combined}=overlay.deriveAll(table,D,screen,near,sat),{P}=screen.capRows(table);
 for(const [s,p]of Object.entries(combined))for(const [h,v]of Object.entries(p))P[s][h]=Math.min(P[s][h],+h+5*s+v);
 for(const k of process.argv[4]?[process.argv[4]]:Object.keys(verifiedCaps))console.log(JSON.stringify(checkW102Caps(D,P,k,near)));
}
if(typeof module!=="undefined")module.exports={checkW102Caps};
