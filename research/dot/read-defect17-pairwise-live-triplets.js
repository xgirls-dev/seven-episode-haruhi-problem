"use strict";
const assert=require("node:assert/strict");
const q=require("./defect17-pairwise-live-triplets.json");
module.exports=()=>{
 const whole=require("./read-defect17-cached-pair-exhaustion.js")(),bank=whole.roles;
 const key=x=>x.slice().sort((a,b)=>a-b).join(",");
 const m=new Map(),save=(p,v)=>{const k=key(p);assert.ok(!m.has(k));m.set(k,v);};
 for(const t of [require("./defect17-ranked-new-pairs.json"),require("./defect17-cached-pair-closure.json"),require("./read-defect17-cached-pair-tail.js")(),whole])
  for(const [i,p]of t.chosen.entries())save(p.ids,t.results[i].split(" ")[5]!=="-1");
 for(const p of require("./defect17-native-full-load-pairs.json").pairs)save(p,false);
 for(let i=0;i<bank.length;i++)for(let j=i;j<bank.length;j++)
  if(bank[i].size+bank[j].size>720)save([bank[i].id,bank[j].id],false);
 assert.equal(m.size,1225);
 assert.deepEqual(q.range,[570,720]);
 const old=new Set(require("./defect17-capped-support-expanded.json").support.neg.map(key)),prior=new Set(q.prior.map(key)),expected=new Set();
 assert.equal(prior.size,3);for(const k of prior)assert.ok(old.has(k));
 const ids=[],results=[],neg=[],roleBank=new Map(bank.map(a=>[a.id,a]));
 let loadCount=0,passes=0;
 for(let i=0;i<bank.length;i++)for(let j=i;j<bank.length;j++)for(let k=j;k<bank.length;k++){
  const A=bank[i],B=bank[j],C=bank[k],load=A.size+B.size+C.size;
  if(load<570||load>720)continue;loadCount++;
  const p=[A.id,B.id,C.id];
  if(!m.get(key([A.id,B.id]))||!m.get(key([A.id,C.id]))||!m.get(key([B.id,C.id])))continue;
  passes++;expected.add(key(p));
 }
 for(const x of prior)assert.ok(expected.delete(x));
 assert.deepEqual([loadCount,passes,expected.size],q.population);
 for(const [i,[a,b,c,s]] of q.tested.entries()){
  const p=[a,b,c],u=p.map(k=>roleBank.get(k)),z=s.split(" ");
  assert.ok(expected.delete(key(p)));assert.equal(z.length,14);assert.deepEqual(z.slice(0,3),["CASE",String(i),"-1"]);
  const order=z.slice(3,6).map(Number);assert.deepEqual(order.slice().sort(),[0,1,2]);
  assert.equal(+z[6],5040*u[order[0]].n*u[order[1]].n);
  assert.equal(+z[8],+z[7]*u[order[2]].n*5040);
  assert.ok(+z[7]>=0&&+z[6]>=+z[7]);
  assert.deepEqual(z.slice(9),Array(5).fill("-1"));
  ids.push({i,ids:p,role:u,load:u.reduce((s,z)=>s+z.size,0)});results.push(s);neg.push(p);
 }
 assert.equal(expected.size,0);
 return {...q,chosen:ids,results,neg};
};
