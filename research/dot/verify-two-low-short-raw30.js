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

function rankComplete(n,edges,slots,cap=3000){
 let nodes=0,limited=false;
 function go(n,E,m){
  if(n===1)return m===0?[]:null;
  if(++nodes>cap){limited=true;return null;}
  const slack=5*m-(n-1);
  if(slack<0||slack>1||m<=0)return null;
  const near=Array.from({length:n},()=>[]);
  for(const l of E)for(const x of l.on)near[x].push(l);
  let v=0;
  for(let i=1;i<n;i++)if(near[i].length<near[v].length)v=i;
  for(const l of near[v]){
   const on=new Set(l.on),id=Array(n);let N=0,root=-1;
   for(let i=0;i<n;i++)if(on.has(i)){if(root<0)root=N++;id[i]=root;}else id[i]=N++;
   const allowed=6-(5*(m-1)-(N-1)),next=[];
   if(allowed>6)continue;
   for(const r of E)if(r!==l){
    const a=[...new Set(r.on.map(x=>id[x]))];
    if(a.length>=allowed)next.push({id:r.id,on:a});
   }
   const tail=go(N,next,m-1);
   if(limited)return null;
   if(tail!==null)return [l.id,...tail];
  }
  return null;
 }
 const selected=go(n,edges.filter(x=>x.on.length>=6-(5*slots-(n-1))),slots);
 return {nodes,limited,selected};
}
function t30Ordinary(A,B,K){
 const occupied=new Int16Array(720),rights=new Uint8Array(720);
 for(const c of A)rights[c]=1;
 for(const c of B)rights[c]=K===2?2:1;
 let n=K;
 for(let c=0;c<720;c++)occupied[c]=rights[c]?rights[c]-1:n++;
 const e=K===1?((n-1)%5===0?0:1):0;
 const slots=(n-1+e)/5;
 if(!Number.isInteger(slots))throw Error("rank residue");
 const E=[],present=new Uint8Array(n);
 for(const [id,row] of lines.entries()){
  const on=[...new Set(row.map(c=>occupied[c]))];
  if(on.length<6-e)continue;
  for(const x of on)present[x]=1;
  E.push({id,on});
 }
 return {n,e,slots,available:n===1||present.every(Boolean),E};
}

function zeroHubPairs(source, scores=[1,2,3]){
 const {cycles,byHub}=parseInputs({"short-cycles.jsonl":source});
 const A=perms(alphabet),P=new Map(A.map((x,i)=>[x,i]));
 const proj=new Uint16Array(5040*720);
 for(const [k,w] of A.entries()){
  const map=Object.fromEntries([...alphabet].map((x,j)=>[x,w[j]]));
  for(const [i,c] of classes.entries())proj[k*720+i]=ids.get(canon(rename(c,map)));
 }
 const out={},examples={},zero=[],C=cycles.map(c=>[...c.covered]), stamp=new Uint32Array(5040*cycles.length);
 let t=0;
 for(const [i,x] of cycles.entries()){
  if(!scores.includes(x.score))continue;
  ++t;const bit=new Uint8Array(720);for(const c of x.covered)bit[c]=1;
  for(const hub of x.hubs)for(const v of scores)for(const y of byHub.get(v+":"+pattern(hub))??[]){
   if(y.index<i || x.score!==1&&v!==1)continue;
   for(const action of hubPlacements(alphabet,y.h,hub)){
    const j=P.get(action);if(j===undefined)throw Error("label map");
    const id=y.index*5040+j;
    if(stamp[id]===t)continue;stamp[id]=t;
    const dy=cycles[y.index],r=dy.score, key=[x.score,r].sort().join(":");
    const m=out[key]??(out[key]={relativeMaps:0,overlapHist:{},min:720});
    ++m.relativeMaps;
    let z=0;for(const c of C[y.index])z+=bit[proj[j*720+c]];
    m.overlapHist[z]=(m.overlapHist[z]??0)+1;
    if(z===0)zero.push({i,j:y.index,act:action,key,first:x.w,second:dy.w});
    if(z<m.min){m.min=z;examples[key]={i,j:y.index,act:action,first:x.w,second:dy.w,min:z};}
   }
  }
 }
 for(const e of Object.values(examples)){
  const map=Object.fromEntries([...alphabet].map((a,i)=>[a,e.act[i]]));
  const u=spell(e.first,true),v=spell(rename(e.second,map),true);
  if(!u.hubs.some(h=>v.hubs.includes(h))||[...u.covered].filter(c=>v.covered.has(c)).length!==e.min)
   throw Error("bad witness");
 }
 return {out,examples,zero};
}

