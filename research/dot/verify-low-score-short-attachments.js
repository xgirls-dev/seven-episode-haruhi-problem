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

function fastScan(data, targets=[24,29,34]){
 const {paths,cycles,byHub,hist,lowHist}=parseInputs(data);
 const perms7=perms(alphabet),ids7=new Map(perms7.map((w,i)=>[w,i]));
 const projection=new Uint16Array(5040*720),byClass=Array.from({length:720},()=>[]);
 for(const [i,l] of lines.entries())for(const c of l)byClass[c].push(i);
 for(const [k,w] of perms7.entries()){
  const map={};[...alphabet].forEach((x,i)=>map[x]=w[i]);
  for(const [i,c] of classes.entries())projection[720*k+i]=ids.get(canon(rename(c,map)));
 }
 const cache=new Map(), stamp=new Uint32Array(5040*cycles.length),plain=cycles.map(c=>[...c.covered]);
 let step=0;
 function get(v,to){
  const key=v+":"+to;
  if(!cache.has(key)){
   const out=[];
   for(const {h,index} of byHub.get(v+":"+pattern(to))??[])
    for(const w of hubPlacements(alphabet,h,to))out.push(index*5040+ids7.get(w));
   cache.set(key,new Uint32Array([...new Set(out)]));
  }
  return cache.get(key);
 }
 const stats={pathHist:{},donorHist:lowHist,sourceCounts:hist,screen:{},exits:[]};
 for(const p of paths){
  stats.pathHist[p.score]=(stats.pathHist[p.score]??0)+1;
  for(let v=1;v<=3;v++){
   const T=p.score+v;
   if(!stats.screen[T])stats.screen[T]={pairs:0,paths:0,uniquePlacement:0,disjoint:0,mandatoryCovered:0,quotients:0,available:0,negative:0,nodes:0};
   const t=stats.screen[T];t.pairs+=lowHist[v]??0;t.paths++;
   if(!targets.includes(T))continue;
   step++;
   const bit=new Uint8Array(720);
   for(const c of p.covered)bit[c]=1;
   // Necessary obligations using the path alone. Enlarging a single
   // root cannot make a line with two pre-existing root contacts usable.
   const sample=lines.map(l=>l.reduce((s,c)=>s+bit[c],0)>=2);
   const req=[];
   for(let c=0;c<720;c++)if(!bit[c]&&byClass[c].every(i=>sample[i]))req.push(c);
   const quotients=new Set();
   for(const h of p.hubs)for(const item of get(v,h)){
    if(stamp[item]===step)continue;stamp[item]=step;t.uniquePlacement++;
    const j=(item/5040)|0,k=item%5040,off=720*k,X=plain[j];
    if(req.length>X.length||X.some(c=>bit[projection[off+c]]))continue;
    t.disjoint++;
    const R=X.map(c=>projection[off+c]);
    if(req.some(c=>!R.includes(c)))continue;
    t.mandatoryCovered++;
    const A=new Set([...p.covered,...R]),code=[...A].sort((a,b)=>a-b).join(",");
    if(quotients.has(code))continue;quotients.add(code);t.quotients++;
    const r=ordinaryInput(A),slots=(r.n-1)/5;
    const len=5040+p.w.length+cycles[j].w.length+6*slots;
    if(!Number.isInteger(slots)||len!==5904-(T-24)/5)throw Error("rank mismatch");
    if(r.n>1&&r.touch!==r.n)continue;
    t.available++;
    const q=exactTight(r.n,r.edges);
    t.nodes+=q.visits;
    if(q.selected===null)t.negative++;
    else{
     const w=perms7[k],map={};[...alphabet].forEach((x,i)=>map[x]=w[i]);
     stats.exits.push({path:p.w,circle:rename(cycles[j].w,map),lines:q.selected,slots,length:len,T});
    }
   }
  }
 }
 return stats;
}

function materialize(exit){
 const {path,circle,lines:chosen,length}=exit,edges=new Map();
 const list=[];
 for(const a of alphabet){
  const s=alphabet.replace(a,"");for(const p of perms(s.slice(1)))list.push(s[0]+p);
 }
 const add=(w,cycle)=>{
  const n=w.length;if(cycle)w+=w.slice(0,6);
  for(let i=0;i<(cycle?n:n-6);i++){
   const u=w.slice(i,i+6),v=w.slice(i+1,i+7);if(!edges.has(u))edges.set(u,[]);edges.get(u).push(v);
  }
 };
 for(const w of perms(alphabet))add(w,false);
 add(path,false);add(circle,true);for(const i of chosen)add(list[i],true);
 const h=[path.slice(0,6)],out=[];
 while(h.length){const q=h.at(-1),row=edges.get(q);if(row?.length)h.push(row.pop());else out.push(h.pop());}
 out.reverse();if(out.length!==length-5)throw Error("not one Euler walk");
 const w=out[0]+out.slice(1).map(x=>x[5]).join("");
 const hits=new Set();
 for(let i=0;i<=w.length-7;i++){const z=w.slice(i,i+7);if(new Set(z).size===7)hits.add(z);}
 if(w.length!==length||hits.size!==5040)throw Error("bad witness");return w;
}

if(typeof module!=="undefined"){
 module.exports={fastScan,parseInputs,materialize};
 if(require.main===module){
  const fs=require("node:fs"),path=require("node:path"),crypto=require("node:crypto");
  const manifest=JSON.parse(fs.readFileSync(path.join(__dirname,"long-cycle-join-inputs.json"),"utf8"));
  const data={};let root=process.argv[2]??path.resolve(__dirname,"../..");
  for(const [k,m] of Object.entries(manifest)){
   if(k==="long-cycles.jsonl")continue;
   const b=fs.readFileSync(path.join(root,m.path));
   const sha=crypto.createHash("sha256").update(b).digest("hex");
   const git=crypto.createHash("sha1").update("blob "+b.length+"\0").update(b).digest("hex");
   if(sha!==m.sha256||git!==m.sha)throw Error("input changed: "+m.path);
   data[k]=b.toString("utf8");
  }
  const r=fastScan(data);
  const expected=JSON.parse(fs.readFileSync(path.join(__dirname,"low-score-short-attachment-certificate.json"),"utf8"));
  if(JSON.stringify(r)!==JSON.stringify(expected))throw Error("certificate mismatch");
  for(const w of r.exits)materialize(w);
  console.log(JSON.stringify(r,null,2));
 }
}
