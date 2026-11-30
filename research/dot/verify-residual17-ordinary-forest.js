'use strict';
/* Exact graph reduction for an ordinary-only residual attachment forest. */

function inspectOrdinaryForest(m,ids,missing,rootEntries,complete=true,blockedSlots=new Set()){
 if(new Set(ids).size!==ids.length||ids.some(i=>!m.F[i]))return {status:"selection"};
 const by=new Map();
 for(const i of ids)for(const x of m.F[i].X){if(!by.has(x))by.set(x,[]);by.get(x).push(i);}
 const seen=new Set(),out=[];
 for(const x of by.keys())if(!seen.has(x)){
  const cs=[x],fs=new Set(),root=[];seen.add(x);
  for(let j=0;j<cs.length;j++){
   const v=cs[j];if(!missing.has(v))root.push(v);
   for(const f of by.get(v))if(!fs.has(f)){
    fs.add(f);
    for(const u of m.F[f].X)if(!seen.has(u)){seen.add(u);cs.push(u);}
   }
  }
  if(cs.length!==5*fs.size+1)return {status:"cycle"}; // 6*|F| incidence edges in one connected component
  if(root.length>1||complete&&root.length!==1)return {status:"roots"};
  if(root.length){
   const h=root[0],entry=rootEntries.get(h);
   if(complete&&entry===undefined)return {status:"unknown-root-phase"};
   if(entry!==undefined&&by.get(h).some(f=>m.F[f].m===entry.at(-1)))return {status:"phase"};
   if(by.get(h).some(f=>blockedSlots.has(m.tiles[m.outTile[h].find(i=>m.tiles[i].m===m.F[f].m)].slot)))return {status:"blocked-slot"};
   if(complete){
    const reachedF=new Set(),front=[h];
    for(let k=0;k<front.length;k++)for(const f of by.get(front[k]))if(!reachedF.has(f)){
     reachedF.add(f);
     const p=front[k],t=m.tiles[m.outTile[p].find(i=>m.tiles[i].m===m.F[f].m)];
     if(blockedSlots.has(t.slot))return {status:"blocked-slot"};
     out.push([f,p,t.slot,t.owned]);
     front.push(...t.owned);
    }
    if(reachedF.size!==fs.size||front.length!==cs.length)throw Error("unrooted traversal");
   }
  }
 }
 if(complete&&[...missing].some(x=>!seen.has(x)))return {status:"missing"};
 return {status:"pass",ownedUnion:seen,moves:out};
}

function exactOrdinaryForest(m,missing,rootEntries,limit=50000,blockedSlots=new Set(),allowedFibers=null){
 if(!Number.isSafeInteger(limit)||limit<1)throw Error("node limit");
 for(const x of missing)if(!Number.isInteger(x)||!m.classes[x])throw Error("unknown class");
 for(let i=0;i<m.classes.length;i++)if(!missing.has(i)){
  const e=rootEntries.get(i);if(typeof e!=="string"||m.at0(e)!==m.classes[i])throw Error("missing or invalid retained entry");
 }
 if(missing.size%5)return {status:"unsat",nodes:0};
 const k=missing.size/5,bym=Array.from({length:m.classes.length},()=>[]);
 const active=m.F.flatMap((f,i)=>{
  if(allowedFibers!==null&&!allowedFibers.has(i))return [];
  const rest=f.X.filter(x=>!missing.has(x));if(rest.length>1)return [];
  if(rest.length===1&&rootEntries.get(rest[0])?.at(-1)===f.m)return [];
  for(const x of f.X)if(missing.has(x))bym[x].push(i);
  return [i];
 });
 let nodes=0;const memo=new Set();
 function walk(ids){
  if(++nodes>limit)return {status:"limit"};
  const key=ids.slice().sort((a,b)=>a-b).join();if(memo.has(key))return {status:"unsat"};memo.add(key);
  const finished=ids.length===k,s=inspectOrdinaryForest(m,ids,missing,rootEntries,finished,blockedSlots);
  if(s.status==="unknown-root-phase")return {status:"unmodeled"};
  if(s.status!=="pass")return {status:"unsat"};
  if(finished)return {status:"sat",ids,moves:s.moves};
  let best=null;
  for(const x of missing)if(!s.ownedUnion.has(x)&&(best===null||bym[x].length<best.length))best=bym[x];
  for(const i of best??active)if(!ids.includes(i)){
   const r=walk([...ids,i]);if(r.status!=="unsat")return r;
  }
  return {status:"unsat"};
 }
 return {...walk([]),nodes,active:active.length};
}

