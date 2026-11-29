"use strict";
const {labels,pathFrom,corridorCatalogue}=require("./verify-u22-ring.js");
const fs=require("node:fs"),a=require("node:assert/strict");
const {to}=corridorCatalogue(),base="1234567";
const bit=labels.map((_,i)=>1n<<BigInt(i)),map=new Map(labels.map((s,i)=>[s,i]));
const mask=x=>x.reduce((b,i)=>b|bit[i],0n);
const cyc=s=>{const k=s.indexOf("1");return s.slice(k)+s.slice(0,k);};
const rev=s=>[...s].reverse().join(""),rev6=s=>rev(s.slice(0,6))+s[6];
const rmap=labels.map(s=>map.get(cyc(rev(s))));
function flip(m){let r=0n;for(let i=0;i<720;i++)if(m&bit[i])r|=bit[rmap[i]];return r;}
function target(s,k){const q=to[k].map(i=>s[i]).join("");return q+[...s].find(x=>!q.includes(x));}
function A(s){return s.slice(2,6)+s[1]+s[0]+s[6];}
const source=fs.readFileSync(process.argv[2],"utf8").trim().split("\n").filter(Boolean);
const neutral=fs.readFileSync(process.argv[3],"utf8").trim().split("\n").map(r=>r.split(" ")).filter(([,l])=>+l===0);
a.equal(neutral.length,3);
const centers=new Set(),bodies=new Set(),mix=new Set(),repeat=new Set(),by={};
function save(u,m,X,h,s,t){
 const k=[u,m,X,h.toString(16),s,t].join(" ");
 bodies.add(k);
}
for(const row of source){
 const [us,ds,hs,r]=row.split(":"),u=+us,delta=+ds,h=BigInt("0x"+hs);
 a(u>=2&&u<=20&&u%2===0&&(delta===3||delta===4));
 const trace=r.split(";").filter(Boolean).map(z=>{const [k,w]=z.split(",");return [+k,w];});
 const p=pathFrom(trace);a.equal(mask(p.ids),h);
 let z=0,m=0,q=0,B=0;
 for(const [k,w] of trace){
  const d=Array.from(w,c=>5-Number(c)).reduce((x,y)=>x+y,0);
  z+=d;m+=5+2*d-w.length;q+=+(k===1788);B+=+(k===1789);
 }
 a.equal(z,u);a.equal(m-4*q-5*B,delta);a.equal(p.ids.length,p.edges.length+1-q);
 const id=[u,delta,h.toString(16),p.tail].join(":");
 if(centers.has(id))continue;centers.add(id);by[u+":"+delta]=(by[u+":"+delta]||0)+1;
 save(u,4-delta,0,h,base,p.tail);
 if(delta!==3)continue;
 if(A(p.tail)===base||target(p.tail,1789)===base)mix.add(id);
 for(const [us,,w] of neutral){
  if(u+ +us>24)continue;
  for(const left of [false,true]){
    const ready=left?rev6(base):p.tail, revH=left?flip(h):h;
    const r=pathFrom([[-1,w]],target(ready,1789)),b=mask(r.ids),x=b&revH;
    if(!x||(x&(x-1n)))continue;
    const m=left?h|flip(b):h|b,ss=left?rev6(r.tail):base,tt=left?p.tail:r.tail;
    const key=[u+ +us,0,1,m.toString(16),ss,tt].join(" ");
    repeat.add(key);bodies.add(key);
  }
 }
}
for(const b of bodies)console.log(b);
console.error(JSON.stringify({raw:source.length,centers:centers.size,by,bodies:bodies.size,mixed:[...mix],repeat:[...repeat]}));
