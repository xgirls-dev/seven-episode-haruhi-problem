"use strict";
const fs=require("node:fs"),path=require("node:path"),cp=require("node:child_process"),assert=require("node:assert/strict");
const prev=require("./verify-defect17-exact-shortfall.js"),screen=require("./screen-defect17-complements.js");
const b6=require("./defect17-shortfall-budget6.json"),b7=require("./defect17-priority-shortfall7-and-repairs.json"),manifest=require("./defect17-priority-shortfall8-and-repairs.json");
const g8=require("./verify-defect17-priority-shortfall8-input.js"),pairInput=require("./verify-defect17-high-hole-demand4-input.js");
const [d,r,grid7,priorityBin,repairBin,out,flag]=process.argv.slice(2);
assert.ok(d&&r&&grid7&&priorityBin&&repairBin&&out&&(!flag||flag==="geometry-only"));
fs.mkdirSync(out,{recursive:true});
const fname=x=>path.resolve(out,x);
function put(f,b){
 if(fs.existsSync(f))assert.equal(fs.readFileSync(f,"utf8"),b);
 else fs.writeFileSync(f,b);
}
const {data,...input}=g8.generate(d,r,grid7),{grid:pairText,...pairs}=pairInput.generate(d,r);
assert.deepEqual(input,manifest.lowlinkGrid);assert.deepEqual(pairs,manifest.repairGrid);
const grid=fname("grid.txt"),goal=fname("goals.txt"),lemma=fname("stitch.txt"),pairGrid=fname("pair-grid.txt");
put(grid,data.grid);put(goal,data.goals);put(lemma,data.stitch);put(pairGrid,pairText);
function replay(exe,args){
 const z=cp.spawnSync(exe,args,{encoding:"utf8",maxBuffer:1<<20});
 if(z.error)throw z.error;assert.equal(z.status,0,z.stderr+"\n"+z.stdout);
 return z.stdout.trimEnd();
}
for(const m of ["bits","literal"]){
 const low=replay(path.resolve(priorityBin),[grid,"8",m,goal,lemma]);
 assert.deepEqual(low.split("\n"),manifest.lowlink[m]);put(fname("priority-"+m+".log"),low+"\n");
 const repairs=replay(path.resolve(repairBin),[pairGrid,m]);assert.deepEqual(repairs.split("\n"),manifest.repairs);
}
const witness=replay("python3",[path.join(__dirname,"audit-defect17-priority-shortfall8-witnesses.py"),grid,goal,fname("priority-bits.log"),fname("priority-literal.log")]);
assert.ok(witness.includes("Both completed modes agree on every cap target."));
const pairs3=b7.repairs.filter(x=>x.startsWith("MIN ")&&x.endsWith(" -1")).map(x=>x.split(" ").slice(1,3).map(Number));
const min=manifest.repairs.filter(x=>x.startsWith("MIN ")).map(x=>x.split(" ").slice(1).map(Number));
assert.deepEqual(min.map(x=>x.slice(0,2)),pairs3);
const pairs4=[];
for(const [a,b,z]of min){
 const cases=manifest.repairs.filter(x=>x.startsWith(`PAIR ${a} ${b} `)).map(s=>s.split(" ").slice(1).map(Number));
 const exp=[];
 for(let i=0;i<=3;i++)if(a!==b||i<=3-i)exp.push([i,3-i]);
 assert.deepEqual(cases.map(x=>x.slice(2,4)),exp);
 assert.ok(cases.every(x=>x[4]>0));assert.equal(cases.some(x=>x[5]>0),z===3);
 if(z===-1)pairs4.push([a,b]);else assert.equal(z,3);
}
assert.deepEqual(pairs4,manifest.demands4);
const {D,scope,near}=prev.prepare(d,r),before=JSON.parse(JSON.stringify(scope.combined));
for(const [s,h,old,x]of [...b6.drops,...b7.rowDrops]){
 const oldCap=before[s]?.[h]===undefined?scope.P[s][h]:before[s][h]+h+5*s;
 assert.ok(oldCap===old||scope.P[s][h]===old);
 (before[s]??={})[h]=x-h-5*s;
}
const full=JSON.parse(JSON.stringify(before));
const targets=manifest.lowlink.bits.filter(x=>x.startsWith("BIN ")).map(x=>x.split(" ").slice(1).map(Number));
assert.deepEqual(targets.map(q=>q.slice(0,2)),b7.rowDrops.map(([s,h])=>[s+1,h]));
const drops=[];
for(const [n,h,v]of targets)if(!v){
 const s=n-1,cap=5*n+2*h-8;assert.equal(s,4);assert.equal(before[s][h]+h+5*s,cap);
 full[s][h]=cap-1-h-5*s;drops.push([s,h,cap,cap-1]);
}
assert.deepEqual(drops,manifest.budget8Drops);
console.log(JSON.stringify({targets:targets.length,positive:targets.length-drops.length,droppedCaps:drops.length,degree4:pairs4}));
if(flag==="geometry-only")process.exit(0);
const one=require("./verify-defect17-one-link-packing.js"),two=require("./verify-defect17-two-link-packing.js"),three=require("./verify-defect17-three-link-packing.js");
const g1=one.verifyOneLinkPacking(D,scope.P,near),g2=two.verifyTwoLinkPacking(D,scope.P,near),g3=three.verifyThreeLinkPacking(D,scope.P,near);
const triples=require("./defect17-mixed-triple-scopes.json").geometry.neg,support=JSON.parse(JSON.stringify(require("./defect17-capped-support-expanded.json").support));
for(const [s,h]of drops)assert.ok(!(64*s+h in support.caps));
for(const h of [23,24,26]){
 assert.equal(scope.P[0][h],scope.cap[0][h]);
 if(h in support.caps)assert.equal(support.caps[h],scope.cap[0][h]);else support.caps[h]=scope.cap[0][h];
}
support.demands3=pairs3;
const a=one.mixedShortfallOnly(scope,g1,g2,g3,triples,support,before,screen);
assert.deepEqual(a,b7.mixed.both);assert.deepEqual(a,manifest.prior);
support.demands4=pairs4;
const b=one.mixedShortfallOnly(scope,g1,g2,g3,triples,support,full,screen);assert.deepEqual(b,manifest.after);
console.log(JSON.stringify({prior:a,after:b}));
