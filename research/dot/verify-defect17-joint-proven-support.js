"use strict";
const assert=require("node:assert/strict");
const prev=require("./verify-defect17-exact-shortfall.js"),screen=require("./screen-defect17-complements.js"),adj=require("./verify-defect17-complement-adjacency.js");
const one=require("./verify-defect17-one-link-packing.js"),two=require("./verify-defect17-two-link-packing.js"),three=require("./verify-defect17-three-link-packing.js");
const adjManifest=require("./defect17-complement-adjacency.json");
const s6=require("./defect17-shortfall-budget6.json"),s7=require("./defect17-priority-shortfall7-and-repairs.json"),s8=require("./defect17-priority-shortfall8-and-repairs.json"),s9=require("./defect17-priority-shortfall9.json");
const old=require("./defect17-capped-support-expanded.json").support,triples=require("./defect17-mixed-triple-scopes.json").geometry.neg;
function prepare(d,r){
 const {D,scope,near}=prev.prepare(d,r),overlay=JSON.parse(JSON.stringify(scope.combined));
 for(const [s,h,was,now] of [...s6.drops,...s7.rowDrops,...s8.budget8Drops,...s9.drops]){
  const prior=overlay[s]?.[h]===undefined?scope.P[s][h]:overlay[s][h]+h+5*s;
  assert.ok(prior===was||scope.P[s][h]===was);(overlay[s]??={})[h]=now-h-5*s;
 }
 const supports=JSON.parse(JSON.stringify(old));
 const baseCaps=supports.caps;
 for(const h of [23,24,26]){
  assert.equal(scope.P[0][h],scope.cap[0][h]);
  if(h in baseCaps)assert.equal(baseCaps[h],scope.cap[0][h]);else baseCaps[h]=scope.cap[0][h];
 }
 supports.demands3=s7.repairs.filter(x=>x.startsWith("MIN ")&&x.endsWith(" -1")).map(x=>x.split(" ").slice(1,3).map(Number));
 supports.demands4=s8.demands4;
 const cat=two.twoLinkCatalogues(D,scope.P,near),leaves=[];
 for(const W of [102,101,100,99,98,97,96]){
  const m=adjManifest[W],indices=[];
  assert.equal(m.plans.length,m.rows.length);
  for(let i=0;i<m.rows.length;i++){
   const row=m.rows[i];assert.equal(row.length,9);assert.equal(row[0],i);
   if(row[8])indices.push(i);
  }
  assert.deepEqual((m.extra??[]).map(row=>row[0]),indices);
  for(const row of m.extra??[]){assert.equal(row.length,11);assert.equal(row[10],0);assert.deepEqual(row.slice(0,9),m.rows[row[0]]);}
  leaves.push(adj.catalogue(D,scope.P,near,W,cat).support);
 }
 const rolled=adj.merge(leaves);
 const joint={...supports,neg:rolled.neg,caps:{...baseCaps}};
 for(const [k,v] of Object.entries(rolled.caps)){if(k in joint.caps)assert.equal(joint.caps[k],v);else joint.caps[k]=v;}
 assert.equal(joint.neg.length,old.neg.length+470);
 const [g1,g2,g3]=[one.verifyOneLinkPacking,two.verifyTwoLinkPacking,three.verifyThreeLinkPacking].map(f=>f(D,scope.P,near));
 for(const [k,v] of Object.entries(joint.caps)){
  const s=(+k)>>6,h=(+k)&63,c=[scope.cap[0],g1.R,g2.R,g3.R][s]?.[h];
  if(Number.isFinite(c))assert.equal(c,v);
 }
 return {D,scope,near,overlay,supports,joint,cat,g1,g2,g3};
}
function census(d,r,custom){
 const x=prepare(d,r);
 const {scope,overlay,supports,joint,g1,g2,g3}=x;
 const before=one.mixedShortfallOnly(scope,g1,g2,g3,triples,supports,overlay,screen);
 assert.deepEqual(before,s9.after);
 const both=one.mixedShortfallOnly(scope,g1,g2,g3,triples,joint,overlay,custom?.(x)??screen);
 assert.ok(both.profiles.every((q,i)=>q<=before.profiles[i]));
 return {before,both};
}
if(require.main===module){
 const [d,r]=process.argv.slice(2);assert.ok(d&&r);
 const got=census(d,r);
 console.log(JSON.stringify(got));
}
module.exports={prepare,census,triples};
