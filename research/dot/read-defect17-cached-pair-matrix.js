"use strict";
const assert=require("node:assert/strict");
const key=x=>x.slice().sort((a,b)=>a-b).join(",");
module.exports=()=>{
 const whole=require("./read-defect17-cached-pair-exhaustion.js")(),bank=whole.roles;
 const pair=new Map(),save=(u,v)=>{const k=key(u);assert.ok(!pair.has(k));pair.set(k,v);};
 for(const t of [require("./defect17-ranked-new-pairs.json"),require("./defect17-cached-pair-closure.json"),require("./read-defect17-cached-pair-tail.js")(),whole])
  for(const [i,p]of t.chosen.entries())save(p.ids,t.results[i].split(" ")[5]!=="-1");
 for(const p of require("./defect17-native-full-load-pairs.json").pairs)save(p,false);
 for(let i=0;i<bank.length;i++)for(let j=i;j<bank.length;j++){
  const a=bank[i],b=bank[j],u=[a.id,b.id],k=key(u);
  if(a.size+b.size>720)save(u,false);
  assert.ok(pair.has(k));
 }
 assert.equal(pair.size,1225);
 return {bank,pair,key};
};
