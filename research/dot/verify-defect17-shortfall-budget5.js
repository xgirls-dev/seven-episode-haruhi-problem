"use strict";
const assert=require("node:assert/strict"),fs=require("node:fs"),crypto=require("node:crypto"),cp=require("node:child_process"),path=require("node:path");
const screen=require("./screen-defect17-complements.js"),prev=require("./verify-defect17-exact-shortfall.js");
const input=require("./verify-defect17-shortfall-max5-input.js"),prior=require("./defect17-shortfall-budget34.json");
const m=require("./defect17-shortfall-budget5.json");
const [dPath,rPath,binary,grid,mode,bitsReport,literalReport]=process.argv.slice(2);
assert.ok(dPath&&rPath&&binary&&grid);
assert.ok(!mode||["geometry-only","reports-only","mixed"].includes(mode));
const {D,near,scope}=prev.prepare(dPath,rPath),c0=screen.capRows(D).cap[0];
for(let h=0;h<=65;h++){
 assert.ok(c0[h]<=5+2*h);
 if(h>42)assert.ok(c0[h]<2*h);
 if(h%2)assert.ok(c0[h]<4+2*h);
}
const typed=input.generate(D,scope.P,near),sha=crypto.createHash("sha256").update(typed).digest("hex");
assert.equal(sha,"e5983b4cf9975e04378f7c02ff0a5ddff5a51586d05462586ea67ca1dcba2db4");
assert.equal(sha,m.input);
if(fs.existsSync(grid))assert.equal(fs.readFileSync(grid,"utf8"),typed);else fs.writeFileSync(grid,typed);
for(const owner of ["bits","literal"]){
 let x;
 if(mode==="reports-only"){
  const p=owner==="bits"?bitsReport:literalReport;assert.ok(p);
  x=fs.readFileSync(p,"utf8");
 }else{
  const r=cp.spawnSync(path.resolve(binary),[path.resolve(grid),"5",owner],{encoding:"utf8",maxBuffer:1<<20});
  if(r.error)throw r.error;assert.equal(r.status,0,r.stdout+"\n"+r.stderr);x=r.stdout;
 }
 assert.deepEqual(x.trimEnd().split("\n"),m.histogram);
}
const raw=m.histogram,[visits,bins]=raw[0].split(" ").map(Number),cells=raw.slice(1,-1),keys=new Set();
assert.deepEqual([visits,bins],[258336122,1380]);assert.equal(bins,cells.length);
let hash=2166136261;
for(const c of cells.join("\n"))hash=Math.imul((hash^c.charCodeAt(0))>>>0,16777619)>>>0;
assert.equal(hash.toString(16),raw.at(-1));
let visitSum=1,n5=0;
for(const cell of cells){
 const r=cell.match(/^(\d+):(\d+):(\d+)=(\d+)$/);assert.ok(r);
 const [n,h,d,v]=r.slice(1).map(Number),k=r.slice(1,4).join(":");
 assert.ok([n,h,d,v].every(Number.isSafeInteger)&&n>0&&h+6*(n-1)<=102&&d<=5&&v>0&&!keys.has(k));
 keys.add(k);visitSum+=v;n5+=Number(d===5);
}
assert.equal(visitSum,visits);assert.equal(n5,379);
assert.deepEqual(cells.filter(x=>+x.split("=")[0].split(":").at(-1)<=4),prior.hist["4"].cells);
const deep=x=>JSON.parse(JSON.stringify(x)),before=deep(scope.combined),after=deep(scope.combined),drops=[];
for(const [s,h,a,b]of prior.overlay["4"].drops){assert.equal(a,scope.P[s][h]);(before[s]??={})[h]=b-h-5*s;}
for(let s=0;s<scope.P.length;s++)for(let h=0;h<scope.P[s].length&&h+6*s<=102;h++){
 const old=scope.P[s][h],B=5*(s+1)+2*h;
 let r=Math.min(old,B);
 while(r>=B-5&&!keys.has((s+1)+":"+h+":"+(B-r)))r--;
 if(r<old){assert.ok(s>=4);drops.push([s,h,old,r]);(after[s]??={})[h]=r-h-5*s;}
}
assert.deepEqual(drops,m.drops);
assert.deepEqual([prior.overlay["4"].drops.length,drops.length],[267,287]);
if(mode==="geometry-only"){console.log(JSON.stringify({visits,bins,n5,drops:drops.length}));process.exit(0);}
const scalar=o=>{const r=screen.census(scope.table,o);return {counts:r.left,high:r.high};};
assert.deepEqual(scalar(before),m.before);assert.deepEqual(scalar(after),m.after);
console.log(JSON.stringify({visits,bins,n5,drops:drops.length,scalarBefore:m.before,scalarAfter:m.after}));
if(mode==="mixed"){
 const one=require("./verify-defect17-one-link-packing.js"),two=require("./verify-defect17-two-link-packing.js"),three=require("./verify-defect17-three-link-packing.js");
 const g1=one.verifyOneLinkPacking(D,scope.P,near),g2=two.verifyTwoLinkPacking(D,scope.P,near),g3=three.verifyThreeLinkPacking(D,scope.P,near);
 const triples=require("./defect17-mixed-triple-scopes.json").geometry.neg,support=require("./defect17-capped-support-expanded.json").support;
 const a=one.quickShortfallCensus(scope,g1,g2,g3,triples,support,before,screen);
 assert.deepEqual(a,prior.overlay["4"].data);assert.deepEqual(a,m.mixedBefore);
 const b=one.quickShortfallCensus(scope,g1,g2,g3,triples,support,after,screen);assert.deepEqual(b,m.mixedAfter);
 console.log(JSON.stringify({mixedBefore:a[3],mixedAfter:b[3]}));
}
