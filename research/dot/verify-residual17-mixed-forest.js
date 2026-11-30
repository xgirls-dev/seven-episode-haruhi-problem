'use strict';

function exception29Catalogue(){
 const P="0123456",cls=p=>{const j=p.indexOf("0");return p.slice(j)+p.slice(0,j);};
 const rot=p=>p.slice(1)+p[0],inv=p=>p.at(-1)+p.slice(0,-1),tau=p=>p.slice(1,-1)+p[0]+p.at(-1);
 const ew=(p,q)=>{for(let w=1;w<=7;w++)if(p.slice(w)===q.slice(0,7-w))return w;};
 const perm=(s,t,a)=>{if(!t.length){a.push(s);return;}for(let i=0;i<t.length;i++)perm(s+t[i],t.slice(0,i)+t.slice(i+1),a);};
 const cache=new Map(),out=[];
 function succ(p,w){
  const key=p+":"+w;if(cache.has(key))return cache.get(key);
  const a=[];perm(p.slice(w),p.slice(0,w),a);
  const y=a.filter(q=>ew(p,q)===w);cache.set(key,y);return y;
 }
 for(const a of [0,1])for(let w1=2;w1<=2+a;w1++){
  const n=6-a,w0=4+a-w1,U=new Set([P]),seq=[];
  function walk(e,r){
   const b=seq.length;
   for(let k=1;k<=6;k++,e=tau(e)){
    const c=cls(e);if(U.has(c))break;U.add(c);seq.push(e);
    const left=n-r,total=b+k;
    if(total>29||total+left>29)break;
    if(total+6*left<29)continue;
    if(!left){if(total===29&&ew(inv(e),rot(P))===w0)out.push({slot:P,entries:seq.slice(),first:w1,last:w0,rows:n});}
    else for(const q of succ(inv(e),3))walk(q,r+1);
   }
   while(seq.length>b)U.delete(cls(seq.pop()));
  }
  for(const e of succ(P,w1))walk(e,1);
 }
 const key=o=>o.entries.join("|"),s=new Set(out.map(key));
 if(out.length!==6||s.size!==6)throw Error("29-class catalogue regression "+out.length);
 return out;
}

