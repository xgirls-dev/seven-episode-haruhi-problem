"use strict";
const assert=require("node:assert/strict"),fs=require("node:fs"),path=require("node:path"),cp=require("node:child_process"),crypto=require("node:crypto");
const screen=require("./screen-defect17-complements.js"),one=require("./verify-defect17-one-link-packing.js"),prev=require("./verify-defect17-exact-shortfall.js"),two=require("./verify-defect17-two-link-packing.js"),three=require("./verify-defect17-three-link-packing.js");
const m=require("./defect17-complement-adjacency-lower.json"),adj=require("./defect17-complement-adjacency.json"),dem=require("./defect17-complement-adjacency-demand.json"),prior=require("./defect17-capped-support-expanded.json").support,budget=require("./defect17-shortfall-budget34.json").overlay["4"],tr=require("./defect17-mixed-triple-scopes.json").geometry.neg;
function prepare(D,P,near){
 const cat=two.twoLinkCatalogues(D,P,near),ids=[...new Set(m.plans.flatMap(p=>p.parts.flat()))].sort((a,b)=>a-b),idx=new Map(ids.map((a,i)=>[a,i])),types=new Map(),raw=[String(ids.length)];
 for(const id of ids){
  const q=cat.at(id>>6,id&63),sz=6*q.R-(id&63);
  assert.ok(q.rows.length&&sz>0);
  raw.push([id,sz,q.rows.length].join(" "));
  for(const f of q.rows){assert.equal(f.length,sz);raw.push(f.join(" "));}
  types.set(id,{sz,n:q.rows.length});
 }
 const work=a=>a.reduce((z,i)=>z*types.get(i).n,1)*(a.length===2?5040:1);
 assert.equal(m.plans.length,215);assert.equal(m.rows.length,m.plans.length);raw.push(String(m.plans.length));
 for(const [i,{W,parts:[a,b]}]of m.plans.entries()){
  const ids=[...a,...b],r=m.rows[i];
  assert.ok(W>=91&&W<=95&&a.length>=1&&a.length<=2&&b.length>=1&&b.length<=2&&ids.length>=3);
  assert.equal(ids.reduce((n,x)=>n+types.get(x).sz,0),210+5*W);
  assert.equal(r.length,11);assert.equal(r[0],i);assert.equal(r[1],work(a));assert.equal(r[5],work(b));assert.equal(r[10],0);
  raw.push([a.length,b.length,...ids.map(i=>idx.get(i))].join(" "));
 }
 assert.equal(m.rows.reduce((z,r)=>z+r[1]+r[5],0),281436864);
 assert.equal(m.rows.reduce((z,r)=>z+r[9],0),55429920);
 const data=raw.join("\n")+"\n";assert.equal(crypto.createHash("sha256").update(data).digest("hex"),m.digest);
 return data;
}
function replay(D,P,near,binary,input){
 const raw=prepare(D,P,near);fs.writeFileSync(input,raw);
 for(const mode of ["bits","literal"]){
  const q=cp.spawnSync(path.resolve(binary),[path.resolve(input),"0","215",mode],{encoding:"utf8"});
  if(q.error)throw q.error;assert.equal(q.status,0,q.stderr);
  assert.equal(q.stdout.trim(),m.rows.map(r=>r.join(" ")).join("\n"));
 }
}
function census(scope,getCap,g1,g2,g3){
 const neg0=[...prior.neg,...[102,101,100,99,98,97,96].flatMap(w=>adj[w].plans.map(p=>p.parts.flat().sort((x,y)=>y-x)))];
 const neg=[...neg0,...m.plans.map(p=>p.parts.flat().sort((x,y)=>y-x))],demands=dem.parents.map(x=>x.t),caps={...prior.caps};
 assert.equal(new Set(neg.map(String)).size,783);
 const old=[scope.cap[0],g1.R,g2.R,g3.R];
 for(const id of new Set([...neg,...demands].flat())){
  const cap=getCap(id),x=old[id>>6]?.[id&63];
  if(Number.isFinite(x))assert.equal(x,cap);
  if(id in caps)assert.equal(caps[id],cap);else caps[id]=cap;
 }
 const overlay=JSON.parse(JSON.stringify(scope.combined));
 for(const [s,h,old,newR] of budget.drops){assert.equal(scope.P[s][h],old);(overlay[s]??={})[h]=newR-h-5*s;}
 const after=one.mixedShortfallOnly(scope,g1,g2,g3,tr,{neg,caps,demands},overlay,screen);
 return {before:dem.census.after,after};
}
if(require.main===module){
 const [dPath,rPath,binary,input,mode]=process.argv.slice(2);
 if(!dPath||!rPath||!binary||!input||mode!==undefined&&mode!=="geometry-only")throw Error("usage: node VERIFY.js capD.txt capD_r.txt binary input.txt [geometry-only]");
 const {D,near,scope}=prev.prepare(dPath,rPath);replay(D,scope.P,near,binary,input);
 console.log(JSON.stringify({negative:215,checks:281436864,exactAlignments:55429920}));
 if(mode!=="geometry-only"){
  const cat=two.twoLinkCatalogues(D,scope.P,near),get=x=>cat.capAt(x>>6,x&63);
  const g1=one.verifyOneLinkPacking(D,scope.P,near),g2=two.verifyTwoLinkPacking(D,scope.P,near),g3=three.verifyThreeLinkPacking(D,scope.P,near),q=census(scope,get,g1,g2,g3);
  assert.deepEqual(q,m.census);
  console.log(JSON.stringify(q));
 }
}
module.exports={prepare,replay,census};
