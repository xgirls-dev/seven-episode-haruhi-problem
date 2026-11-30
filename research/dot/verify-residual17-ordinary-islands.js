'use strict';

function ordinaryIslands(m,M,A,rootAllowed,entries,k,blocked=new Set()){
 if(!Number.isSafeInteger(k)||k<0||[...A,...rootAllowed].some(x=>!m.classes[x])||[...entries].some(([x,p])=>A.has(x)||!rootAllowed.has(x)||typeof p!=="string"||m.at0(p)!==m.classes[x]))throw Error("invalid partial complement");
 if(M.size>5*k||A.size<5*k||[...M].some(x=>!A.has(x)||rootAllowed.has(x)))return {status:"size"};
 const live=new Uint8Array(m.tiles.length),potential=new Set();
 for(const x of A)for(const i of m.inTile[x])if(!live[i]){
  const t=m.tiles[i];
  if(blocked.has(t.slot)||entries.get(t.host)===t.ei||!t.owned.every(y=>A.has(y)))continue;
  live[i]=1;for(const y of t.owned)potential.add(y);
 }
 if(potential.size<5*k||[...M].some(x=>!potential.has(x)))return {status:"geometry"};
 const seen=new Set(rootAllowed),Q=[...seen],owned=new Set(),best=[];
 const P=m.classes.map((_,i)=>i),ptr=x=>{while(P[x]!==x){P[x]=P[P[x]];x=P[x];}return x;};
 for(let q=0;q<Q.length;q++)for(const a of m.outTile[Q[q]])if(live[a]){
  const t=m.tiles[a];best.push(a);
  for(const x of t.owned){
   owned.add(x);P[ptr(x)]=ptr(t.host);
   if(!seen.has(x)){seen.add(x);Q.push(x);}
  }
 }
 if(owned.size<5*k||[...M].some(x=>!owned.has(x)))return {status:"root"};
 const groups=new Map();
 for(const x of owned){const v=ptr(x);if(!groups.has(v))groups.set(v,{required:0,available:0,classes:[],tiles:[]});const b=groups.get(v);b.required+=M.has(x);b.available++;b.classes.push(x);}
 for(const i of best)groups.get(ptr(m.tiles[i].host)).tiles.push(i);
 const islands=[...groups.values()],low=islands.map(b=>Math.ceil(b.required/5)),high=islands.map(b=>Math.floor(b.available/5));
 const sum=x=>x.reduce((a,b)=>a+b,0);
 if(low.some((a,j)=>a>high[j])||sum(low)>k||sum(high)<k)return {status:"island-budget",islands};
 return {status:"pass",islands,reachableTiles:best,forcedRetained:[...A].filter(x=>!owned.has(x))};
}

function exactOrdinaryByIsland(m,missing,entries,exactOrdinaryForest,limit=50000,blocked=new Set()){
 if(!Number.isSafeInteger(limit)||limit<1)throw Error("node limit");
 for(let i=0;i<m.classes.length;i++)if(!missing.has(i)){
  const e=entries.get(i);if(typeof e!=="string"||m.at0(e)!==m.classes[i])throw Error("missing or invalid retained entry");
 }
 if(missing.size%5)return {status:"unsat",nodes:0,reason:"size"};
 const base=new Map([...entries].filter(([x])=>!missing.has(x)));
 const probe=ordinaryIslands(m,missing,missing,new Set(base.keys()),base,missing.size/5,blocked);
 if(probe.status!=="pass")return {status:"unsat",nodes:0,reason:probe.status};
 const fiberIndex=new Map();
 m.F.forEach((f,i)=>{for(const x of f.X)fiberIndex.set(f.m+":"+x,i);});
 const results=[];let nodes=0;
 for(const a of probe.islands){
  const M=new Set(a.classes),R=new Map(base);
  for(const x of missing)if(!M.has(x))R.set(x,m.classes[x]); // never a host in the restricted fiber list
  const filters=new Set(a.tiles.map(t=>{const p=m.tiles[t];return fiberIndex.get(p.m+":"+p.host);}));
  if(filters.has(undefined))throw Error("bad fiber reference");
  for(const f of filters)for(const x of m.F[f].X)if(!M.has(x)&&missing.has(x))throw Error("crossing island");
  if(nodes>=limit)return {status:"limit",nodes};
  const q=exactOrdinaryForest(m,M,R,limit-nodes,blocked,filters);
  nodes+=q.nodes;if(q.status!=="sat")return {status:q.status,nodes,reason:"island-search"};
  results.push(q);
 }
 return {status:"sat",nodes,islands:probe.islands.length,moves:results.flatMap(q=>q.moves)};
}

