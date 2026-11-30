
"use strict";

const alphabet="0123456";
function perms(p,t,cb){
 if(!t){cb(p);return;}
 for(let j=0;j<t.length;j++)perms(p+t[j],t.slice(0,j)+t.slice(j+1),cb);
}
const cls=p=>{const i=p.indexOf("0");return p.slice(i)+p.slice(0,i);};
const tau=p=>p.slice(1,-1)+p[0]+p.at(-1);
const inverse=p=>p.at(-1)+p.slice(0,-1);
function weight(p,q){for(let i=1;i<=7;i++)if(p.slice(i)===q.slice(0,7-i))return i;}
const relabel=(s,p)=>[...s].map(c=>p[+c]).join("");

function arithmetic(cap,n,target){
 const d=Array.from({length:n+1},()=>Array(31).fill(-Infinity)),ways=Array.from({length:n+1},()=>Array(31).fill(0));
 d[0][0]=0;ways[0][0]=1;
 for(let k=1;k<=n;k++)for(let h=0;h<=30;h++)for(let x=0;x<=h;x++){
  const v=d[k-1][h-x]+cap[x];if(v>d[k][h]){d[k][h]=v;ways[k][h]=0;}
  if(v===d[k][h])ways[k][h]+=ways[k-1][h-x];
 }
 const used=cap.slice(0,31).flatMap((v,x)=>v+d[n-1][30-x]===target?[x]:[]);
 if(d[n][30]!==target||String(used)!=="0,2,4")throw Error("arithmetic saturation");
 return ways[n][30];
}

function chains(cap){
 const T={},transitions=new Map();
 function next(e,w){
  const x=inverse(e),key=w+":"+x;
  if(!transitions.has(key)){
   const a=[];perms(x.slice(w),x.slice(0,w),q=>{if(weight(x,q)!==w)throw Error("literal seam");a.push(q);});
   transitions.set(key,a);
  }
  return transitions.get(key);
 }
 for(const H of [0,2,4]){
  const seen=new Set(),entries=[],templates=[],size=cap[H];
  function grow(p,h,r){
   const off=entries.length;
   for(let k=1;k<=6;k++,p=tau(p)){
    const c=cls(p);if(seen.has(c))break;seen.add(c);entries.push(p);
    const remain=h-(6-k),left=size-r-1;
    if(remain<0||remain>5*left||left>cap[remain])continue;
    if(left===0)templates.push({entries:entries.slice(),exit:inverse(p)});
    else for(const q of next(p,3))if(!seen.has(cls(q)))grow(q,remain,r+1);
   }
   while(entries.length>off)seen.delete(cls(entries.pop()));
  }
  grow(alphabet,H,0);
  if(templates.length!==1||templates[0].entries.length!==6*size-H)throw Error("normalized chain catalogue");
  T[H]=templates[0];
 }
 return T;
}

function exactSplice(T,optimized){
 const ids=new Map();perms("0","123456",p=>ids.set(p,ids.size));
 const hs=[0,2,4],states=new Map(),seams=new Map(),by=Array.from({length:14},()=>({}));
 const seen=new Uint8Array(720);let nodes=0;
 function next(opt,e){
  if(seams.has(e))return seams.get(e);
  const a=[];perms(e.slice(4),e.slice(0,4),q=>{if(weight(e,q)!==4)throw Error("link");a.push(q);});seams.set(e,a);return a;
 }
 const rel={};
 for(const a of hs)for(const b of hs){
  const u=new Set(T[a].entries.map(cls));
  rel[a+":"+b]=next(null,T[a].exit).filter(q=>T[b].entries.every(e=>!u.has(cls(relabel(e,q)))));
  if(rel[a+":"+b].length!==2)throw Error("relative links");
 }
 function state(h,p){
  const key=h+":"+p;if(states.has(key))return states.get(key);
  const z=T[h].entries.map(e=>ids.get(cls(relabel(e,p))));let bits=0n;
  for(const c of z)bits|=1n<<BigInt(c);
  const r={z,bits,exit:relabel(T[h].exit,p)};states.set(key,r);return r;
 }
 function search(h,p,exit,mask,k,H){
  nodes++;
  if(k>=13)throw Error("thirteen chains");
  by[k][H]=(by[k][H]??0)+1;
  for(const j of hs){
   const a=k===0?[alphabet]:optimized?rel[h+":"+j].map(q=>relabel(q,p)):next(null,exit);
   for(const q of a){
    const t=state(j,q);
    if(optimized){if(mask&t.bits)continue;search(j,q,t.exit,mask|t.bits,k+1,H+j);}
    else{
     // Independently try all 24 literal links and subtract only actual repeats.
     if(t.z.some(x=>seen[x]))continue;
     for(const x of t.z)seen[x]=1;
     search(j,q,t.exit,0n,k+1,H+j);
     for(const x of t.z)seen[x]=0;
    }
   }
  }
 }
 search(-1,"","",0n,0,0);
 if(nodes!==17043||JSON.stringify(by[12])!==JSON.stringify({8:256,12:64,14:64,16:16}))throw Error("chain census");
 return {nodes,by};
}
function check(capText){
 const cap=capText.trim().split(/\r?\n/).find(s=>s.startsWith("0:")).split(":")[1].trim().split(/\s+/).map(Number);
 if(cap.length<31||cap.some(x=>!Number.isSafeInteger(x)))throw Error("invalid capD");
 const ways=[arithmetic(cap,12,120),arithmetic(cap,13,125)];
 if(String(ways)!=="43252,171106")throw Error("profile census");
 const T=chains(cap),a=exactSplice(T,true),b=exactSplice(T,false);
 if(JSON.stringify(a)!==JSON.stringify(b))throw Error("independent enumeration mismatch");
 const maxHoles=a.by.map(x=>Math.max(-1,...Object.keys(x).map(Number)));
 if(String(maxHoles)!=="0,4,8,12,12,16,16,16,16,14,14,14,16,-1")throw Error("prefix hole envelope");
 return {ways,owned:[0,2,4].map(h=>T[h].entries.length),tested:a.nodes,holesForTwelve:a.by[12],maxChains:12,maxHoles,prefixHistogram:a.by};
}
if(typeof require!=="undefined"&&require.main===module){
 const fs=require("node:fs"),crypto=require("node:crypto");
 const raw=fs.readFileSync(process.argv[2]);
 const id=crypto.createHash("sha1").update("blob "+raw.length+"\0").update(raw).digest("hex");
 if(id!=="7a586e78788179679737c6ffa961eb1e7fb00abb")throw Error("unexpected source table");
 console.log(JSON.stringify(check(raw.toString("utf8"))));
}
if(typeof module!=="undefined")module.exports={check};
