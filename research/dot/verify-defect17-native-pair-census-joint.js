"use strict";
const fs=require("node:fs"),assert=require("node:assert/strict"),pack=require("./verify-defect17-one-link-packing.js"),screen=require("./screen-defect17-complements.js");
const joint=require("./verify-defect17-joint-proven-support.js");
const old=require("./defect17-ordinary-triple-repairs.json"),oldClaims=require("./verify-defect17-ordinary-triple-repairs.js").claims(old);
const prev=require("./defect17-ordinary-triple-deeper.json"),deep=require("./verify-defect17-ordinary-triple-deeper.js").validate(prev);
const [d,r]=process.argv.slice(2);assert.ok(d&&r);
const proof=require("./defect17-native-full-load-pairs.json");
const packed=proof.pairs.map((ids,i)=>{
 const t=proof.chosen[i],role=ids.map(id=>t.role.find(x=>x.id===id));
 assert.ok(role.every(Boolean));return {ids,role};
});
const q=joint.prepare(d,r);
const {scope,overlay,joint:J,g1,g2,g3}=q;
for(const p of old.plans)for(const {id,cap}of p.groups[0].role){
 if(id in J.caps)assert.equal(J.caps[id],cap);else J.caps[id]=cap;
}
J.neg.push(...oldClaims.fresh);
J.demands=[...(J.demands??[]),...oldClaims.repairs,...deep[2]];
J.demands3=[...J.demands3,...deep[3]];
const screenIt=X=>pack.mixedShortfallOnly(scope,g1,g2,g3,joint.triples,X,overlay,screen);
assert.deepEqual(proof.census.before,prev.after);
const extra={...J,caps:{...J.caps},neg:J.neg.slice()};
const key=a=>a.slice().sort((x,y)=>x-y).join(",");
const have=new Set(J.neg.map(key));
for(const p of packed){
 assert.ok(!have.has(key(p.ids)));have.add(key(p.ids));
 for(const {id,cap}of p.role){
  if(id in extra.caps)assert.equal(cap,extra.caps[id]);else extra.caps[id]=cap;
  assert.equal(cap,scope.P[id>>6][id&63]);
 }
 extra.neg.push(p.ids);
}
const beforeRepair=screenIt(extra);assert.deepEqual(beforeRepair,proof.census.after);
const repair=require("./defect17-native-pair-repairs.json");
const proved2=repair.neg;
assert.ok(proved2.every(ids=>proof.pairs.some(p=>key(ids)===key(p))));
const fresh=require("./defect17-ranked-new-pairs.json");
const final={...extra,demands:[...extra.demands,...proved2],neg:extra.neg.slice(),caps:{...extra.caps}};
for(const p of fresh.chosen){
 if(!fresh.neg.some(ids=>key(ids)===key(p.ids)))continue;
 const k=key(p.ids);assert.ok(!have.has(k));have.add(k);
 final.neg.push(p.ids);
 for(const {id,cap} of p.role){
  assert.equal(cap,scope.P[id>>6][id&63]);
  if(id in final.caps)assert.equal(final.caps[id],cap);else final.caps[id]=cap;
 }
}
const after=screenIt(final);
assert.ok(after.profiles.every((v,i)=>v<=beforeRepair.profiles[i]));
assert.deepEqual({before:beforeRepair,after},fresh.census);
console.log(JSON.stringify({before:beforeRepair,after,demand1:fresh.neg.length,demand2:proved2.length}));
