'use strict';

function ordinaryModel(){
 const perm=(s,t,cb)=>{if(!t){cb(s);return;}for(let i=0;i<t.length;i++)perm(s+t[i],t.slice(0,i)+t.slice(i+1),cb);};
 const roll=s=>s.slice(1)+s[0],at0=s=>s.slice(s.indexOf("0"))+s.slice(0,s.indexOf("0"));
 const cyc=s=>{const m=[...s].sort()[0],i=s.indexOf(m);return s.slice(i)+s.slice(0,i);};
 const letters="0123456",classes=[];perm("0",letters.slice(1),c=>classes.push(c));
 const classId=new Map(classes.map((c,i)=>[c,i])),F=[],byFiber=new Map();
 const inTile=classes.map(()=>[]),outTile=classes.map(()=>[]),tiles=[];
 for(const m of letters){
  const map=new Map();classes.forEach((c,i)=>{const key=cyc(c.replace(m,""));if(!map.has(key))map.set(key,[]);map.get(key).push(i);});
  for(const [key,X] of map){
   if(X.length!==6)throw Error("fiber size");
   const f={m,key,X};F.push(f);byFiber.set(m+":"+key,f);
   for(const host of X){
    const s=classes[host],pos=s.indexOf(m),slot=s.slice(pos)+s.slice(0,pos),ei=roll(slot);
    let e=slot.slice(2)+slot[1]+slot[0];const owned=[];
    for(let z=0;z<5;z++){owned.push(classId.get(at0(e)));e=e.slice(1,-1)+e[0]+e.at(-1);}
    if(new Set(owned).size!==5||owned.includes(host)||owned.some(i=>!X.includes(i)))throw Error("literal tile");
    const id=tiles.length;tiles.push({m,host,owned,slot,ei});owned.forEach(c=>inTile[c].push(id));outTile[host].push(id);
   }
  }
 }
 if(F.length!==840||tiles.length!==5040||inTile.some(a=>a.length!==35)||outTile.some(a=>a.length!==7))throw Error("atlas geometry");
 return {classes,classId,at0,F,byFiber,inTile,outTile,tiles};
}

function ordinaryPrecheck(M,A,rootAllowed,rootEntries,k,model){
 // M: certainly omitted classes; A: may be omitted; rootAllowed: may start
 // retained, including future retained classes. Known root entry map controls R2.
 if(M.size>5*k||A.size<5*k||[...M].some(x=>!A.has(x)||rootAllowed.has(x))||[...rootEntries.keys()].some(x=>A.has(x)||!rootAllowed.has(x)))return {status:"input"};
 const {classes,inTile,outTile,tiles}=model;
 const live=new Uint8Array(tiles.length),potential=new Set();
 for(const x of A)for(const u of inTile[x])if(!live[u]&&tiles[u].owned.every(y=>A.has(y))){live[u]=1;for(const y of tiles[u].owned)potential.add(y);}
 if(potential.size<5*k||[...M].some(x=>!potential.has(x)))return {status:"geometry",forcedRetained:[...A].filter(x=>!potential.has(x))};
 // Roots and reached hosts are separate so a known root phase cannot reopen
 // via any candidate that owns it (which would already violate A).
 const seen=new Uint8Array(classes.length),reached=new Set(),queue=[...rootAllowed];
 for(const x of queue)seen[x]=1;
 for(let q=0;q<queue.length;q++){
  const h=queue[q];
  for(const u of outTile[h])if(live[u]){
   const t=tiles[u];
   if(rootEntries.get(h)===t.ei)continue;
   for(const x of t.owned){
    reached.add(x);
    if(!seen[x]){seen[x]=1;queue.push(x);}
   }
  }
 }
 if(reached.size<5*k||[...M].some(x=>!reached.has(x)))return {status:"root",forcedRetained:[...A].filter(x=>!reached.has(x))};
 return {status:"pass",forcedRetained:[...A].filter(x=>!reached.has(x)),candidates:[...live].reduce((a,b)=>a+b,0)};
}

function checkOrdinaryFibers(){
 const m=ordinaryModel(),{F,classes,tiles}=m;
 const belongs=classes.map(()=>[]);F.forEach((f,i)=>f.X.forEach(x=>belongs[x].push(i)));
 const pair=new Map();
 for(const a of belongs)for(let i=0;i<a.length;i++)for(let j=i+1;j<a.length;j++){const k=a[i]+","+a[j];pair.set(k,(pair.get(k)??0)+1);}
 let one=0,two=0;
 for(const [key,d] of pair){
  if(d===1){one++;continue;}
  if(d!==2)throw Error("unexpected fiber intersection");
  const [i,j]=key.split(",").map(Number),a=F[i],b=F[j];
  if(a.m===b.m)throw Error("same-marker intersection");
  const common=a.X.filter(x=>b.X.includes(x)),M=new Set([...a.X,...b.X]);
  if(common.length!==2||M.size!==10)throw Error("wrong overlap");
  let disjoint=0;
  for(const h of a.X)for(const k of b.X){
   const aa=a.X.filter(x=>x!==h),bb=b.X.filter(x=>x!==k);
   if(aa.some(x=>bb.includes(x)))continue;
   disjoint++;
   if(!aa.includes(k)||!bb.includes(h))throw Error("missing mutual parent");
  }
  if(disjoint!==2)throw Error("unexpected disjoint choices");
  const roots=new Set(classes.flatMap((_,x)=>M.has(x)?[]:[x]));
  const result=ordinaryPrecheck(M,M,roots,new Map(),2,m);
  if(result.status!=="root")throw Error("expected rooted obstruction");
  two++;
 }
 if(one!==10080||two!==2520)throw Error("intersection census");
 return {classes:classes.length,fibers:F.length,orientedTiles:tiles.length,pairsIntersectingOnce:one,pairsIntersectingTwice:two,rootlessTenClassMasks:two};
}
if(typeof require!=="undefined"&&require.main===module)console.log(JSON.stringify(checkOrdinaryFibers()));
if(typeof module!=="undefined")module.exports={ordinaryModel,ordinaryPrecheck,checkOrdinaryFibers};