function checkOrdinaryIslands(m,forest,witness){
 const w=witness.trim().replace(/[1-7]/g,c=>String(+c-1));
 if(w.length!==5905||/[^0-6]/.test(w))throw Error("unexpected witness");
 const roll=s=>s.slice(1)+s[0],inv=s=>s.at(-1)+s.slice(0,-1),tau=s=>s.slice(1,-1)+s[0]+s.at(-1);
 const slot="0123456";let e="2345610",t=slot+e.slice(-2);const normalized=[];
 for(let k=0;k<5;k++){
  if(t.slice(-7)!==e)throw Error("entry");
  normalized.push(e);let p=e;
  for(let j=0;j<6;j++){p=roll(p);t+=p.at(-1);}
  if(p!==inv(e))throw Error("exit");
  e=k===4?roll(slot):tau(e);
  if(p.slice(2)!==e.slice(0,5))throw Error("overlap");
  t+=e.slice(-2);
 }
 const by=Array.from({length:720},()=>[]),seen=new Set(),hits=[];
 for(let i=0;i+7<=w.length;i++){
  const s=w.slice(i,i+7);if(new Set(s).size!==7)continue;
  const c=m.classId.get(m.at0(s));by[c].push([i,s]);seen.add(s);
  const relabel=q=>[...q].map(x=>s[+x]).join("");
  if(w.slice(i,i+t.length)===relabel(t))hits.push({i,s,h:c,owned:normalized.map(p=>m.classId.get(m.at0(relabel(p))))});
 }
 if(seen.size!==5040||hits.length!==37)throw Error("witness regression");
 const occupied=new Set();
 for(const h of hits){
  const phases=by[h.h];
  if(phases.length!==7||phases.some((q,j)=>j>0&&roll(phases[j-1][1])!==q[1])||phases[0][1]===roll(h.s))throw Error("parent phase");
  if(!phases.some(q=>q[0]===h.i&&q[1]===h.s)||!phases.some(q=>q[0]===h.i+42&&q[1]===roll(h.s)))throw Error("slot endpoints");
  for(const [k,x] of h.owned.entries()){
   if(occupied.has(x)||by[x].length!==7||by[x].some(([j],p)=>j!==h.i+2+8*k+p))throw Error("owned phase");
   occupied.add(x);
  }
 }
 if(occupied.size!==185||new Set(hits.map(h=>h.h)).size!==37||hits.some(h=>occupied.has(h.h)))throw Error("overlapping actual masks");
 const retained=M=>new Map(by.flatMap((p,i)=>M.has(i)?[]:[[i,p[0][1]]]));
 let real=0,partial=0;
 for(let i=0;i<hits.length;i++)for(let k=1;k<=6;k++){
  const M=new Set(Array.from({length:k},(_,j)=>hits[(i+j)%hits.length].owned).flat()),R=retained(M);
  const q=exactOrdinaryByIsland(m,M,R,forest),v=forest(m,M,R);
  if(q.status!=="sat"||v.status!=="sat"||q.islands!==k||M.size!==5*k)throw Error("real complement regression");
  real++;
  const C=new Set([...M].filter(x=>x%2===0)),A=new Set([...M,...[...R.keys()].filter(x=>(x+i)%37===0)]);
  const P=retained(A),U=new Set(m.classes.flatMap((_,x)=>C.has(x)?[]:[x]));
  const a=ordinaryIslands(m,C,A,U,P,k);
  if(a.status!=="pass"||a.forcedRetained.some(x=>M.has(x)))throw Error("partial false cut");
  partial++;
 }
 // Three separated groups of 8, 8 and 9 missing classes, each fully
 // supported and reachable. Their total 25 alone would not reject.
 const F=m.F,B=m.classes.map(()=>[]),intersections=new Map();
 F.forEach((f,i)=>f.X.forEach(x=>B[x].push(i)));
 for(const a of B)for(let i=0;i<a.length;i++)for(let j=i+1;j<a.length;j++){
  const s=a[i]+","+a[j];intersections.set(s,(intersections.get(s)??0)+1);
 }
 const pool=[[],[],[]];for(const [s,c] of intersections){const [i,j]=s.split(",").map(Number);pool[c].push([F[i],F[j]]);}
 let seed=511801;const rand=n=>((seed=(Math.imul(seed,1664525)+1013904223)>>>0)>>>8)%n;
 let negatives=0;
 for(let z=0;z<800&&negatives<120;z++){
  const C=new Set(),H=new Map();let found=0;
  for(const n of [2,2,1]){
   const [a,b]=pool[n][rand(pool[n].length)];const x=a.X.find(x=>!b.X.includes(x)),y=b.X.find(y=>!a.X.includes(y));
   const here=[...new Set([...a.X.filter(c=>c!==x),...b.X.filter(c=>c!==y)])];
   if(here.some(c=>C.has(c)||H.has(c))||[x,y].some(c=>C.has(c)||H.has(c)))break;
   for(const c of here)C.add(c);
   H.set(x,a.m);H.set(y,b.m);found++;
  }
  if(found!==3||C.size!==25)continue;
  const E=new Map(m.classes.flatMap((e,i)=>C.has(i)?[]:[[i,e]]));
  for(const [i,mk] of H){const s=E.get(i);if(s.at(-1)===mk)E.set(i,roll(s));}
  const g=exactOrdinaryByIsland(m,C,E,forest);
  if(g.reason!=="island-budget"||forest(m,C,E).status!=="unsat")throw Error("modular control");
  negatives++;
 }
 if(real!==222||partial!==222||negatives!==120)throw Error("control census");
 return {witnessTrips:hits.length,ownedWitnessClasses:occupied.size,real,partial,negatives};
}
if(typeof require!=="undefined"&&require.main===module){
 const fs=require("node:fs"),path=require("node:path");
 const {ordinaryModel}=require("./verify-residual17-ordinary-fibers.js");
 const {exactOrdinaryForest}=require("./verify-residual17-ordinary-forest.js");
 const w=fs.readFileSync(path.join(__dirname,"../../witness/teodorescu-5905.txt"),"utf8");
 console.log(JSON.stringify(checkOrdinaryIslands(ordinaryModel(),exactOrdinaryForest,w)));
}
if(typeof module!=="undefined")module.exports={ordinaryIslands,exactOrdinaryByIsland,checkOrdinaryIslands};
