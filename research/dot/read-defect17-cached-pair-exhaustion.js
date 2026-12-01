"use strict";
const assert=require("node:assert/strict"),q=require("./defect17-cached-pair-exhaustion.json");
const key=x=>x.slice().sort((a,b)=>a-b).join(",");
module.exports=()=>{
 const checked=new Set();
 for(const f of ["defect17-ranked-new-pairs.json","defect17-cached-pair-closure.json"])
  for(const p of require("./"+f).chosen)checked.add(key(p.ids));
 for(const p of require("./read-defect17-cached-pair-tail.js")().chosen)checked.add(key(p.ids));
 for(const p of require("./defect17-native-full-load-pairs.json").pairs)checked.add(key(p));
 assert.equal(checked.size,q.prior);
 const ids=q.roles.map(x=>x.id),r=new Map(q.roles.map(x=>[x.id,x]));
 assert.deepEqual(ids,[...new Set(ids)].sort((a,b)=>a-b));assert.equal(ids.length,49);
 const expect=[];let over=0,prior=0;
 for(let i=0;i<ids.length;i++)for(let j=i;j<ids.length;j++){
  const a=ids[i],b=ids[j],z=key([a,b]);
  if(checked.has(z)){prior++;continue;}
  if(r.get(a).size+r.get(b).size>720){over++;continue;}
  expect.push([a,b]);
 }
 assert.equal(over,q.capacity);assert.equal(prior,q.prior);
 assert.deepEqual(q.tested.map(x=>x.slice(0,2)),expect);
 const chosen=[],results=[],neg=[];
 for(const [i,[a,b,s]] of q.tested.entries()){
  const role=[r.get(a),r.get(b)],z=s.split(" ");
  assert.deepEqual(z.slice(0,3),["CASE",String(i),"-1"]);
  assert.ok(z[3]==="0"||z[3]==="1");
  if(z.slice(5).every(x=>x==="-1")){assert.equal(+z[4],5040*role[0].n*role[1].n);assert.ok(+z[4]>0);neg.push([a,b]);}
  chosen.push({i,ids:[a,b],role,rank:[0,0,0,role[0].size+role[1].size]});results.push(s);
 }
 assert.equal(neg.length,q.negative);assert.equal(results.length-neg.length,q.positive);
 return {...q,chosen,results,neg};
};
