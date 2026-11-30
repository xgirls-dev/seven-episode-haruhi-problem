"use strict";
const assert=require("node:assert/strict"),fs=require("node:fs"),path=require("node:path"),cp=require("node:child_process"),crypto=require("node:crypto");
const screen=require("./screen-defect17-complements.js"),one=require("./verify-defect17-one-link-packing.js"),prev=require("./verify-defect17-exact-shortfall.js"),prior=require("./defect17-exact-shortfall.json");
const m=require("./defect17-shortfall-budget34.json"),generators={3:require("./verify-residual17-w102-ten-link-two-odd-max3-input.js"),4:require("./verify-defect17-shortfall-max4-input.js")};
const digests={3:"dd0a8420ad405b030c1a3ce694c6f19bd0491213b5709d371e9b69142f83b533",4:"cdc5d233de9f040a747d91e3ce90390acb9cad92a2ce25f5e9270144202c4adf"};
const [dPath,rPath,binary,prefix,mode]=process.argv.slice(2);
if(!dPath||!rPath||!binary||!prefix||mode!==undefined&&mode!=="geometry-only")throw Error("usage: node VERIFY.js capD.txt capD_r.txt binary output-prefix [geometry-only]");
const {D,near,scope}=prev.prepare(dPath,rPath),c0=screen.capRows(D).cap[0],opts={};
for(let h=0;h<=64;h++){assert.ok(c0[h]<=5+2*h);if(h>42)assert.ok(c0[h]<1+2*h);if(h%2)assert.ok(c0[h]<4+2*h);}
let previous=prior.hist[2].cells,oldDrop=prior.drops;
for(const d of [3,4]){
 const input=prefix+"-"+d+".txt",raw=generators[d].generate(D,scope.P,near);
 assert.equal(crypto.createHash("sha256").update(raw).digest("hex"),digests[d]);
 fs.writeFileSync(input,raw);
 const z=m.hist[d];
 for(const mode of ["bits","literal"]){
  const r=cp.spawnSync(path.resolve(binary),[path.resolve(input),String(d),mode],{encoding:"utf8"});
  if(r.error)throw r.error;assert.equal(r.status,0,r.stderr);
  assert.equal(r.stdout.trim(),[z.count,...z.cells,z.hash].join("\n"));
 }
 assert.deepEqual(z.cells.filter(x=>Number(x.split("=")[0].at(-1))<d),previous);previous=z.cells;
 const hist=new Set(z.cells.map(x=>x.split("=")[0])),{P,combined}=scope,newOverlay=JSON.parse(JSON.stringify(combined)),drops=[];
 for(let s=0;s<P.length;s++)for(let h=0;h<P[s].length&&h+6*s<=102;h++){
  const old=P[s][h],B=5*(s+1)+2*h;let r=Math.min(old,B);
  while(r>=B-d&&!hist.has((s+1)+":"+h+":"+(B-r)))r--;
  if(r<old){assert.ok(s>=4);drops.push([s,h,old,r]);(newOverlay[s]??={})[h]=r-h-5*s;}
 }
 const by=new Map(drops.map(r=>[r[0]+":"+r[1],r[3]]));
 assert.ok(oldDrop.every(r=>by.has(r[0]+":"+r[1])&&by.get(r[0]+":"+r[1])<=r[3]));oldDrop=drops;
 assert.deepEqual(drops,m.overlay[d].drops);
 opts[d]=newOverlay;
 console.log(JSON.stringify({budget:d,counts:z.count,tightened:drops.length}));
}
if(mode!=="geometry-only"){
 const g1=one.verifyOneLinkPacking(D,scope.P,near),g2=require("./verify-defect17-two-link-packing.js").verifyTwoLinkPacking(D,scope.P,near),g3=require("./verify-defect17-three-link-packing.js").verifyThreeLinkPacking(D,scope.P,near);
 const triples=require("./defect17-mixed-triple-scopes.json").geometry.neg,support=require("./defect17-capped-support-expanded.json").support;
 for(const d of [3,4]){
  const rows=one.quickShortfallCensus(scope,g1,g2,g3,triples,support,opts[d],screen);
  assert.deepEqual(rows,m.overlay[d].data);
  console.log(JSON.stringify({budget:d,census:rows}));
 }
}
