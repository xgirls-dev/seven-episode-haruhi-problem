"use strict";
const assert=require("node:assert/strict");
module.exports=()=>{
 const {bank,pair,key}=require("./read-defect17-cached-pair-matrix.js")(),m=require("./defect17-triple-bank-sharp.json");
 const raw=require("./defect17-capped-support-expanded.json").support.neg;
 const adj=require("./defect17-complement-adjacency.json");
 const already=new Set([...raw,...[102,101,100,99,98,97,96].flatMap(w=>adj[w].plans.map(p=>p.parts.flat()))].map(key));
 const prior=new Set(m.prior.map(key)),expected=new Set(),nodes=new Map(bank.map(b=>[b.id,b]));
 assert.equal(m.maximum,558);assert.equal(m.witness,127);
 for(let i=0;i<bank.length;i++)for(let j=i;j<bank.length;j++)for(let k=j;k<bank.length;k++){
  const A=bank[i],B=bank[j],C=bank[k],load=A.size+B.size+C.size;
  if(load<=m.maximum||load>=570)continue;
  if(!pair.get(key([A.id,B.id]))||!pair.get(key([A.id,C.id]))||!pair.get(key([B.id,C.id])))continue;
  expected.add(key([A.id,B.id,C.id]));
 }
 assert.equal(expected.size,116);
 for(const k of prior){assert.ok(already.has(k));assert.ok(expected.delete(k));}
 assert.equal(prior.size,5);assert.equal(expected.size,111);
 const chosen=[],results=[],neg=[];let found=0;
 for(const [a,b,c,line]of m.tested){
  const p=[a,b,c],u=p.map(k=>nodes.get(k)),load=u.reduce((s,z)=>s+z.size,0),z=line.split(" "),i=+z[1];
  assert.equal(z.length,14);assert.equal(z[0],"CASE");assert.equal(z[2],"-1");
  const order=z.slice(3,6).map(Number);assert.deepEqual(order.slice().sort(),[0,1,2]);
  if(z[9]==="-1"){
   assert.ok(expected.delete(key(p)));assert.ok(load>m.maximum);
   assert.equal(+z[6],5040*u[order[0]].n*u[order[1]].n);
   assert.equal(+z[8],+z[7]*u[order[2]].n*5040);
   assert.deepEqual(z.slice(9),Array(5).fill("-1"));neg.push(p);
  }else{
   assert.equal(i,m.witness);assert.equal(load,m.maximum);assert.ok(z.slice(9).every(t=>Number.isSafeInteger(+t)&&+t>=0));found++;
  }
  chosen.push({i,ids:p,role:u,load});results.push(line);
 }
 assert.equal(expected.size,0);assert.equal(found,1);
 assert.equal(neg.length,111);assert.equal(chosen.length,112);
 return {...m,chosen,results,neg};
};