function setup30(){
 const labels=perms(alphabet),maps=labels.map(w=>Object.fromEntries([...alphabet].map((x,k)=>[x,w[k]])));
 const proj=new Uint16Array(5040*720);
 for(const [i,map] of maps.entries())for(const [j,w] of classes.entries())proj[720*i+j]=ids.get(canon(rename(w,map)));
 const inc=Array.from({length:720},()=>[]);
 for(const [i,row] of lines.entries())for(const v of row)inc[v].push(i);
 return {maps,labels,proj,inc};
}
function pathMeta30(p,inc){
 const bit=new Uint8Array(720),H=new Set(p.hubs);
 for(const c of p.covered)bit[c]=1;
 const touch=lines.map(row=>row.reduce((s,i)=>s+bit[i],0)),need=[[],[]];
 for(let c=0;c<720;c++)if(!bit[c]){
  const q=Math.min(...inc[c].map(i=>touch[i]));if(q>=2)need[0].push(c);if(q>=3)need[1].push(c);
 }
 return {bit,H,need};
}
function close30(p,C,shared,dup,need,memo,stats,item,report,partition){
 const K=shared||dup?1:2, e=1-dup-(K-1);
 if(e<0)throw Error("overlap/anchor arithmetic");
 for(const c of need[e])if(!C.has(c))return;
 stats.mandatory++;
 const sets=K===2&&partition?partition:[p.covered,C];
 const sig=K+":"+e+":"+(K===1?[[...new Set(sets.flatMap(a=>[...a]))]]:sets.map(a=>[...a]))
     .map(a=>a.sort((x,y)=>x-y).join(",")).sort().join(":");
 if(memo.has(sig))return;memo.add(sig);stats.quotients++;
 const P=t30Ordinary(sets[0],sets[1],K);
 const {circles}=item();
 if(P.e!==e||5040+p.w.length+circles.reduce((x,w)=>x+w.length,0)+6*P.slots!==5904)throw Error("length mismatch");
 if(!P.available)return;
 stats.available++;
 const x=rankComplete(P.n,P.E,P.slots,20000);stats.nodes+=x.nodes;
 if(x.limited||x.selected!==null){
  const record={path:p.w,circles,lines:x.selected,length:5904,slots:P.slots};
  (x.limited?report.caps:report.hits).push(record);
 }else stats.negative++;
}
function stats30(){return {paths:0,trials:0,overlapOK:0,mandatory:0,quotients:0,available:0,negative:0,nodes:0};}

function solve30Relative(data,bank){
 const {paths}=parseInputs(data),{maps,proj,inc}=setup30();
 const pairs={};
 for(const q of bank){
  const a=spell(q.first,true),b=spell(rename(q.second,Object.fromEntries([...alphabet].map((x,k)=>[x,q.act[k]]))),true);
  if(!a||!b||a.score+b.score!==q.key.split(":").map(Number).reduce((a,b)=>a+b,0)||
     [...a.covered].some(c=>b.covered.has(c))||!a.hubs.some(x=>b.hubs.includes(x)))throw Error("bad relative bank");
  (pairs[q.key]??=[]).push({w:[a.w,b.w],A:[...a.covered,...b.covered],H:[...new Set([...a.hubs,...b.hubs])]});
 }
 const keys={26:"1:3",27:"1:2",28:"1:1"},report={stats:{},hits:[],caps:[]};
 for(const p of paths){
  if(!keys[p.score])continue;
  const q=report.stats[p.score]??(report.stats[p.score]=stats30());q.paths++;
  const {bit,H,need}=pathMeta30(p,inc),memo=new Set();
  for(const b of pairs[keys[p.score]])for(let t=0;t<5040;t++){
   q.trials++;
   let r=0,off=720*t;
   for(const c of b.A){r+=bit[proj[off+c]];if(r===2)break;}
   if(r>1)continue;q.overlapOK++;
   const map=maps[t],shared=r===0&&b.H.some(h=>H.has(rename(h,map)));
   const C=new Set(b.A.map(c=>proj[off+c]));
   close30(p,C,shared,r,need,memo,q,()=>({circles:b.w.map(w=>rename(w,map))}),report);
  }
 }
 return report;
}

