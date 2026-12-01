"use strict";
const assert=require("node:assert/strict");
module.exports=()=>{
 const root=require("./defect17-cached-pair-tail.json"),chosen=[],results=[],neg=[];
 assert.deepEqual(root.shards,["defect17-cached-pair-tail-1.json","defect17-cached-pair-tail-2.json","defect17-cached-pair-tail-3.json"]);
 for(const name of root.shards){
  const x=require("./"+name);
  assert.equal(x.chosen.length,123);assert.equal(x.results.length,123);
  chosen.push(...x.chosen);results.push(...x.results);
 }
 const seen=new Set();
 assert.equal(chosen.length,root.trials);
 for(let i=0;i<chosen.length;i++){
  const p=chosen[i],z=results[i].split(" "),key=p.ids.join(",");
  assert.ok(!seen.has(key));seen.add(key);
  assert.equal(p.i,120+i);assert.equal(z.length,8);assert.deepEqual(z.slice(0,3),["CASE",String(p.i),"-1"]);
  assert.ok(z[3]==="0"||z[3]==="1");
  if(z.slice(5).every(v=>v==="-1")){assert.equal(+z[4],5040*p.role[0].n*p.role[1].n);assert.ok(+z[4]>0);neg.push(p.ids);}
 }
 assert.equal(neg.length,root.negative);assert.equal(results.length-neg.length,root.positives);
 return {...root,chosen,results,neg};
};
