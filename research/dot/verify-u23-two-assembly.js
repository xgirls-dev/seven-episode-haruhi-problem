"use strict";
const {labels,pathFrom,corridorCatalogue,solve,solveTwo,verify,makePath}=require("./verify-u22-ring.js");
const fs=require("node:fs"),assert=require("node:assert/strict");
const lines=fs.readFileSync(process.argv[2],"utf8").trim().split("\n");
assert(lines.every(l=>Number(l.split(" ")[1])>=0));
const z=lines.map(s=>s.split(" ")).filter(([u,m])=>+u<=23&&+m<=2).map(([u,m,w])=>[+u,+m,w]);
const {to}=corridorCatalogue();
const bit=Array.from({length:720},(_,i)=>1n<<BigInt(i));
const bin=x=>x.reduce((b,i)=>b|bit[i],0n);
const read=b=>labels.flatMap((_,i)=>(b&bit[i])?[i]:[]);
const rev=s=>[...s].reverse().join("");
const rev6=s=>rev(s.slice(0,6))+s[6];
function canon(s){let i=s.indexOf("1");return s.slice(i)+s.slice(0,i);}
const labelid=new Map(labels.map((x,i)=>[x,i]));
const ri=labels.map(x=>labelid.get(canon(rev(x))));
assert(ri.every((x,i)=>ri[x]===i));
const rm=b=>bin(read(b).map(i=>ri[i]));
const cat=z.map(()=>new Map());
function item(j,start){
 const c=cat[j];if(c.has(start))return c.get(start);
 const [u,m,w]=z[j],p=pathFrom([[-1,w]],start),a={b:bin(p.ids),end:p.tail};
 assert.equal(p.ids.length,30+11*u-6*m);
 c.set(start,a);return a;
}
function append(end,k,j){
 const a=to[k].map(i=>end[i]).join("");
 const s=a+[...end].find(x=>!a.includes(x));
 return item(j,s);
}
function wings(start,occupied,U,E){
 let layer=[{u:0,m:0,b:0n,end:start,p:[]}];
 const all=[];
 while(layer.length){
  all.push(...layer);
  const next=new Map();
  for(const {u,m,b,end,p} of layer){
   for(let j=0;j<z.length;j++){
    const [du,dm,w]=z[j],a=u+du,d=m+dm;
    if(a>U||d>E||2*((U-a)%2)>E-d)continue;
    if((du%2)&&U%2===0&&E<4)continue;
    for(let k=0;k<8;k++){
     const q=append(end,k,j);
     if(q.b&(b|occupied))continue;
     const v=q.b|b,key=[a,d,q.end,v.toString(16)].join(":");
     if(!next.has(key))next.set(key,{u:a,m:d,end:q.end,b:v,p:[...p,[k,w]]});
    }
   }
  }
  layer=[...next.values()];
 }
 return all;
}


