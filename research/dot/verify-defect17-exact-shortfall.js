"use strict";
const assert=require("node:assert/strict"),fs=require("node:fs"),path=require("node:path"),cp=require("node:child_process"),crypto=require("node:crypto");
const screen=require("./screen-defect17-complements.js"),sat=require("./verify-residual17-max-link-kernels.js"),base=require("./verify-residual17-near-max-kernel.js"),overlay=require("./verify-defect17-sequence-cap-overlay.js"),one=require("./verify-defect17-one-link-packing.js"),generator=require("./verify-residual17-w102-ten-link-two-odd-small-input.js");
const m=require("./defect17-exact-shortfall.json");
function prepare(dPath,rPath){
 const D=screen.read(dPath,"7a586e78788179679737c6ffa961eb1e7fb00abb"),RX=screen.read(rPath,"11a13730ed6624e7c5708348976bcbb304bada02");
 const c0=screen.capRows(D).cap[0];
 for(let h=0;h<=63;h++){assert.ok(c0[h]<=5+2*h);if(h>42)assert.ok(c0[h]<3+2*h);if(h%2)assert.ok(c0[h]<4+2*h);}
 const cls=w=>w.slice(w.indexOf("0"))+w.slice(0,w.indexOf("0")),rename=(w,p)=>[...w].map(c=>p[+c]).join("");
 function permutations(p,t,cb){if(!t){cb(p);return;}for(let i=0;i<t.length;i++)permutations(p+t[i],t.slice(0,i)+t.slice(i+1),cb);}
 function successors(a,w){const out=[];permutations(a.slice(w),a.slice(0,w),p=>out.push(p));return out;}
 const near={...base,cls,rename,permutations,successors},scope=one.makeRows(D,RX,screen,near,sat,overlay);
 const raw=generator.generate(D,scope.P,near);
 assert.equal(crypto.createHash("sha256").update(raw).digest("hex"),"d2300b98151dff03c51de4a62bf3bab54f4e20da4cbac30b152e7ab99c747814");
 return {D,near,scope,raw};
}
function replay(scope,raw,binary,input){
 fs.writeFileSync(input,raw);
 for(const delta of [1,2])for(const mode of ["bits","literal"]){
  const r=cp.spawnSync(path.resolve(binary),[path.resolve(input),String(delta),mode],{encoding:"utf8"});
  if(r.error)throw r.error;
  assert.equal(r.status,0,r.stderr);
  const z=m.hist[delta];assert.equal(r.stdout.trim(),[z.count,...z.cells,z.hash].join("\n"));
 }
 const hist=new Set(m.hist[2].cells.map(x=>x.split("=")[0])),{P,combined}=scope,newOverlay=JSON.parse(JSON.stringify(combined)),drops=[];
 for(let s=0;s<P.length;s++)for(let h=0;h<P[s].length&&h+6*s<=102;h++){
  const old=P[s][h],B=5*(s+1)+2*h;let r=Math.min(old,B);
  while(r>=B-2&&!hist.has((s+1)+":"+h+":"+(B-r)))r--;
  if(r<old){assert.ok(s>=4);drops.push([s,h,old,r]);(newOverlay[s]??={})[h]=r-h-5*s;}
 }
 assert.equal(drops.length,189);assert.deepEqual(drops,m.drops);
 return newOverlay;
}
function census(scope,newOverlay,g1,g2,g3){
 const triples=require("./defect17-mixed-triple-scopes.json").geometry.neg,support=require("./defect17-capped-support-expanded.json").support;
 const rows=one.quickShortfallCensus(scope,g1,g2,g3,triples,support,newOverlay,screen);
 assert.deepEqual(rows,m.data);
 return rows;
}
if(require.main===module){
 const [dPath,rPath,binary,input,mode]=process.argv.slice(2);
 if(!dPath||!rPath||!binary||!input||mode!==undefined&&mode!=="geometry-only")throw Error("usage: node VERIFY.js capD.txt capD_r.txt binary input.txt [geometry-only]");
 const {D,near,scope,raw}=prepare(dPath,rPath),newOverlay=replay(scope,raw,binary,input);
 console.log(JSON.stringify({catalogue:65,visits:[164034,1308082],bins:[170,385],tightened:m.drops.length}));
 if(mode!=="geometry-only"){
  const g1=one.verifyOneLinkPacking(D,scope.P,near),g2=require("./verify-defect17-two-link-packing.js").verifyTwoLinkPacking(D,scope.P,near),g3=require("./verify-defect17-three-link-packing.js").verifyThreeLinkPacking(D,scope.P,near);
  console.log(JSON.stringify(census(scope,newOverlay,g1,g2,g3)));
 }
}
module.exports={prepare,replay,census};