function completeMixed29(m,missing,retained,special,limit=50000,blocked=new Set()){
 if(!Number.isSafeInteger(limit)||limit<1)throw Error("node limit");
 if(missing.size<29||missing.size>49||[...missing].some(i=>!m.classes[i]))throw Error("outside one-exception scope");
 const id=p=>m.classId.get(m.at0(p)),rootPhase=new Map(retained);
 for(const [i,p] of rootPhase)if(missing.has(i)||id(p)!==i)throw Error("bad retained phase");
 const e=new Map(special.entries.map(p=>[id(p),p])),h=id(special.slot);
 if(e.size!==29||e.has(undefined)||h===undefined||e.has(h)||[...e.keys()].some(i=>!missing.has(i)))return {status:"unsat",nodes:0};
 const O=new Set([...missing].filter(i=>!e.has(i)));
 if(O.size%5)return {status:"unsat",nodes:0};
 const k=O.size/5;
 const exception=[h,...e.keys()],I=m.classes.map(()=>[]);
 const active=m.F.flatMap((f,i)=>{
  if(f.X.filter(x=>!O.has(x)).length>1)return [];
  for(const x of f.X)if(O.has(x))I[x].push(i);
  return [i];
 });
 let nodes=0;const memo=new Set();
 function inspect(ids,done){
  const F=new Map([[-1,exception],...ids.map(i=>[i,m.F[i].X])]),by=new Map(),seen=new Set(),moves=[];
  for(const [i,a] of F)for(const x of a){if(!by.has(x))by.set(x,[]);by.get(x).push(i);}
  for(const x of by.keys())if(!seen.has(x)){
   const list=[x],traversed=new Set(),roots=[];seen.add(x);let sum=0;
   for(let j=0;j<list.length;j++){
    const p=list[j];if(!missing.has(p))roots.push(p);
    for(const q of by.get(p))if(!traversed.has(q)){
     traversed.add(q);sum+=F.get(q).length;
     for(const v of F.get(q))if(!seen.has(v)){seen.add(v);list.push(v);}
    }
   }
   if(sum!==list.length+traversed.size-1||roots.length>1||done&&roots.length!==1)return null;
   if(!done)continue;
   const order=[roots[0]],phases=new Map([[roots[0],rootPhase.get(roots[0])]]),chosen=new Set();
   for(let j=0;j<order.length;j++){
    const host=order[j];
    const phase=phases.get(host);
    for(const f of by.get(host))if(!chosen.has(f)){
     chosen.add(f);let slot,owned,entryMap;
     if(f===-1){
      if(host!==h)return null;
      slot=special.slot;owned=[...e.keys()];entryMap=e;
     }else{
      const marker=m.F[f].m,t=m.tiles[m.outTile[host].find(i=>m.tiles[i].m===marker)];
      slot=t.slot;owned=t.owned;if(owned.some(x=>!O.has(x)))return null;
      entryMap=new Map(owned.map(x=>{const p=m.classes[x],j=p.indexOf(marker);return [x,p.slice(j+1)+p.slice(0,j+1)];}));
     }
     if(blocked.has(slot)||slot.slice(1)+slot[0]===phase)return null;
     moves.push({kind:f===-1?"exception":"ordinary",slot,entries:owned.map(x=>entryMap.get(x))});
     for(const x of owned){if(phases.has(x))throw Error("bad tree orientation");phases.set(x,entryMap.get(x));order.push(x);}
    }
   }
   if(chosen.size!==traversed.size||order.length!==list.length)throw Error("tree coverage");
  }
  if(done&&[...missing].some(x=>!seen.has(x)))return null;
  return {seen,moves};
 }
 function walk(ids){
  if(++nodes>limit)return {status:"limit"};
  const key=ids.slice().sort((a,b)=>a-b).join();if(memo.has(key))return {status:"unsat"};memo.add(key);
  const done=ids.length===k,res=inspect(ids,done);if(!res)return {status:"unsat"};
  if(done)return {status:"sat",moves:res.moves};
  // The exception may contain the ordinary host, but it owns only E:
  // the known exceptional host still needs an ordinary owner if omitted.
  const covered=new Set(ids.flatMap(i=>m.F[i].X));
  let p=null;for(const x of O)if(!covered.has(x)&&(p===null||I[x].length<p.length))p=I[x];
  for(const i of p??active)if(!ids.includes(i)){
   const r=walk([...ids,i]);if(r.status!=="unsat")return r;
  }
  return {status:"unsat"};
 }
 return {...walk([]),nodes};
}

function mixed29Placements(m,missing,catalogue){
 const out=[];
 for(const z of catalogue){
  const inv=Array.from("0123456",c=>z.entries[0].indexOf(c));
  for(const i of missing){
   let p=m.classes[i];
   for(let j=0;j<7;j++,p=p.slice(1)+p[0]){
    const slot=inv.map(x=>p[x]).join(""),rename=w=>[...w].map(c=>slot[+c]).join(""),entries=[];
    for(const w of z.entries){const f=rename(w);if(!missing.has(m.classId.get(m.at0(f))))break;entries.push(f);}
    if(entries.length===29)out.push({slot,entries});
   }
  }
 }
 return out;
}

function directlyMixed29(m,missing,retained,special,blocked=new Set()){
 const id=p=>m.classId.get(m.at0(p)),exceptionOwned=special.entries.map(id),exceptionMask=new Set(exceptionOwned);
 const O=new Set([...missing].filter(x=>!exceptionMask.has(x))),tiles=[];
 for(const x of O)for(const i of m.inTile[x])if(m.tiles[i].owned[0]===x&&m.tiles[i].owned.every(v=>O.has(v)))tiles.push(m.tiles[i]);
 const known=new Map(m.classes.flatMap((_,i)=>missing.has(i)?[]:[[i,retained.get(i)]]));
 const left=new Set(missing),roll=s=>s.slice(1)+s[0];
 function add(slot,classes,entries,used){
  const h=id(slot);if(blocked.has(slot)||!known.has(h)||known.get(h)===roll(slot)||classes.some(x=>!left.has(x)))return false;
  for(const [j,x] of classes.entries()){known.set(x,entries[j]);left.delete(x);}
  const ans=walk(used);for(const x of classes){known.delete(x);left.add(x);}return ans;
 }
 function walk(used){
  if(!left.size)return used;
  if(!used&&add(special.slot,exceptionOwned,special.entries,true))return true;
  for(const t of tiles){
   if(t.owned.some(x=>!left.has(x)))continue;
   const phases=t.owned.map(x=>{const w=m.classes[x],j=w.indexOf(t.m);return w.slice(j+1)+w.slice(0,j+1);});
   if(add(t.slot,t.owned,phases,used))return true;
  }
  return false;
 }
 return walk(false);
}

