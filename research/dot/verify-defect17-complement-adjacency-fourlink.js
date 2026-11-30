"use strict";
const assert=require("node:assert/strict"),fs=require("node:fs"),path=require("node:path"),cp=require("node:child_process"),crypto=require("node:crypto");
const one=require("./verify-defect17-one-link-packing.js"),screen=require("./screen-defect17-complements.js"),prev=require("./verify-defect17-exact-shortfall.js"),two=require("./verify-defect17-two-link-packing.js"),three=require("./verify-defect17-three-link-packing.js");
const tr=require("./defect17-mixed-triple-scopes.json").geometry.neg,
 budget=require("./defect17-shortfall-budget34.json").overlay["4"],
 prior=require("./defect17-capped-support-expanded.json").support,
 adj=require("./defect17-complement-adjacency.json"),
 lower=require("./defect17-complement-adjacency-lower.json"),
 w8990=require("./defect17-complement-adjacency-w89-90.json"),
 d=require("./defect17-complement-adjacency-demand.json"),
 d2=require("./defect17-complement-adjacency-demand-next.json"),
 d3=require("./defect17-complement-adjacency-demand-w101-102.json"),
 m=require("./defect17-complement-adjacency-fourlink.json");
function derive(D,near,scope){
 const merged=JSON.parse(JSON.stringify(scope.combined)),P=scope.P.map(r=>r.slice());
 for(const [s,h,o,k]of budget.drops){assert.equal(P[s][h],o);P[s][h]=k;(merged[s]??={})[h]=k-h-5*s;}
 return {cat:two.twoLinkCatalogues(D,P,near),P,merged};
}
function geometry(cat,binary,input){
 const ids=[...new Set(m.sampled.flatMap(p=>p.parts.flat()))].sort((a,b)=>a-b),ix=new Map(ids.map((n,i)=>[n,i])),lines=[String(ids.length)],types=new Map();
 assert.equal(ids.length,63);assert.equal(m.sampled.length,160);
 for(const i of ids){
  const s=i>>6,h=i&63,q=cat.at(s,h),size=6*q.R-h;
  assert.ok(q.rows.length>0&&size>0);
  types.set(i,{n:q.rows.length,size});
  lines.push([i,size,q.rows.length].join(" "));
  for(const f of q.rows){assert.equal(f.length,size);lines.push(f.join(" "));}
 }
 lines.push(String(m.sampled.length));
 for(const [i,{W,parts:[a,b],work}]of m.sampled.entries()){
  const z=[...a,...b],f=q=>q.reduce((r,x)=>r*types.get(x).n,1)*(q.length===2?5040:1),r=m.rows[i];
  assert.ok(a.length>=1&&a.length<=2&&b.length>=1&&b.length<=2);
  assert.ok(W>=89&&W<=102&&z.some(x=>x>>6===4));
  assert.equal(z.reduce((n,x)=>n+types.get(x).size,0),210+5*W);
  assert.equal(work,f(a)+f(b));assert.ok(r.length===11&&r[0]===i&&r[10]===0);
  assert.equal(r[1],f(a));assert.equal(r[5],f(b));
  lines.push([a.length,b.length,...z.map(x=>ix.get(x))].join(" "));
 }
 assert.equal(m.rows.reduce((n,r)=>n+r[1]+r[5],0),22547873);
 assert.equal(m.rows.reduce((n,r)=>n+r[9],0),10080);
 const raw=lines.join("\n")+"\n";assert.equal(crypto.createHash("sha256").update(raw).digest("hex"),m.digest);
 fs.writeFileSync(input,raw);
 for(const mode of ["bits","literal"]){
  const r=cp.spawnSync(path.resolve(binary),[path.resolve(input),"0","160",mode],{encoding:"utf8"});
  if(r.error)throw r.error;assert.equal(r.status,0,r.stderr);
  assert.equal(r.stdout.trim(),m.rows.map(x=>x.join(" ")).join("\n"));
 }
}
function census(scope,{cat,P,merged},...g){
 const num=p=>p.parts.flat().sort((a,b)=>b-a);
 const old=[...prior.neg,...[102,101,100,99,98,97,96].flatMap(W=>adj[W].plans.map(num)),...lower.plans.map(num),...w8990.plans.map(num)];
 const neg=[...old,...m.sampled.map(num)],demands=[...d.parents,...d2.parents,...d3[101].parents,...d3[102].parents].map(x=>x.t);
 assert.equal(new Set(neg.map(String)).size,991);
 const caps={...prior.caps},capRows=[scope.cap[0],...g.map(q=>q.R),P[4]];
 for(const x of new Set([...neg,...demands].flat())){
  const s=x>>6,h=x&63,z=cat.capAt(s,h);
  if(Number.isFinite(capRows[s]?.[h]))assert.equal(z,capRows[s][h]);
  if(x in caps)assert.equal(caps[x],z);else caps[x]=z;
 }
 for(const [x,R]of m.counts)assert.equal(caps[x],R);
 const after=one.mixedShortfallOnly(scope,...g,tr,{neg,caps,demands},merged,screen);
 return {before:w8990.census.after,after};
}
if(require.main===module){
 const [dPath,rPath,binary,input,mode]=process.argv.slice(2);
 if(!dPath||!rPath||!binary||!input||mode!==undefined&&mode!=="geometry-only")throw Error("usage: node VERIFY.js capD.txt capD_r.txt binary input.txt [geometry-only]");
 const {D,near,scope}=prev.prepare(dPath,rPath),g=derive(D,near,scope);
 geometry(g.cat,binary,input);
 console.log(JSON.stringify({negative:160,checks:22547873,exactAlignments:10080}));
 if(mode!=="geometry-only"){
  const q=census(scope,g,one.verifyOneLinkPacking(D,scope.P,near),two.verifyTwoLinkPacking(D,scope.P,near),three.verifyThreeLinkPacking(D,scope.P,near));
  assert.deepEqual(q,m.census);console.log(JSON.stringify(q));
 }
}
module.exports={derive,geometry,census};