function checkOrdinaryForests(ordinaryModel){
 const m=ordinaryModel(),{classes,F,tiles,outTile,inTile}=m;
 const by=classes.map(()=>[]);F.forEach((f,i)=>f.X.forEach(x=>by[x].push(i)));
 const hits=F.map(()=>new Map());
 for(const [x,S] of by.entries())for(let i=0;i<S.length;i++)for(let j=i+1;j<S.length;j++){
  const a=S[i],b=S[j],t=hits[a].get(b)??[];t.push(x);hits[a].set(b,t);
 }
 const rootEntries=M=>new Map(classes.flatMap((s,i)=>M.has(i)?[]:[[i,s]]));
 const exact=(M,R)=>exactOrdinaryForest(m,M,R);
 const missingMasks=new Set();let triangles=0,cycles=0;
 for(const [a,adj] of hits.entries())for(const [b,x] of adj)if(x.length===1)for(const [c,y] of hits[b]){
  const z=adj.get(c);if(y.length!==1||z?.length!==1)continue;
  triangles++;
  if(new Set([x[0],y[0],z[0]]).size!==3)continue;
  cycles++;
  const M=new Set([...F[a].X,...F[b].X,...F[c].X]);
  if(M.size!==15||F.filter(f=>f.X.filter(i=>M.has(i)).length>=5).length!==3)throw Error("unexpected alternative");
  const key=[...M].sort((u,v)=>u-v).join();
  if(missingMasks.has(key))throw Error("duplicate mask");
  missingMasks.add(key);
  const R=rootEntries(M);
  if(inspectOrdinaryForest(m,[a,b,c],M,R).status!=="cycle"||exact(M,R).status!=="unsat")throw Error("cyclic complement survived");
 }
 const t0=tiles[0],M0=new Set(t0.owned),R0=rootEntries(M0);
 if(R0.get(t0.host)===t0.ei)R0.set(t0.host,t0.ei.slice(1)+t0.ei[0]);
 if(exact(M0,R0).status!=="sat"||exactOrdinaryForest(m,M0,R0,50000,new Set([t0.slot])).status!=="unsat")throw Error("reserved slot");
 function direct(M,roots,k){
  const opts=[];
  for(const x of M)for(const i of inTile[x])if(tiles[i].owned[0]===x&&tiles[i].owned.every(y=>M.has(y)))opts.push(tiles[i]);
  const entries=new Map(roots),left=new Set(M);
  let nodes=0;
  function f(d){
   nodes++;if(d===k)return !left.size;
   for(const t of opts)if(entries.has(t.host)&&entries.get(t.host)!==t.ei&&t.owned.every(x=>left.has(x))){
    for(const x of t.owned){left.delete(x);const p=classes[x],z=p.indexOf(t.m);entries.set(x,p.slice(z+1)+p.slice(0,z+1));}
    const yes=f(d+1);for(const x of t.owned){left.add(x);entries.delete(x);}
    if(yes)return true;
   }
   return false;
  }
  return [f(0),nodes];
 }
 let seed=8732165;const R=n=>((seed=(Math.imul(seed,1664525)+1013904223)>>>0)>>>8)%n;
 const controls={feasible:0,infeasible:0,forestNodes:0,directNodes:0};
 for(let j=0;j<260;j++){
  const k=1+R(6),M=new Set(),fixed=new Set(),chosen=[];
  while(chosen.length<k){
   let t=tiles[R(tiles.length)];
   if(chosen.length&&R(2))t=tiles[outTile[chosen.at(-1).owned[R(5)]][R(7)]];
   if(t.owned.some(x=>M.has(x)||fixed.has(x)))continue;
   if(!M.has(t.host))fixed.add(t.host);
   chosen.push(t);for(const x of t.owned)M.add(x);
  }
  const entries=rootEntries(M);
  for(const t of chosen)if(t.ei===entries.get(t.host))entries.set(t.host,t.ei.slice(1)+t.ei[0]);
  if(j%3===0){const u=chosen.find(t=>!M.has(t.host));entries.set(u.host,u.ei);}
  if(j%5===0){const x=[...M][R(M.size)];M.delete(x);entries.set(x,classes[x]);for(;;){const y=R(720);if(!M.has(y)){M.add(y);entries.delete(y);break;}}}
  const result=exact(M,entries),[yes,nodes]=direct(M,entries,k);
  if(result.status!==(yes?"sat":"unsat"))throw Error("direct comparison");
  controls[yes?"feasible":"infeasible"]++;controls.forestNodes+=result.nodes;controls.directNodes+=nodes;
 }
 if(triangles!==6720||cycles!==1680||missingMasks.size!==1680||controls.feasible!==139||controls.infeasible!==121)throw Error("census mismatch");
 return {triangles,cycles,forbiddenFifteenClassMasks:missingMasks.size,controls};
}

if(typeof require!=="undefined"&&require.main===module){
 const {ordinaryModel}=require("./verify-residual17-ordinary-fibers.js");
 console.log(JSON.stringify(checkOrdinaryForests(ordinaryModel)));
}
if(typeof module!=="undefined")module.exports={inspectOrdinaryForest,exactOrdinaryForest,checkOrdinaryForests};
