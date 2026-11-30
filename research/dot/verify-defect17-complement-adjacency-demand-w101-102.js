"use strict";
const assert=require("node:assert/strict"),fs=require("node:fs"),path=require("node:path"),cp=require("node:child_process"),crypto=require("node:crypto");
const screen=require("./screen-defect17-complements.js"),one=require("./verify-defect17-one-link-packing.js"),prev=require("./verify-defect17-exact-shortfall.js"),two=require("./verify-defect17-two-link-packing.js"),three=require("./verify-defect17-three-link-packing.js");
const manifest=require("./defect17-complement-adjacency-demand-w101-102.json"),nextDemand=require("./defect17-complement-adjacency-demand-next.json"),oldDemand=require("./defect17-complement-adjacency-demand.json"),lower=require("./defect17-complement-adjacency-lower.json"),adj=require("./defect17-complement-adjacency.json"),prior=require("./defect17-capped-support-expanded.json").support,budget=require("./defect17-shortfall-budget34.json").overlay["4"],tr=require("./defect17-mixed-triple-scopes.json").geometry.neg;
const expected={102:[149,572,950579016],101:[50,189,75346045]};
function prepare(D,P,near,W,cat=two.twoLinkCatalogues(D,P,near)){
 const m=manifest[W];
 const getCap=x=>cat.capAt(x>>6,x&63),get=x=>cat.at(x>>7,(x>>1)&63,getCap(x>>1)-(x&1));
 const ids=[...new Set(m.plans.flatMap(p=>p.parts.flat()))].sort((a,b)=>a-b),idx=new Map(ids.map((a,i)=>[a,i])),types=new Map(),raw=[String(ids.length)];
 for(const x of ids){
  const q=get(x),sz=6*q.R-((x>>1)&63);
  assert.ok(q.rows.length&&sz>0);
  raw.push([x,sz,q.rows.length].join(" "));
  for(const f of q.rows){assert.equal(f.length,sz);raw.push(f.join(" "));}
  types.set(x,{sz,n:q.rows.length});
 }
 const covered=new Set(),demands=[];
 for(const {t,children} of m.parents){
  assert.ok(t.length===3||t.length===4);assert.deepEqual(t,t.slice().sort((x,y)=>y-x));
  assert.equal(t.reduce((z,id)=>z+6*getCap(id)-(id&63),0),216+5*W);
  const distinct=t.flatMap((x,i)=>i&&x===t[i-1]?[]:[i]);
  assert.deepEqual(children.map(c=>c.drop),distinct);
  for(const ch of children){
   const needed=t.map((x,i)=>2*x+Number(i===ch.drop));
   if(ch.empty){assert.ok(needed.some(x=>!get(x).rows.length));continue;}
   assert.ok(!covered.has(ch.index));covered.add(ch.index);
   assert.deepEqual(m.plans[ch.index].parts.flat().sort((x,y)=>x-y),needed.sort((x,y)=>x-y));
  }
  demands.push(t);
 }
 assert.equal(covered.size,m.plans.length);assert.equal(new Set(demands.map(String)).size,expected[W][0]);
 raw.push(String(m.plans.length));
 const w=a=>a.reduce((z,i)=>z*types.get(i).n,1)*(a.length===1?1:5040);
 for(const [i,p] of m.plans.entries()){
  const [a,b]=p.parts,seq=[...a,...b],r=m.rows[i];
  assert.ok(a.length>=1&&a.length<=2&&b.length>=1&&b.length<=2);
  assert.equal(seq.reduce((z,x)=>z+types.get(x).sz,0),210+5*W);
  assert.equal(w(a)+w(b),p.work);assert.equal(r[1],w(a));assert.equal(r[5],w(b));
  assert.equal(r[0],i);assert.equal(r[8],0);
  raw.push([a.length,b.length,...seq.map(x=>idx.get(x))].join(" "));
 }
 assert.equal(m.plans.length,expected[W][1]);assert.equal(m.plans.reduce((z,x)=>z+x.work,0),expected[W][2]);
 const data=raw.join("\n")+"\n";
 assert.equal(crypto.createHash("sha256").update(data).digest("hex"),m.digest);
 return {data,demands,getCap};
}
function replay(D,P,near,binary,input,W,cat){
 const m=manifest[W],p=prepare(D,P,near,W,cat);fs.writeFileSync(input,p.data);
 for(const mode of ["bits","literal"]){
  const q=cp.spawnSync(path.resolve(binary),[path.resolve(input),"0",String(expected[W][1]),mode],{encoding:"utf8"});
  if(q.error)throw q.error;assert.equal(q.status,0,q.stderr);
  assert.equal(q.stdout.trim(),m.rows.map(r=>r.join(" ")).join("\n"));
 }
 return p;
}
function census(scope,demands,getCap,g1,g2,g3){
 const sort=p=>p.parts.flat().sort((x,y)=>y-x);
 const neg=[...prior.neg,...[102,101,100,99,98,97,96].flatMap(w=>adj[w].plans.map(sort)),...lower.plans.map(sort)],caps={...prior.caps};
 assert.equal(new Set(neg.map(String)).size,783);
 demands=[...oldDemand.parents.map(p=>p.t),...nextDemand.parents.map(p=>p.t),...demands];assert.equal(new Set(demands.map(String)).size,339);
 const old=[scope.cap[0],g1.R,g2.R,g3.R];
 for(const id of new Set([...neg,...demands].flat())){
  const cap=getCap(id),x=old[id>>6]?.[id&63];
  if(Number.isFinite(x))assert.equal(x,cap);
  if(id in caps)assert.equal(caps[id],cap);else caps[id]=cap;
 }
 const overlay=JSON.parse(JSON.stringify(scope.combined));
 for(const [s,h,old,newR] of budget.drops){assert.equal(scope.P[s][h],old);(overlay[s]??={})[h]=newR-h-5*s;}
 const after=one.mixedShortfallOnly(scope,g1,g2,g3,tr,{neg,caps,demands},overlay,screen);
 return {before:nextDemand.census.after,after};
}
if(require.main===module){
 const [dPath,rPath,binary,input,mode]=process.argv.slice(2);
 if(!dPath||!rPath||!binary||!input||mode!==undefined&&mode!=="geometry-only")throw Error("usage: node VERIFY.js capD.txt capD_r.txt binary input.txt [geometry-only]");
 const {D,near,scope}=prev.prepare(dPath,rPath),cat=two.twoLinkCatalogues(D,scope.P,near);
 const p=[102,101].map(W=>replay(D,scope.P,near,binary,input+"-"+W+".txt",W,cat)),demands=p.flatMap(z=>z.demands),getCap=p[0].getCap;
 console.log(JSON.stringify({demands:199,alternatives:761,checks:1025925061}));
 if(mode!=="geometry-only"){
  const g1=one.verifyOneLinkPacking(D,scope.P,near),g2=two.verifyTwoLinkPacking(D,scope.P,near),g3=three.verifyThreeLinkPacking(D,scope.P,near),q=census(scope,demands,getCap,g1,g2,g3);
  assert.deepEqual(q,manifest.census);
  console.log(JSON.stringify(q));
 }
}
module.exports={prepare,replay,census};
