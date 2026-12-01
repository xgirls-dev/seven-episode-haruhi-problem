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

function lowPairGeometry(source, scores=[1,2,3]){
 const {cycles,byHub}=parseInputs({"short-cycles.jsonl":source});
 const A=perms(alphabet),P=new Map(A.map((x,i)=>[x,i]));
 const proj=new Uint16Array(5040*720);
 for(const [k,w] of A.entries()){
  const map=Object.fromEntries([...alphabet].map((x,j)=>[x,w[j]]));
  for(const [i,c] of classes.entries())proj[k*720+i]=ids.get(canon(rename(c,map)));
 }
 const out={},examples={},C=cycles.map(c=>[...c.covered]), stamp=new Uint32Array(5040*cycles.length);
 let t=0;
 for(const [i,x] of cycles.entries()){
  if(!scores.includes(x.score))continue;
  ++t;const bit=new Uint8Array(720);for(const c of x.covered)bit[c]=1;
  for(const hub of x.hubs)for(const v of scores)for(const y of byHub.get(v+":"+pattern(hub))??[]){
   if(y.index<i)continue;
   for(const action of hubPlacements(alphabet,y.h,hub)){
    const j=P.get(action);if(j===undefined)throw Error("label map");
    const id=y.index*5040+j;
    if(stamp[id]===t)continue;stamp[id]=t;
    const dy=cycles[y.index],r=dy.score, key=[x.score,r].sort().join(":");
    const m=out[key]??(out[key]={relativeMaps:0,overlapHist:{},min:720});
    ++m.relativeMaps;
    let z=0;for(const c of C[y.index])z+=bit[proj[j*720+c]];
    m.overlapHist[z]=(m.overlapHist[z]??0)+1;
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
 return {out,examples};
}

if(typeof module!=="undefined"){
 module.exports={lowPairGeometry};
 if(require.main===module){
  const fs=require("node:fs"),path=require("node:path"),crypto=require("node:crypto");
  const manifest=JSON.parse(fs.readFileSync(path.join(__dirname,"long-cycle-join-inputs.json"),"utf8"));
  const m=manifest["short-cycles.jsonl"],root=process.argv[2]??path.resolve(__dirname,"../..");
  const b=fs.readFileSync(path.join(root,m.path));
  const sha=crypto.createHash("sha256").update(b).digest("hex");
  const git=crypto.createHash("sha1").update("blob "+b.length).update(Buffer.from([0])).update(b).digest("hex");
  if(sha!==m.sha256||git!==m.sha)throw Error("short donor corpus changed");
  const got=lowPairGeometry(b.toString("utf8"));
  const expected=JSON.parse(fs.readFileSync(path.join(__dirname,"two-low-short-hub-overlaps.json"),"utf8"));
  if(JSON.stringify(got)!==JSON.stringify(expected))throw Error("certificate mismatch");
  console.log(JSON.stringify(got,null,2));
 }
}
