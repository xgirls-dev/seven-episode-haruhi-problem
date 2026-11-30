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
 const quotas=initial.reduce((a,d)=>a+(1<<shifts[d]),0),lead=opts.leadToken??0,leadCount=lead?initial.filter(d=>d===lead).length:0;
 if(lead&&!leadCount)throw Error('missing lead category');
 const hasSlot=(q,d)=>d===0||((q>>shifts[d])&7)>0;
 const pay=(q,d)=>d===0?q:q-(1<<shifts[d]);
 const gapOf=[0,null,null,null];
 for(const g of groups){const d=5+2*g.h-g.l;if(gapOf[g.d]!==null&&gapOf[g.d]!==d)throw Error("quota gap");gapOf[g.d]=d;}
 let suffixDPReject=0;
 function can(k,h,q){
  if(h<0)return false;
  if(lead&&N-k>=Math.ceil(N/2)&&((q>>shifts[lead])&7)===leadCount)return false;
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
  "h0": {
    "labels": [
      "e3",
      "e2",
      "e1"
    ],
    "fixedHole": 0,
    "mirror": true,
    "chains": 57,
    "depth": [
      1,
      42,
      1010,
      7626,
      25257,
      81461,
      134085,
      96821,
      3940,
      610,
      372,
      0,
      0
    ],
    "tails": {},
    "intervalCuts": [
      0,
      45,
      196,
      1578,
      5088,
      10473,
      20968,
      21077,
      2894,
      406,
      144,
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
    "suffixDPReject": 155
  },
  "h2": {
    "labels": [
      "e3",
      "e2",
      "e1"
    ],
    "fixedHole": 2,
    "mirror": true,
    "chains": 62,
    "depth": [
      1,
      41,
      1134,
      9653,
      32589,
      99302,
      145571,
      116844,
      5023,
      1750,
      228,
      0,
      0
    ],
    "tails": {},
    "intervalCuts": [
      0,
      45,
      152,
      1031,
      3685,
      6297,
      12267,
      13242,
      1980,
      210,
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
    "suffixDPReject": 138
  },
  "h4": {
    "labels": [
      "e3",
      "e2",
      "e1"
    ],
    "fixedHole": 4,
    "mirror": true,
    "chains": 67,
    "depth": [
      1,
      41,
      1315,
      12266,
      40010,
      103369,
      138487,
      111481,
      6955,
      1848,
      720,
      0,
      0
    ],
    "tails": {},
    "intervalCuts": [
      0,
      45,
      152,
      1188,
      3371,
      4936,
      10359,
      8139,
      2039,
      242,
      96,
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
    "suffixDPReject": 127
  },
  "h6": {
    "labels": [
      "e3",
      "e2",
      "e1"
    ],
    "fixedHole": 6,
    "mirror": false,
    "chains": 70,
    "depth": [
      1,
      41,
      1423,
      13875,
      61608,
      179301,
      275394,
      262040,
      66248,
      23736,
      3740,
      32,
      0
    ],
    "tails": {
      "14:31:8": 32
    },
    "intervalCuts": [
      0,
      45,
      152,
      1100,
      3602,
      9164,
      14706,
      13147,
      7684,
      2612,
      168,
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
    "suffixDPReject": 184
  },
  "h8": {
    "labels": [
      "e3",
      "e2",
      "e1"
    ],
    "fixedHole": 8,
    "mirror": false,
    "chains": 70,
    "depth": [
      1,
      41,
      1285,
      10508,
      44216,
      130727,
      239205,
      235464,
      93904,
      27944,
      2536,
      0,
      0
    ],
    "tails": {},
    "intervalCuts": [
      0,
      45,
      154,
      737,
      2256,
      5254,
      8057,
      8752,
      6660,
      3216,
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
    "suffixDPReject": 169
  },
  "h10": {
    "labels": [
      "e3",
      "e2",
      "e1"
    ],
    "fixedHole": 10,
    "mirror": false,
    "chains": 70,
    "depth": [
      1,
      41,
      1151,
      9477,
      39996,
      120764,
      255400,
      306229,
      140870,
      54372,
      12472,
      0,
      0
    ],
    "tails": {},
    "intervalCuts": [
      0,
      45,
      155,
      729,
      1964,
      4571,
      6359,
      7304,
      6658,
      4096,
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
    "suffixDPReject": 156
  },
  "h12": {
    "labels": [
      "e3",
      "e2",
      "e1"
    ],
    "fixedHole": 12,
    "mirror": false,
    "chains": 66,
    "depth": [
      1,
      41,
      1071,
      8206,
      34361,
      104152,
      222023,
      262861,
      129950,
      83650,
      11328,
      0,
      0
    ],
    "tails": {},
    "intervalCuts": [
      0,
      50,
      250,
      1083,
      2451,
      4941,
      5343,
      5911,
      5074,
      2692,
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
    "suffixDPReject": 137
  },
  "h14": {
    "labels": [
      "e3",
      "e2",
      "e1"
    ],
    "fixedHole": 14,
    "mirror": false,
    "chains": 64,
    "depth": [
      1,
      49,
      1161,
      8274,
      34597,
      103717,
      221507,
      262453,
      130168,
      123808,
      14160,
      0,
      0
    ],
    "tails": {},
    "intervalCuts": [
      0,
      85,
      371,
      1363,
      3113,
      5401,
      5861,
      6436,
      5060,
      2652,
      240,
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
    "suffixDPReject": 123
  },
  "h16": {
    "labels": [
      "e3",
      "e2",
      "e1"
    ],
    "fixedHole": 16,
    "mirror": false,
    "chains": 59,
    "depth": [
      1,
      44,
      1028,
      7619,
      31919,
      98996,
      229653,
      343338,
      128828,
      123036,
      14064,
      112,
      0
    ],
    "tails": {
      "16:34:1": 112
    },
    "intervalCuts": [
      0,
      73,
      360,
      1940,
      5671,
      13578,
      23053,
      30252,
      18554,
      5904,
      816,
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
    "suffixDPReject": 109
  },
  "ones/h0": {
    "labels": [
      "e3",
      "e1",
      "e1",
      "e1"
    ],
    "fixedHole": 0,
    "mirror": true,
    "chains": 19,
    "depth": [
      1,
      19,
      504,
      7119,
      30646,
      107811,
      169924,
      126345,
      4482,
      690,
      308,
      0,
      0
    ],
    "tails": {},
    "intervalCuts": [
      0,
      5,
      73,
      898,
      4030,
      9032,
      19027,
      20969,
      2754,
      248,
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
    "suffixDPReject": 116
  },
  "ones/h2": {
    "labels": [
      "e3",
      "e1",
      "e1",
      "e1"
    ],
    "fixedHole": 2,
    "mirror": true,
    "chains": 24,
    "depth": [
      1,
      18,
      507,
      7719,
      35785,
      122450,
      186199,
      153043,
      5553,
      1888,
      244,
      0,
      0
    ],
    "tails": {},
    "intervalCuts": [
      0,
      5,
      59,
      558,
      2802,
      5205,
      11911,
      14424,
      1704,
      184,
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
    "suffixDPReject": 105
  },
  "ones/h4": {
    "labels": [
      "e3",
      "e1",
      "e1",
      "e1"
    ],
    "fixedHole": 4,
    "mirror": true,
    "chains": 29,
    "depth": [
      1,
      18,
      608,
      8791,
      37530,
      117009,
      179897,
      162804,
      9239,
      2380,
      720,
      0,
      0
    ],
    "tails": {},
    "intervalCuts": [
      0,
      5,
      59,
      602,
      2341,
      3988,
      10457,
      10805,
      2103,
      244,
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
    "suffixDPReject": 94
  },
  "ones/h6": {
    "labels": [
      "e3",
      "e1",
      "e1",
      "e1"
    ],
    "fixedHole": 6,
    "mirror": true,
    "chains": 32,
    "depth": [
      1,
      18,
      603,
      8196,
      37677,
      110343,
      155302,
      170926,
      15546,
      5396,
      1484,
      0,
      0
    ],
    "tails": {},
    "intervalCuts": [
      0,
      5,
      59,
      608,
      2145,
      3065,
      6559,
      7256,
      2408,
      100,
      8,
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
    "suffixDPReject": 85
  },
  "ones/h8": {
    "labels": [
      "e3",
      "e1",
      "e1",
      "e1"
    ],
    "fixedHole": 8,
    "mirror": true,
    "chains": 32,
    "depth": [
      1,
      18,
      527,
      5040,
      21085,
      59356,
      55973,
      50892,
      8194,
      1560,
      144,
      0,
      0
    ],
    "tails": {},
    "intervalCuts": [
      0,
      5,
      59,
      456,
      1356,
      689,
      1724,
      1718,
      1352,
      88,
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
    "suffixDPReject": 76
  },
  "ones/h10": {
    "labels": [
      "e3",
      "e1",
      "e1",
      "e1"
    ],
    "fixedHole": 10,
    "mirror": true,
    "chains": 32,
    "depth": [
      1,
      18,
      436,
      4340,
      18418,
      53059,
      32960,
      37115,
      8564,
      4532,
      1040,
      0,
      0
    ],
    "tails": {},
    "intervalCuts": [
      0,
      5,
      56,
      442,
      1248,
      288,
      583,
      638,
      620,
      252,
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
    "suffixDPReject": 70
  },
  "ones/h12": {
    "labels": [
      "e3",
      "e1",
      "e1",
      "e1"
    ],
    "fixedHole": 12,
    "mirror": true,
    "chains": 28,
    "depth": [
      1,
      18,
      367,
      3257,
      14315,
      44280,
      5072,
      5604,
      792,
      0,
      0,
      0,
      0
    ],
    "tails": {},
    "intervalCuts": [
      0,
      7,
      108,
      568,
      1515,
      870,
      929,
      0,
      0,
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
    "suffixDPReject": 59
  },
  "ones/h14": {
    "labels": [
      "e3",
      "e1",
      "e1",
      "e1"
    ],
    "fixedHole": 14,
    "mirror": true,
    "chains": 26,
    "depth": [
      1,
      26,
      386,
      3179,
      13742,
      44902,
      2240,
      1372,
      248,
      0,
      0,
      0,
      0
    ],
    "tails": {},
    "intervalCuts": [
      0,
      26,
      163,
      755,
      1864,
      2075,
      704,
      96,
      16,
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
    "suffixDPReject": 47
  },
  "ones/h16": {
    "labels": [
      "e3",
      "e1",
      "e1",
      "e1"
    ],
    "fixedHole": 16,
    "mirror": true,
    "chains": 21,
    "depth": [
      1,
      21,
      318,
      2837,
      12530,
      44042,
      8,
      0,
      0,
      0,
      0,
      0,
      0
    ],
    "tails": {},
    "intervalCuts": [
      0,
      27,
      176,
      1002,
      2769,
      5869,
      16,
      0,
      0,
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
    "suffixDPReject": 33
  },
  "two-ones/h0": {
    "labels": [
      "e2",
      "e1",
      "e1",
      "e1",
      "e1"
    ],
    "fixedHole": 0,
    "mirror": true,
    "chains": 19,
    "depth": [
      1,
      19,
      486,
      7401,
      50246,
      194363,
      359609,
      381548,
      32258,
      9017,
      2362,
      0,
      0
    ],
    "tails": {},
    "intervalCuts": [
      0,
      5,
      71,
      935,
      4894,
      11273,
      24343,
      33328,
      7226,
      664,
      24,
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
    "suffixDPReject": 123
  },
  "two-ones/h2": {
    "labels": [
      "e2",
      "e1",
      "e1",
      "e1",
      "e1"
    ],
    "fixedHole": 2,
    "mirror": true,
    "chains": 21,
    "depth": [
      1,
      18,
      420,
      6504,
      46696,
      184667,
      345216,
      434207,
      48921,
      16767,
      2266,
      0,
      0
    ],
    "tails": {},
    "intervalCuts": [
      0,
      5,
      59,
      655,
      2871,
      6937,
      17410,
      25401,
      7116,
      772,
      80,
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
    "suffixDPReject": 111
  },
  "two-ones/h4": {
    "labels": [
      "e2",
      "e1",
      "e1",
      "e1",
      "e1"
    ],
    "fixedHole": 4,
    "mirror": true,
    "chains": 23,
    "depth": [
      1,
      18,
      415,
      5167,
      32789,
      126328,
      225535,
      317582,
      64448,
      21626,
      3868,
      0,
      0
    ],
    "tails": {},
    "intervalCuts": [
      0,
      5,
      59,
      526,
      2088,
      2867,
      6680,
      11033,
      7417,
      698,
      8,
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
    "suffixDPReject": 103
  },
  "two-ones/h6": {
    "labels": [
      "e2",
      "e1",
      "e1",
      "e1",
      "e1"
    ],
    "fixedHole": 6,
    "mirror": true,
    "chains": 25,
    "depth": [
      1,
      18,
      394,
      4001,
      21774,
      72798,
      64428,
      77297,
      13336,
      4481,
      1512,
      0,
      0
    ],
    "tails": {},
    "intervalCuts": [
      0,
      5,
      59,
      494,
      1574,
      638,
      1501,
      2222,
      847,
      36,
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
    "suffixDPReject": 95
  },
  "two-ones/h8": {
    "labels": [
      "e2",
      "e1",
      "e1",
      "e1",
      "e1"
    ],
    "fixedHole": 8,
    "mirror": true,
    "chains": 25,
    "depth": [
      1,
      25,
      498,
      4767,
      24109,
      80217,
      70780,
      95010,
      36102,
      13256,
      1920,
      0,
      0
    ],
    "tails": {},
    "intervalCuts": [
      0,
      5,
      63,
      594,
      1833,
      836,
      1248,
      2048,
      2122,
      352,
      32,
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
    "suffixDPReject": 84
  },
  "two-ones/h10": {
    "labels": [
      "e2",
      "e1",
      "e1",
      "e1",
      "e1"
    ],
    "fixedHole": 10,
    "mirror": true,
    "chains": 25,
    "depth": [
      1,
      25,
      410,
      3289,
      15939,
      54585,
      4716,
      1784,
      752,
      360,
      32,
      0,
      0
    ],
    "tails": {},
    "intervalCuts": [
      0,
      14,
      116,
      782,
      2037,
      1443,
      2361,
      6,
      16,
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
    "suffixDPReject": 70
  },
  "two-ones/h12": {
    "labels": [
      "e2",
      "e1",
      "e1",
      "e1",
      "e1"
    ],
    "fixedHole": 12,
    "mirror": true,
    "chains": 23,
    "depth": [
      1,
      23,
      352,
      2997,
      15107,
      54468,
      1040,
      200,
      16,
      32,
      0,
      0,
      0
    ],
    "tails": {},
    "intervalCuts": [
      0,
      20,
      149,
      959,
      2304,
      2547,
      1028,
      0,
      0,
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
    "suffixDPReject": 56
  },
  "two-ones/h14": {
    "labels": [
      "e2",
      "e1",
      "e1",
      "e1",
      "e1"
    ],
    "fixedHole": 14,
    "mirror": true,
    "chains": 21,
    "depth": [
      1,
      21,
      328,
      2845,
      14771,
      55097,
      200,
      14,
      0,
      0,
      0,
      0,
      0
    ],
    "tails": {},
    "intervalCuts": [
      0,
      23,
      201,
      1133,
      3412,
      6758,
      344,
      0,
      0,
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
    "suffixDPReject": 43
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
 const a=near.makeCatalogue(cap,all,true),b=near.makeCatalogue(cap,all,false);
 if(JSON.stringify(a.db.map(x=>x.es))!==JSON.stringify(b.db.map(x=>x.es))||JSON.stringify(a.groups)!==JSON.stringify(b.groups))throw Error("literal catalogue");
 const actual=[...new Set(a.groups.filter(g=>tags(g.h,g.l)===e.labels[0]).map(g=>g.h))].sort((x,y)=>x-y);
 const planned=Object.values(verifiedCaps).filter(v=>String(v.labels)===String(e.labels)).map(v=>v.fixedHole).sort((x,y)=>x-y);
 if(String(actual)!==String(planned))throw Error("incomplete hole partition");
 for(const c of [a,b])c.groups=c.groups.filter(g=>(tags(g.h,g.l)==="e0"||idx.has(tags(g.h,g.l)))&&(tags(g.h,g.l)!==e.labels[0]||g.h===e.fixedHole)).map(g=>({...g,d:idx.get(tags(g.h,g.l))??0}));
 if(a.groups.reduce((n,g)=>n+g.ids.length,0)!==e.chains)throw Error("shard size");
 if(e.mirror){
  const indices=new Map(),mirror=new Map();
  for(const g of a.groups)for(const i of g.ids){
   const key=a.db[i].es.join(",");
   if(indices.has(key))throw Error("duplicate normalized template");
   indices.set(key,{i,h:g.h,l:g.l});
  }
  for(const g of a.groups)for(const i of g.ids){
   const rev=a.db[i].es.slice().reverse().map(s=>[...s.slice(-1)+s.slice(0,-1)].reverse().join(""));
   const labels=new Map([...rev[0]].map((c,j)=>[c,ABC[j]]));
   const target=indices.get(rev.map(s=>[...s].map(c=>labels.get(c)).join("")).join(","));
   if(!target||target.h!==g.h||target.l!==g.l)throw Error("reversal does not preserve shard");
   mirror.set(i,target.i);
  }
  for(const [i,j] of mirror)if(mirror.get(j)!==i)throw Error("reversal is not involutive");
 }
 const flags={rows,ends:true,future:true,futureDP:true,leadToken:e.mirror?1:0},p=spliceQuota(a,true,t,init,flags),q=spliceQuota(b,false,t,init,flags);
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
if(typeof module!=="undefined")module.exports={checkW102Caps,spliceQuota};