function checkMixed29(ordinaryModel){
 const m=ordinaryModel(),cat=exception29Catalogue(),id=p=>m.classId.get(m.at0(p)),roll=s=>s.slice(1)+s[0];
 const normalized=new Map();
 for(const z of cat){
  const h=id(z.slot),E=new Map(z.entries.map(p=>[id(p),p]));
  for(const j of m.inTile[h]){
   const t=m.tiles[j];
   if(!E.has(t.host)||t.owned.some(x=>E.has(x))||E.get(t.host)===t.ei||t.m===z.slot[0])continue;
   const M=new Set([...E.keys(),...t.owned]),key=[...M].sort((a,b)=>a-b).join();
   normalized.set(key,M);
  }
 }
 if(normalized.size!==12)throw Error("cyclic seed regression");
 let alternatives=0;
 for(const M of normalized.values()){
  const placements=mixed29Placements(m,M,cat);
  if(placements.length!==60)throw Error("placement coverage");
  for(const q of placements){
   if(completeMixed29(m,M,new Map(),q).status!=="unsat"||directlyMixed29(m,M,new Map(),q))throw Error("alternate completion");
   alternatives++;
  }
 }
 const relabelings=[];
 function permutations(p,t){if(!t){relabelings.push(p);return;}for(let i=0;i<t.length;i++)permutations(p+t[i],t.slice(0,i)+t.slice(i+1));}
 permutations("","0123456");
 const masks=new Set();let orbits=0;
 for(const [seed,M] of normalized)if(!masks.has(seed)){
  const words=[...M].map(i=>m.classes[i]),base=masks.size;orbits++;
  for(const p of relabelings)masks.add(words.map(w=>id([...w].map(c=>p[+c]).join(""))).sort((a,b)=>a-b).join());
  if(masks.size-base!==5040)throw Error("size of orbit");
 }
 if(orbits!==3||masks.size!==15120)throw Error("mask union");
 let seed=11297;const R=n=>((seed=(Math.imul(seed,1664525)+1013904223)>>>0)>>>8)%n;
 const controls={sat:0,unsat:0};
 for(let n=0;n<360;n++){
  const z=cat[n%6],h=id(z.slot),E=new Map(z.entries.map(p=>[id(p),p])),scope=n%3;
  const opts=m.tiles.filter(t=>t.owned.every(x=>!E.has(x))&&(scope===0?!t.owned.includes(h)&&!E.has(t.host):scope===1?t.owned.includes(h)&&!E.has(t.host)&&t.m!==z.slot[0]:!t.owned.includes(h)&&E.has(t.host)&&E.get(t.host)!==t.ei));
  if(!opts.length)throw Error("empty phase-control scope");
  const t=opts[R(opts.length)],M=new Set([...E.keys(),...t.owned]),P=new Map(m.classes.flatMap((p,i)=>M.has(i)?[]:[[i,p]]));
  for(const [j,s] of [[h,z.slot],[t.host,t.slot]])if(P.has(j)&&P.get(j)===roll(s))P.set(j,roll(roll(s)));
  const blocked=n%5===0?new Set([t.slot]):n%11===0?new Set([z.slot]):new Set();
  const got=completeMixed29(m,M,P,z,50000,blocked),want=directlyMixed29(m,M,P,z,blocked);
  if(got.status!==(want?"sat":"unsat"))throw Error("phase-control disagreement");
  controls[got.status]++;
 }
 if(controls.sat!==262||controls.unsat!==98||alternatives!==720)throw Error("control census");
 return {templates:cat.length,normalizedMasks:normalized.size,alternatives,orbits,forbiddenMasks:masks.size,controls};
}
if(typeof require!=="undefined"&&require.main===module){
 const {ordinaryModel}=require("./verify-residual17-ordinary-fibers.js");
 console.log(JSON.stringify(checkMixed29(ordinaryModel)));
}
if(typeof module!=="undefined")module.exports={exception29Catalogue,completeMixed29,mixed29Placements,checkMixed29};
