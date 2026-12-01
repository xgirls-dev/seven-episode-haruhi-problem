"use strict";
const alphabet="1234567";
function perms(s){
  if(!s.length)return [""];
  return [...s].flatMap((c,i)=>perms(s.slice(0,i)+s.slice(i+1)).map(w=>c+w));
}
function canon(s){const p=s.indexOf([...s].sort()[0]);return s.slice(p)+s.slice(0,p);}
const classes=perms(alphabet.slice(1)).map(w=>"1"+w), ids=new Map(classes.map((w,i)=>[w,i])), state=new Map();
for(const [i,w] of classes.entries())for(let j=0;j<7;j++)state.set((w.slice(j)+w.slice(0,j)).slice(0,6),i);
const lines=[];
for(const a of alphabet){
  const s=alphabet.replace(a,"");
  for(const p of perms(s.slice(1))){
    const q=s[0]+p;
    lines.push(Array.from({length:6},(_,i)=>ids.get(canon(q.slice(0,i+1)+a+q.slice(i+1)))));
  }
}
function pattern(w){const a=[...new Set(w)];return [...w].map(c=>a.indexOf(c)).join("");}
function rename(w,map){let t="";for(const x of w)t+=map[x];return t;}
function spell(w, closed){
  const s=closed?w+w.slice(0,5):w,seen=new Set(),covered=new Set(),hubs=[];
  for(let i=0;i<=s.length-6;i++){
    const q=s.slice(i,i+6);if(seen.has(q))return null;seen.add(q);
    if(state.has(q))covered.add(state.get(q));else hubs.push(q);
  }
  if(!closed&&(!state.has(w.slice(0,6))||!state.has(w.slice(-6))))return null;
  return {w,covered,hubs,score:closed?6*covered.size-5*w.length:6*(covered.size-1)-5*(w.length-6)};
}
function parseInputs(data){
  const paths=new Map(),hist={};
  for(const [file,src] of Object.entries(data)){
    if(!file.endsWith(".txt"))continue;
    hist[file]={};
    for(let w of src.split("\n")){
      w=w.replace(/^\ufeff/,"").replace(/\r$/,"");
      if(w.length<6||w.length>864||/[^1-7]/.test(w))continue;
      const first=w.slice(0,6);
      if(!state.has(first)||!state.has(w.slice(-6)))continue;
      const a=[...new Set(first+alphabet)],map={};
      a.forEach((x,i)=>map[x]=alphabet[i]);w=rename(w,map);
      const p=spell(w,false);if(!p)continue;
      hist[file][p.score]=(hist[file][p.score]??0)+1;
      const key=w.length+":"+[...p.covered].sort((a,b)=>a-b).join(",")+":"+[...p.hubs].sort().join(",");
      if(!paths.has(key))paths.set(key,p);
    }
  }
  const cycles=[], byHub=new Map();let lowHist={};
  for(const line of data["short-cycles.jsonl"].trim().split("\n")){
    const row=JSON.parse(line);
    for(const [w,v] of Object.entries(row.cycles)){
      if(v<1||v>3)continue;
      const c=spell(w,true);
      if(!c||c.score!==v||w.length!==row.period)throw Error("invalid short donor");
      let index=cycles.length;cycles.push(c);lowHist[v]=(lowHist[v]??0)+1;
      for(const h of c.hubs){
        const key=v+":"+pattern(h);if(!byHub.has(key))byHub.set(key,[]);
        byHub.get(key).push({h,index});
      }
    }
  }
  return {paths:[...paths.values()],cycles,byHub,hist,lowHist};
}
function* hubPlacements(donor,from,to){
  const left=[...new Set(from)],right=[...new Set(to)], map={};
  left.forEach((v,i)=>map[v]=right[i]);
  const a=[...alphabet].filter(x=>!left.includes(x)),b=[...alphabet].filter(x=>!right.includes(x));
  for(const p of perms(b.join(""))){
    a.forEach((x,i)=>map[x]=p[i]);yield rename(donor,map);
  }
}
function exactTight(n, edges, limit=2000){
  let visits=0;
  function solve(n,edges){
    if(n===1)return [];
    if(++visits>limit)throw Error("visit cap");
    const near=Array.from({length:n},()=>[]);
    for(let i=0;i<edges.length;i++)for(const v of edges[i].on)near[v].push(i);
    let v=0;
    for(let i=1;i<n;i++)if(near[i].length<near[v].length)v=i;
    for(const i of near[v]){
      const {id,on}=edges[i],R=new Set(on),rep=Math.min(...on),index=[];
      let N=0;
      for(let j=0;j<n;j++)if(!R.has(j)||j===rep)index[j]=N++;
      for(const j of R)index[j]=index[rep];
      const next=[];
      for(let k=0;k<edges.length;k++)if(k!==i){
        const o=edges[k],map=o.on.map(v=>index[v]);
        if(new Set(map).size===6)next.push({id:o.id,on:map});
      }
      const ret=solve(N,next);if(ret!==null)return [id,...ret];
    }
    return null;
  }
  if((n-1)%5)throw Error("non-tight case");
  const selected=solve(n,edges);return {visits,selected};
}
function ordinaryInput(A) {
  const g=Array(720).fill(0),edges=[];let n=1;
  for(let i=0;i<720;i++)if(!A.has(i))g[i]=n++;
  const touch=new Set();
  for(const [id,row] of lines.entries()){
    const on=row.map(i=>g[i]);
    if(new Set(on).size!==6)continue;
    for(const v of on)touch.add(v);
    edges.push({on,id});
  }
  return {n,edges,touch:touch.size};
}


