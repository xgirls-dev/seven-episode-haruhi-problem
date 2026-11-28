"use strict";
const {labels,pathFrom,corridorCatalogue}=require("./verify-u22-ring.js");
const fs=require("node:fs"),assert=require("node:assert/strict");
const rows=fs.readFileSync(process.argv[2],"utf8").trimEnd().split("\n");
const z=rows.map(x=>x.split(" ")).filter(([,m])=>+m<=7).map(([u,m,w])=>[+u,+m,w]);

const {to}=corridorCatalogue(),base="1234567";
function after(s,k){const a=to[k].map(i=>s[i]).join("");return a+[...base].find(x=>!a.includes(x))}
const cid=new Map(labels.map((l,i)=>[l,i]));
const canon=s=>{const j=s.indexOf("1");return s.slice(j)+s.slice(0,j);};
const bit=labels.map((_,i)=>1n<<BigInt(i));
const masks=z.map(([, ,w])=>{const p=pathFrom([[-1,w]]);return {...p,mask:p.ids.reduce((b,i)=>b|bit[i],0n)};});
const maps=new Map();
function inverse(s){
 if(maps.has(s))return maps.get(s);
 const a=Array(labels.length);
 for(let i=0;i<labels.length;i++){
  const c=canon([...labels[i]].map(x=>s[+x-1]).join(""));
  a[cid.get(c)]=bit[i];
 }
 maps.set(s,a);return a;
}
const cells=Array.from({length:8},()=>Array.from({length:24},()=>[]));
for(let j=0;j<z.length;j++)cells[z[j][1]][z[j][0]].push(j);
const checked=[0,0],hist=[{},{}],mins=Array.from({length:2},()=>Array(8).fill(255));
function count(x){let n=0;for(;x;x&=x-1n)n++;return n;}
for(let i=0;i<z.length;i++){
 const [u,m,w]=z[i],P=masks[i],merge=cid.get(canon(P.tail));
 for(let k=0;k<2;k++){
  const inv=inverse(after(P.tail,1788+k));
  let query=0n;for(const q of P.ids)if(k||q!==merge)query|=inv[q];
  for(let a=0;a<=7-m;a++)for(let b=0;b<=23-u;b++)for(const j of cells[a][b]){
   const overlap=count(query&masks[j].mask);
   checked[k]++;hist[k][overlap]=(hist[k][overlap]||0)+1;
   mins[k][m+a]=Math.min(mins[k][m+a],overlap);
   if(overlap===1)console.log("hit",k,u+b,m+a,w,z[j][2]);
  }
 }
}
console.log(JSON.stringify({pairs:checked,overlapHistograms:hist,minByLoss:mins}));