const base="1234567", all=(1n<<720n)-1n;
function target(s,k){const a=to[k].map(i=>s[i]).join("");return a+[...s].find(x=>!a.includes(x));}
const pop=b=>{let n=0;for(;b;b&=b-1n)n++;return n;};
function edgeReverse(edges){return edges.slice().reverse().map(([a,b,d])=>[rev(b),rev(a),d]);}
const core=[], keys=new Set();
for(const row of fs.readFileSync(process.argv[3],"utf8").trim().split("\n").filter(Boolean)){
 const [s,d,h,r]=row.split(":"),u=+s,D=+d,M=BigInt("0x"+h);
 if(D>5||D<(u%2?4:3)||(! (u%2)&&D>4))continue;
 assert(D>=3);
 const trace=r.split(";").filter(Boolean).map(x=>{const [k,w]=x.split(",");return [Number(k),w]});
 const q=pathFrom(trace);assert.equal(M,bin(q.ids));
 const id=[u,D,M.toString(16),q.tail].join(":");
 if(keys.has(id))continue;
 keys.add(id);core.push({u,D,e:D,mask:M,start:base,tail:q.tail,edges:q.edges,X:0,c:new Map()});
}
const ext=[];
for(const p of core)if((p.D===3&&p.u%2===0)||(p.D===4&&p.u%2===1)){
 for(let j=0;j<z.length;j++){
  const [u,m,w]=z[j];
  if(m||p.u+u>23)continue;
  const v=item(j,target(p.tail,1789));
  if(pop(v.b&p.mask)===1){
   ext.push({...p,u:p.u+u,X:1,mask:p.mask|v.b,tail:v.end,edges:[...p.edges,...pathFrom([[1789,w]],p.tail).edges],c:new Map()});
  }
  const start=rev6(p.start),l=item(j,target(start,1789));
  if(pop(l.b&rm(p.mask))===1){
   ext.push({...p,u:p.u+u,X:1,mask:p.mask|rm(l.b),start:rev6(l.end),edges:[...edgeReverse(pathFrom([[1789,w]],start).edges),...p.edges],c:new Map()});
  }
 }
}
// Relabel a block whose entry is p.start to the requested raw state.
const permutation=new Map();
function relabel(p,s){
 if(p.c.has(s))return p.c.get(s);
 const map=[...base].map(x=>s[p.start.indexOf(x)]),name=map.join("");
 if(!permutation.has(name))permutation.set(name,labels.map(l=>labelid.get(canon([...l].map(x=>map[+x-1]).join("")))));
 const ids=permutation.get(name);
 const a={b:bin(read(p.mask).map(i=>ids[i])),end:[...p.tail].map(x=>map[+x-1]).join(""),map};
 p.c.set(s,a);return a;
}
const wstats=new Map(), status=new Map(), mix=[];
function tally(t,key,n=1){t.set(key,(t.get(key)||0)+n);}
const keysBody=new Set();
function body(p,q,tr,j,atr,Kmax,X){
 const B=p.mask|tr.b|atr.b,U=p.u+q.u+tr.u;
 if(U>23)return;
 const id=[U,Kmax,X,B.toString(16),p.start,atr.end].join(":");
 if(keysBody.has(id))return;
 keysBody.add(id);tally(wstats,X+":bodies");
 const l=wings(rev6(p.start),rm(B),23-U,Kmax),r=wings(atr.end,B,23-U,Kmax);
 const grp=new Map();
 for(const y of r){if(!grp.has(y.u))grp.set(y.u,[]);grp.get(y.u).push(y);}
 for(const a of l){
  const al=rm(a.b);
  for(const b of grp.get(23-U-a.u)||[]){
   const K=Kmax-a.m-b.m;if(K<0)continue;
   tally(wstats,X+":matches");
   if(al&b.b)continue;
   tally(wstats,X+":physical");
   const M=B|al|b.b, key=K+":"+M.toString(16);
   if(status.has(key))continue;
   const root=read(M),C=(720-root.length-29*K)/5;
   assert(Number.isInteger(C));
   if(C<0){status.set(key,"impossible:cardinality");continue;}
   const L=edgeReverse(pathFrom(a.p,rev6(p.start)).edges),R=pathFrom(b.p,atr.end).edges;
   const mid=pathFrom(tr.p,p.tail).edges;
   const from=mid.length?mid.at(-1)[1]:p.tail.slice(0,6);
   const to=target(tr.end,j).slice(0,6);
   const mapped=q.edges.map(([a,b,d])=>[[...a].map(x=>atr.map[+x-1]).join(""),[...b].map(x=>atr.map[+x-1]).join(""),d]);
   const edges=[...L,...p.edges,...mid,[from,to,j===1789?2:3],...mapped,...R];
   assert.equal(edges.reduce((a,[,,d])=>a+d,0)+6*C+35*K,858);
   const z=solve(root,K,0),v=z.status+":"+(z.reason||"forest");
   status.set(key,v);
   if(z.status==="covered")console.log("FOUND "+makePath(edges,z.rings,z.rotor));
  }
 }
}
const limit=0;
function order(a,b){return a.D-b.D||a.u-b.u;}
for(const p of core){
 // A mixed cycle in the two-core ledger could use only excess three.
 if((p.D===3&&p.u%2===0)||(p.D===4&&p.u%2===1)){
  const a=p.tail.slice(2,6)+p.tail[1]+p.tail[0]+p.tail[6];
  if(a===p.start||target(p.tail,1789)===p.start)mix.push(p);
 }
 for(const q of core){
  if(order(p,q)>0||p.u+q.u>23||p.D+q.D+2*((23-p.u-q.u)%2)>8)continue;
  if(p.D+q.D===7&&(p.u+q.u)%2===1){
   const at=relabel(q,target(p.tail,1789));
   if(pop(p.mask&at.b)===1)body(p,q,{b:0n,end:p.tail,u:0,m:0,p:[]},1789,at,0,1);
  }
 }
}
const candidates=[...core,...ext], inv=new Map();
function query(m,s){
 let v=inv.get(s);
 if(!v){
  v=Array(labels.length);
  for(let i=0;i<labels.length;i++){
   const c=canon([...labels[i]].map(x=>s[+x-1]).join(""));
   v[labelid.get(c)]=bit[i];
  }
  inv.set(s,v);
 }
 let b=0n;
 for(const c of read(m))b|=v[c];
 return b;
}
let done=0;
for(const p of candidates){
 const H=8-p.D-p.X-3, rem=23-p.u;
 if(H<0||rem<0)continue;
 const bridge=wings(p.tail,p.mask,rem,H);
 const opts=[];
 for(const q of candidates){
  const X=p.X+q.X, cap=8-p.D-q.D-X;
  if(X>1||p.u+q.u>23||cap<2*((23-p.u-q.u)%2)||order(p,q)>0)continue;
  opts.push([q,X,cap]);
 }
 for(const tr of bridge){
  const ok=opts.filter(([q,X,cap])=>tr.u+q.u<=rem&&tr.m+2*((rem-tr.u-q.u)%2)<=cap);
  if(!ok.length)continue;
  const M=p.mask|tr.b;
  for(let j=0;j<8;j++){
   const dest=target(tr.end,j),B=ok.length>8?query(M,dest):0n;
   for(const [q,X,cap] of ok){
    if(q.start===base&&B&q.mask)continue;
    const at=relabel(q,dest);
    if(M&at.b)continue;
    body(p,q,tr,j,at,cap-tr.m,X);
   }
  }
 }
 if(++done%10===0)console.error("advanced",done,"profiles",status.size);
}
const summary=new Map();
for(const v of status.values())tally(summary,v);
console.log(JSON.stringify({cores:core.length,extensions:ext.length,mixedRaw:mix.length,paths:Object.fromEntries(wstats),masks:status.size,status:Object.fromEntries(summary)}));
if(process.env.HARUHI_PROFILES)fs.writeFileSync(process.env.HARUHI_PROFILES,[...status].map(([k,v])=>k+" "+v).join("\n")+"\n");