function twoLowTight(data, opt={}){
 const {paths,cycles,byHub,lowHist}=parseInputs(data);
 const targets=opt.targets??[24,29,34],labels=perms(alphabet),labelId=new Map(labels.map((w,i)=>[w,i]));
 const proj=new Uint16Array(720*5040),cache=new Map(),stamp=new Uint32Array(cycles.length*5040),
       joinedStamp=new Uint32Array(cycles.length*5040),source=cycles.map(x=>[...x.covered]);
 for(const [j,w] of labels.entries()){
  const map=Object.fromEntries([...alphabet].map((x,i)=>[x,w[i]]));
  for(const [i,c] of classes.entries())proj[720*j+i]=ids.get(canon(rename(c,map)));
 }
 function maps(v,to){
  const key=v+":"+to;
  if(!cache.has(key)){
   const q=new Set();
   for(const {h,index} of byHub.get(v+":"+pattern(to))??[])
    for(const w of hubPlacements(alphabet,h,to)){
     const i=labelId.get(w);if(i===undefined)throw Error("not a label permutation");
     q.add(index*5040+i);
    }
   cache.set(key,new Uint32Array(q));
  }
  return cache.get(key);
 }
 const stats={pathHist:{},donorHist:lowHist,raw:{},directByScore:{},caps:[],positives:[],kept:[]};
 const result=(T)=>stats.raw[T]??(stats.raw[T]={paths:0,shapePairs:0,orderedAttached:0,disjointSecond:0,quotients:0,available:0,negative:0,nodes:0});
 const cycleIds=item=>[Math.floor(item/5040),item%5040];
 function spellIt(item){
  const [i,j]=cycleIds(item),w=labels[j];
  return rename(cycles[i].w,Object.fromEntries([...alphabet].map((x,k)=>[x,w[k]])));
 }
 let t=0,t2=0;
 function disjoint(item,B){
  const j=item%5040, off=720*j,C=source[(item/5040)|0];
  for(let i=0;i<C.length;i++)if(B[proj[off+C[i]]])return false;
  return true;
 }
 for(const p of paths){
  if(opt.scores&&!opt.scores.includes(p.score))continue;
  const Tset=targets.filter(T=>T-p.score>=2&&T-p.score<=6);if(!Tset.length)continue;
  stats.pathHist[p.score]=(stats.pathHist[p.score]??0)+1;
  const B=new Uint8Array(720);for(const c of p.covered)B[c]=1;
  const got=[[],[],[],[]];
  for(let q=1;q<=3;q++){
   if(!Tset.some(T=>T-p.score-q>=1&&T-p.score-q<=3))continue;
   const k=p.score+":"+q, direct=stats.directByScore[k]??(stats.directByScore[k]={paths:0,placed:0,passed:0});
   direct.paths++;++t;
   for(const h of p.hubs)for(const item of maps(q,h)){
    if(stamp[item]===t)continue;stamp[item]=t;direct.placed++;
    if(!disjoint(item,B))continue;direct.passed++;got[q].push(item);
   }
  }
  for(const T of Tset){
   const s=T-p.score,r=result(T),unionSeen=new Set();r.paths++;
   for(let a=1;a<=3;a++){
    const b=s-a;if(b<a||b>3)continue;
    r.shapePairs+=a===b?lowHist[a]*(lowHist[a]+1)/2:lowHist[a]*lowHist[b];
   }
   if(opt.directOnly)continue;
   for(let a=1;a<=3;a++){
    const b=s-a;if(b<1||b>3)continue;
    const pairs=new Set(got[b]);
    for(const first of got[a]){
     const w=spellIt(first),c=spell(w,true);
     if(!c||!c.hubs.some(h=>p.hubs.includes(h))||[...c.covered].some(i=>B[i]))throw Error("incorrect first attachment");
     const allHubs=[...new Set([...p.hubs,...c.hubs])],AB=B.slice();
     for(const i of c.covered)AB[i]=1;
     ++t2;
     for(const h of allHubs)for(const second of maps(b,h)){
      if(joinedStamp[second]===t2)continue;joinedStamp[second]=t2;
      if(second<first&&pairs.has(second))continue; // this pair has both orders rooted at the path
      r.orderedAttached++;
      if(!disjoint(second,AB))continue;r.disjointSecond++;
      const u=spellIt(second),d=spell(u,true);
      if(!d||!d.hubs.some(x=>allHubs.includes(x))||[...d.covered].some(x=>AB[x]))throw Error("incorrect second attachment");
      const A=new Set([...p.covered,...c.covered,...d.covered]),key=[...A].sort((x,y)=>x-y).join(",");
      if(unionSeen.has(key))continue;unionSeen.add(key);r.quotients++;
      const o=ordinaryInput(A),slots=(o.n-1)/5,length=5040+p.w.length+w.length+u.length+6*slots;
      if(!Number.isInteger(slots)||length!==5904-(T-24)/5)throw Error("tight arithmetic");
      if(o.n>1&&o.touch!==o.n)continue;r.available++;
      const W={path:p.w,circles:[w,u],slots,length,T};
      try{
       const f=exactTight(o.n,o.edges,10000);r.nodes+=f.visits;
       if(f.selected===null)r.negative++;else stats.positives.push({...W,lines:f.selected});
      }catch(e){
       if(e.message!=="visit cap")throw e;stats.caps.push(W);
      }
     }
    }
   }
  }
 }
 return stats;
}

if(typeof module!=="undefined"){
  module.exports={twoLowTight};
  if(require.main===module){
    const fs=require("node:fs"),path=require("node:path"),crypto=require("node:crypto");
    const manifest=JSON.parse(fs.readFileSync(path.join(__dirname,"long-cycle-join-inputs.json"),"utf8"));
    const data={},root=process.argv[2]??path.resolve(__dirname,"../..");
    for(const [key,m] of Object.entries(manifest)){
      if(key==="long-cycles.jsonl")continue;
      const b=fs.readFileSync(path.join(root,m.path));
      const sha=crypto.createHash("sha256").update(b).digest("hex");
      const git=crypto.createHash("sha1").update("blob "+b.length).update(Buffer.from([0])).update(b).digest("hex");
      if(sha!==m.sha256||git!==m.sha)throw Error("input changed: "+m.path);
      data[key]=b.toString("utf8");
    }
    const got=twoLowTight(data,{targets:[34]});
    const expected=JSON.parse(fs.readFileSync(path.join(__dirname,"two-low-short-tight-34.json"),"utf8"));
    if(JSON.stringify(got)!==JSON.stringify(expected))throw Error("certificate mismatch");
    console.log(JSON.stringify(got,null,2));
  }
}
