"use strict";
const {pathFrom,corridorCatalogue}=require("./verify-u20-ring.js");
const fs=require("node:fs"),assert=require("node:assert/strict");
const rows=fs.readFileSync(process.argv[2],"utf8").trimEnd().split("\n");
const z=rows.map(x=>x.split(" ")).filter(([,m])=>+m<=5).map(([u,m,w])=>[+u,+m,w]);

const {to}=corridorCatalogue(),base="1234567";
function after(s,k){const a=to[k].map(i=>s[i]).join("");return a+[...base].find(x=>!a.includes(x))}
const caches=z.map(()=>new Map());
function raw(j,start){
 const c=caches[j];if(c.has(start))return c.get(start);
 const t=pathFrom([[-1,z[j][2]]],start);
 c.set(start,t);return t;
}
const checked=[0,0],hist=[{},{}];
for(let i=0;i<z.length;i++)for(let j=0;j<z.length;j++){
 const [u,m]=z[i],[v,n]=z[j];if(u+v>21||m+n>5)continue;
 const P=raw(i,base),seen=new Set(P.ids);
 for(let k=0;k<2;k++){
  
  const R=raw(j,after(P.tail,1788+k));
  const overlap=R.ids.filter(a=>seen.has(a)).length-+(k===0);
  checked[k]++;hist[k][overlap]=(hist[k][overlap]||0)+1;
  assert.notEqual(overlap,1,{move:k,a:z[i],b:z[j]});
 }
}
console.log(JSON.stringify({pairs:checked,overlapHistograms:hist}));
