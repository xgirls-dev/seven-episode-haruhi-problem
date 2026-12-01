"use strict";
const assert=require("node:assert/strict"),fs=require("node:fs"),path=require("node:path"),cp=require("node:child_process");
const prev=require("./verify-defect17-exact-shortfall.js"),adj=require("./verify-defect17-complement-adjacency.js"),two=require("./verify-defect17-two-link-packing.js");
const manifest=require("./defect17-complement-adjacency.json");
const [d,r,bin,scratch]=process.argv.slice(2);
if(!d||!r||!bin||!scratch)throw Error("Use: node VERIFY.js capD.txt capD_r.txt BINARY EMPTY_SCRATCH_DIR");
fs.mkdirSync(scratch,{recursive:true});
const {D,near,scope}=prev.prepare(d,r),cat=two.twoLinkCatalogues(D,scope.P,near);
const engine=path.resolve(bin);
let total=0,excluded=0,oldHits=0;
for(const W of [96,97]){
 const input=path.join(scratch,"signed-adj-W"+W+".txt");
 const {data}=adj.catalogue(D,scope.P,near,W,cat);fs.writeFileSync(input,data);
 const old=manifest[W].rows.filter(r=>r[8]>0);
 for(const expected of old){
  const i=expected[0],modes=[];
  for(const mode of ["bits","literal"]){
   const x=cp.spawnSync(engine,[input,i,i+1,mode],{encoding:"utf8",env:{...process.env,HARUHI_SIGNED_ADJACENCY_SHADOW:"1"}});
   assert.equal(x.status,0,x.stderr);
   const r=x.stdout.trim().split(/\s+/).map(Number);
   assert.ok(r.length===11&&r.every(u=>Number.isSafeInteger(u)&&u>=0));
   assert.deepEqual(r.slice(0,9),expected);
   assert.ok(r[10]<=r[8]);
   modes.push(r);
  }
  assert.deepEqual(...modes);
  console.log(W,i,expected[8],modes[0][10],modes[0][9]);
  oldHits+=expected[8];
  total++;if(modes[0][10]===0)excluded++;
 }
}
assert.deepEqual({total,excluded,oldHits},{total:14,excluded:14,oldHits:33});
console.log(JSON.stringify({total,excluded,oldHits,note:"all were already resolved by exact class matching in the public certificates"}));
