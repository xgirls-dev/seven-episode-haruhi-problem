"use strict";
const assert=require("node:assert/strict");
const screen=require("./screen-defect17-complements.js"),one=require("./verify-defect17-one-link-packing.js"),prev=require("./verify-defect17-exact-shortfall.js"),two=require("./verify-defect17-two-link-packing.js"),three=require("./verify-defect17-three-link-packing.js");
const prior=require("./defect17-capped-support-expanded.json").support,adj=require("./defect17-complement-adjacency.json"),lower=require("./defect17-complement-adjacency-lower.json"),triples=require("./defect17-mixed-triple-scopes.json").geometry.neg;
const summary=require("./defect17-complement-adjacency-coverage.json");
const encode=(W,types)=>W+"|"+types.slice().sort((a,b)=>b-a).join(",");
function declarations(){
 const exact=new Map();
 function add(W,p){
  const key=encode(W,p.parts.flat());assert.ok(!exact.has(key));exact.set(key,p.count);
 }
 for(let w=96;w<=102;w++)for(const p of adj[w].plans)add(w,p);
 for(const p of lower.plans)add(p.W,p);
 assert.equal(exact.size,685);return exact;
}
function contains(left,right){
 const a=left.slice();for(const x of right){const i=a.indexOf(x);if(i<0)return false;a.splice(i,1);}return true;
}
function coverage(observed){
 const exact=declarations(),buckets=[];
 for(let W=91;W<=102;W++)buckets.push({weight:W,profiles:0,prior:0,adjacency:0,priorMultiplicity:0,adjacencyMultiplicity:0});
 for(const [key,count]of observed.entries()){
  const [w,raw]=key.split("|"),W=+w,types=raw.split(",").map(Number),b=buckets[W-91];
  assert.ok(b);b.profiles++;
  if(prior.neg.some(q=>contains(types,q))){
   assert.ok(!exact.has(key));
   b.prior++;b.priorMultiplicity+=count;
  }else{
   assert.equal(exact.get(key),count,"missing or changed adjacency scope "+key);exact.delete(key);
   b.adjacency++;b.adjacencyMultiplicity+=count;
  }
 }
 assert.equal(exact.size,0);assert.equal(observed.size,950);
 return buckets;
}
function trace(scope,g1,g2,g3){
 const caps=[scope.cap[0],g1.R,g2.R,g3.R],bounds=[36,28,21,20],observed=new Map();
 function observe(pieces,W){
  if(W<91||pieces.length<2||pieces.length>4||pieces.some(p=>p[0]<0||p[0]>3||p[3]))return;
  const types=[];
  for(const [s,w,v]of pieces){
   const h=w-6*s;
   if(h<0||h>bounds[s]||v!==caps[s]?.[h]-h-5*s)return;
   types.push(64*s+h);
  }
  const key=encode(W,types);observed.set(key,(observed.get(key)??0)+1);
 }
 const q=one.traceCapTightOrdinary(scope,g1,g2,g3,triples,screen,observe);
 assert.deepEqual(q.left,[304267,472440,212811,16332]);
 assert.deepEqual(q.high,[263617,417498,195215,16332]);
 const rows=coverage(observed);assert.deepEqual(rows,summary);
 return rows;
}
if(require.main===module){
 const [d,r]=process.argv.slice(2);if(!d||!r)throw Error("usage: node VERIFY.js capD.txt capD_r.txt");
 const {D,near,scope}=prev.prepare(d,r),g1=one.verifyOneLinkPacking(D,scope.P,near),g2=two.verifyTwoLinkPacking(D,scope.P,near),g3=three.verifyThreeLinkPacking(D,scope.P,near);
 console.log(JSON.stringify(trace(scope,g1,g2,g3)));
}
module.exports={trace,coverage};