function solve30Direct(data,opt={}){
 const {paths,cycles,byHub}=parseInputs(data),{maps,labels,proj,inc}=setup30(),C=cycles.map(d=>[...d.covered]);
 const index=new Map(labels.map((w,i)=>[w,i])),byV=[[],[],[],[]],cache=new Map();
 cycles.forEach((d,i)=>byV[d.score].push(i));
 function table(v,h){
  const key=v+":"+h;
  if(!cache.has(key)){
   const q=new Set();
   for(const {h:u,index:i} of byHub.get(v+":"+pattern(h))??[])
    for(const w of hubPlacements(alphabet,u,h))q.add(i*5040+index.get(w));
   cache.set(key,new Uint32Array(q));
  }
  return cache.get(key);
 }
 const ranges={24:[3,3],26:[3,1],27:[2,1],28:[1,1]},report={stats:{},hits:[],caps:[]};
 const seen=new Uint32Array(cycles.length*5040);let epoch=0;
 for(const p of paths){
  const v=ranges[p.score];if(!v||opt.scores&&!opt.scores.includes(p.score))continue;
  const [a,b]=v,q=report.stats[p.score]??(report.stats[p.score]=Object.assign(stats30(),{firstTrials:0,firstDisjoint:0}));
  q.paths++;++epoch;
  const {bit,H,need}=pathMeta30(p,inc),memo=new Set(),direct=[];
  for(const h of p.hubs)for(const id of table(a,h)){
   if(seen[id]===epoch)continue;seen[id]=epoch;q.firstTrials++;
   const i=(id/5040)|0,m=id%5040,off=720*m;
   if(C[i].some(c=>bit[proj[off+c]]))continue;
   direct.push(id);
  }
  q.firstDisjoint+=direct.length;
  const trials=direct.length*byV[b].length*5040;
  if(trials>(opt.maxSecond??50000000)){
   report.caps.push({path:p.w,stage:"pair-budget",trials});continue;
  }
  for(const id of direct){
   const i=(id/5040)|0,j=id%5040,first=spell(rename(cycles[i].w,maps[j]),true);
   if(!first||!first.hubs.some(h=>H.has(h))||[...first.covered].some(c=>bit[c]))throw Error("bad hub-only first");
   const A=new Set([...p.covered,...first.covered]),AH=new Set([...H,...first.hubs]),mark=bit.slice();
   for(const c of first.covered)mark[c]=1;
   for(const k of byV[b])for(let t=0;t<5040;t++){
    q.trials++;
    let r=0,off=720*t;
    for(const c of C[k]){r+=mark[proj[off+c]];if(r===2)break;}
    if(r>1)continue;q.overlapOK++;
    const map=maps[t],shared=r===0&&cycles[k].hubs.some(h=>AH.has(rename(h,map)));
    const B=new Set(C[k].map(c=>proj[off+c])),Cd=new Set([...first.covered,...B]);
    close30(p,Cd,shared,r,need,memo,q,()=>({circles:[first.w,rename(cycles[k].w,map)]}),report,[A,B]);
   }
  }
  if(opt.progress&&q.paths%1024===0)opt.progress({score:p.score,counts:q,caps:report.caps.length,hits:report.hits.length});
 }
 return report;
}

if(typeof module!=="undefined"&&require.main===module){
 const fs=require("node:fs"),path=require("node:path"),crypto=require("node:crypto");
 const read=f=>JSON.parse(fs.readFileSync(path.join(__dirname,f),"utf8"));
 const prior=read("two-low-short-tight-2429.json"),geo=read("two-low-short-hub-overlaps.json");
 if(["25:2","25:3","26:1","26:2","27:1"].some(k=>prior.directByScore[k].passed!==0)||
    ["2:2","2:3","3:3"].some(k=>geo.out[k].min<1))throw Error("invalid prerequisite certificate");
 const wanted=read("two-low-short-raw30.json"), manifest=read("long-cycle-join-inputs.json");
 const root=process.argv[3]??path.resolve(__dirname,"../.."),inputs={};
 for(const [name,m] of Object.entries(manifest)){
  if(name==="long-cycles.jsonl")continue;
  const b=fs.readFileSync(path.join(root,m.path));
  const sha=crypto.createHash("sha256").update(b).digest("hex");
  const git=crypto.createHash("sha1").update("blob "+b.length).update(Buffer.from([0])).update(b).digest("hex");
  if(sha!==m.sha256||git!==m.sha)throw Error("pinned input changed: "+m.path);
  inputs[name]=b.toString("utf8");
 }
 const mode=process.argv[2]??"all";
 if(!["all","relative","direct"].includes(mode))throw Error("invalid mode");
 const check=(got,expected)=>{
  if(JSON.stringify(got)!==JSON.stringify(expected))throw Error("certificate mismatch");
 };
 if(mode!=="direct"){
  const {zero}=zeroHubPairs(inputs["short-cycles.jsonl"]);check(zero,wanted.bank);
  const got=solve30Relative(inputs,zero);check(got,wanted.relative);
  console.log(JSON.stringify(got,null,2));
 }
 if(mode!=="relative"){
  const got=solve30Direct(inputs);check(got,wanted.direct);
  console.log(JSON.stringify(got,null,2));
 }
}