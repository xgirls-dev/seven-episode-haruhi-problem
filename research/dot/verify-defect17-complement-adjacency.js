"use strict";
const assert=require("node:assert/strict"),fs=require("node:fs"),path=require("node:path"),cp=require("node:child_process"),crypto=require("node:crypto");
const screen=require("./screen-defect17-complements.js"),one=require("./verify-defect17-one-link-packing.js"),prev=require("./verify-defect17-exact-shortfall.js"),two=require("./verify-defect17-two-link-packing.js"),three=require("./verify-defect17-three-link-packing.js");
const manifest=require("./defect17-complement-adjacency.json"),prior=require("./defect17-capped-support-expanded.json").support,budget=require("./defect17-shortfall-budget34.json").overlay["4"],tr=require("./defect17-mixed-triple-scopes.json").geometry.neg;
const contains=(p,q)=>{const a=p.slice();for(const x of q){const i=a.indexOf(x);if(i<0)return false;a.splice(i,1);}return true;};
const weights=[102,101,100,99,98,97,96],expected={102:[96,176186108],101:[62,190621061],100:[100,198226893],99:[51,83782200],98:[58,86263563],97:[65,130276539],96:[38,43400989]};
function catalogue(D,P,near,W,cat=two.twoLinkCatalogues(D,P,near)){
 const m=manifest[W];
 const ids=[...new Set(m.plans.flatMap(p=>p.parts.flat()))].sort((a,b)=>a-b),idx=new Map(ids.map((a,i)=>[a,i])),types=new Map(),raw=[String(ids.length)],caps={...prior.caps};
 for(const id of ids){
  const q=cat.at(id>>6,id&63),sz=6*q.R-(id&63);
  assert.ok(q.rows.length&&sz>0);
  if(id in caps)assert.equal(caps[id],q.R);else caps[id]=q.R;
  raw.push([id,sz,q.rows.length].join(" "));
  for(const f of q.rows){assert.equal(f.length,sz);raw.push(f.join(" "));}
  types.set(id,{sz,n:q.rows.length});
 }
 raw.push(String(m.plans.length));
 const neg=[],keys=new Set();
 for(const [a,b] of m.plans.map(p=>p.parts)){
  const ids=[...a,...b],rev=ids.slice().sort((x,y)=>y-x);
  assert.ok(a.length>=1&&a.length<=2&&b.length>=1&&b.length<=2&&(ids.length===3||ids.length===4));
  assert.equal(ids.reduce((z,i)=>z+types.get(i).sz,0),210+5*W);
  assert.ok(!keys.has(String(rev))&&!prior.neg.some(q=>contains(rev,q)));keys.add(String(rev));neg.push(rev);
  raw.push([a.length,b.length,...ids.map(i=>idx.get(i))].join(" "));
 }
 assert.equal(neg.length,expected[W][0]);if(W===102)assert.equal(neg.filter(p=>p.length===3).length,37);
 const data=raw.join("\n")+"\n";
 assert.equal(crypto.createHash("sha256").update(data).digest("hex"),m.sha256);
 return {data,support:{neg:[...prior.neg,...neg],caps},types};
}
function replay(D,P,near,binary,residual,input,W,cat){
 const m=manifest[W],{data,support,types}=catalogue(D,P,near,W,cat);
 fs.writeFileSync(input,data);
 assert.equal(m.rows.length,m.plans.length);
 for(const mode of ["bits","literal"]){
  const q=cp.spawnSync(path.resolve(binary),[path.resolve(input),"0",String(m.rows.length),mode],{encoding:"utf8"});
  if(q.error)throw q.error;assert.equal(q.status,0,q.stderr);
  assert.equal(q.stdout.trim(),m.rows.map(r=>r.join(" ")).join("\n"));
 }
 const work=a=>a.reduce((z,i)=>z*types.get(i).n,1)*(a.length===2?5040:1);
 assert.ok(m.rows.every((r,i)=>r.length===9&&r[0]===i&&r[1]===work(m.plans[i].parts[0])&&r[5]===work(m.plans[i].parts[1])));
 const extra=m.extra??[],flagged=m.rows.filter(r=>r[8]).map(r=>r[0]);
 assert.deepEqual(extra.map(r=>r[0]),flagged);
 for(const z of extra){
  assert.equal(z.length,11);assert.equal(z[10],0);assert.deepEqual(z.slice(0,9),m.rows[z[0]]);
  for(const mode of ["bits","literal"]){
   const q=cp.spawnSync(path.resolve(residual),[path.resolve(input),String(z[0]),String(z[0]+1),mode],{encoding:"utf8"});
   if(q.error)throw q.error;assert.equal(q.status,0,q.stderr);
   assert.equal(q.stdout.trim(),z.join(" "));
  }
 }
 assert.equal(m.rows.reduce((z,r)=>z+r[1]+r[5],0),expected[W][1]);
 return support;
}
function census(scope,support,g1,g2,g3){
 const existing=[scope.cap[0],g1.R,g2.R,g3.R];
 for(const [id,cap] of Object.entries(support.caps)){const x=existing[id>>6]?.[id&63];if(Number.isFinite(x))assert.equal(x,cap);}
 const o=JSON.parse(JSON.stringify(scope.combined));
 for(const [s,h,was,now] of budget.drops){assert.equal(scope.P[s][h],was);(o[s]??={})[h]=now-h-5*s;}
 const before=one.quickShortfallCensus(scope,g1,g2,g3,tr,prior,o,screen)[3];
 assert.deepEqual(before,budget.data[3]);
 return [before,one.quickShortfallCensus(scope,g1,g2,g3,tr,support,o,screen)[3]];
}
if(require.main===module){
 const [dPath,rPath,binary,residual,input,mode]=process.argv.slice(2);
 const partial=mode?.match(/^geometry-(96|97|98|99|100|101|102)$/);
 if(!dPath||!rPath||!binary||!residual||!input||mode!==undefined&&mode!=="geometry-only"&&!partial)throw Error("usage: node VERIFY.js capD.txt capD_r.txt binary residual output-prefix [geometry-only|geometry-W]");
 const {D,near,scope}=prev.prepare(dPath,rPath),cat=two.twoLinkCatalogues(D,scope.P,near);
 if(partial){const W=+partial[1];
  replay(D,scope.P,near,binary,residual,input+"-"+W+".txt",W,cat);
  console.log(JSON.stringify({weight:W,negative:expected[W][0],checks:expected[W][1]}));return;
 }
 const support=merge(weights.map(W=>replay(D,scope.P,near,binary,residual,input+"-"+W+".txt",W,cat)));
 console.log(JSON.stringify({negative:470,checks:908757353,alignments:166320}));
 if(mode!=="geometry-only"){
  const g1=one.verifyOneLinkPacking(D,scope.P,near),g2=two.verifyTwoLinkPacking(D,scope.P,near),g3=three.verifyThreeLinkPacking(D,scope.P,near);
  const rows=census(scope,support,g1,g2,g3);
  assert.deepEqual(rows,manifest.census);
  console.log(JSON.stringify(rows));
 }
}
function merge(supports){
 const neg=prior.neg.slice(),caps={...prior.caps};
 for(const a of supports){
  neg.push(...a.neg.slice(prior.neg.length));
  for(const [k,v]of Object.entries(a.caps)){if(k in caps)assert.equal(caps[k],v);else caps[k]=v;}
 }
 assert.equal(new Set(neg.map(String)).size,prior.neg.length+470);
 return {neg,caps};
}
module.exports={catalogue,replay,census,merge};
