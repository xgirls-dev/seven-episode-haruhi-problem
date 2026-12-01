"use strict";
const fs=require("node:fs"),path=require("node:path"),cp=require("node:child_process"),assert=require("node:assert/strict");
const prev=require("./verify-defect17-exact-shortfall.js"),screen=require("./screen-defect17-complements.js");
const prior=require("./defect17-shortfall-budget6.json"),manifest=require("./defect17-priority-shortfall7-and-repairs.json");
const g7=require("./verify-defect17-priority-shortfall7-input.js"),pairInput=require("./verify-defect17-high-hole-demand3-input.js");
const [d,r,grid,priorityBin,repairBin,out,flag]=process.argv.slice(2);
assert.ok(d&&r&&grid&&priorityBin&&repairBin&&out&&(!flag||flag==="geometry-only"));
fs.mkdirSync(out,{recursive:true});
const fname=x=>path.resolve(out,x);
function put(f,b){
 if(fs.existsSync(f))assert.equal(fs.readFileSync(f,"utf8"),b);
 else fs.writeFileSync(f,b);
}
const priority=g7.generate(d,r,grid),pairs=pairInput.generate(d,r);
assert.equal(pairs.sha,"c99f6521ad151d0e2b5de27b2c798a549afb90bf49617c2bc98bc48ae91f3ebe");
assert.deepEqual(pairs.counts,manifest.repairGrid.counts);
const goal=fname("goals.txt"),lemma=fname("stitch.txt"),pairGrid=fname("pair-grid.txt");
put(goal,priority.goals);put(lemma,priority.stitch);put(pairGrid,pairs.grid);
function replay(exe,args){
 const z=cp.spawnSync(exe,args,{encoding:"utf8",maxBuffer:1<<20});
 if(z.error)throw z.error;assert.equal(z.status,0,z.stderr+"\n"+z.stdout);
 return z.stdout.trimEnd();
}
for(const m of ["bits","literal"]){
 const low=replay(path.resolve(priorityBin),[path.resolve(grid),"7",m,goal,lemma]);
 assert.deepEqual(low.split("\n"),manifest.lowlink[m]);put(fname("priority-"+m+".log"),low+"\n");
 const repairs=replay(path.resolve(repairBin),[pairGrid,m]);
 assert.deepEqual(repairs.split("\n"),manifest.repairs);
}
const witness=replay("python3",[path.join(__dirname,"audit-defect17-priority-shortfall7-witnesses.py"),path.resolve(grid),goal,fname("priority-bits.log"),fname("priority-literal.log")]);
assert.ok(witness.includes("Both completed modes agree on every cap target."));
const min=manifest.repairs.filter(x=>x.startsWith("MIN ")).map(x=>x.split(" ").slice(1).map(Number));
assert.deepEqual(min,[[23,23,2],[23,24,-1],[23,26,-1],[24,24,2],[24,26,-1],[26,26,-1]]);
const improve=min.filter(x=>x[2]===-1).map(x=>x.slice(0,2));
for(const [a,b]of improve){
 const cases=manifest.repairs.filter(x=>x.startsWith(`PAIR ${a} ${b} `)).map(s=>s.split(" ").slice(1).map(Number));
 const exp=[];
 for(let t=0;t<=2;t++)for(let x=0;x<=t;x++)if(a!==b||x<=t-x)exp.push([x,t-x]);
 assert.deepEqual(cases.map(x=>x.slice(2,4)),exp);
 assert.ok(cases.every(x=>x[5]===0));
}
const {D,scope,near}=prev.prepare(d,r),before=JSON.parse(JSON.stringify(scope.combined));
for(const [s,h,old,x]of prior.drops){assert.equal(scope.P[s][h],old);(before[s]??={})[h]=x-h-5*s;}
const full=JSON.parse(JSON.stringify(before));
const targets=manifest.lowlink.bits.filter(x=>x.startsWith("BIN ")).map(x=>x.split(" ").slice(1).map(Number));
assert.deepEqual(targets.map(q=>q.slice(0,2)),priority.target);
const drops=[];
for(const [n,h,v]of targets)if(!v){
 const s=n-1,cap=5*n+2*h-7;assert.equal(s,4);
 assert.equal(before[s]?.[h]===undefined?scope.P[s][h]:before[s][h]+h+5*s,cap);
 (full[s]??={})[h]=cap-1-h-5*s;drops.push([s,h,cap,cap-1]);
}
assert.deepEqual(drops,manifest.rowDrops);
console.log(JSON.stringify({targets:targets.length,positive:targets.length-drops.length,droppedCaps:drops.length,degree3:improve}));
if(flag==="geometry-only")process.exit(0);
const scalar=o=>{const x=screen.census(scope.table,o);return {counts:x.left,high:x.high};};
assert.deepEqual(scalar(before),prior.after);
assert.deepEqual(scalar(full),manifest.scalarAfter);
const one=require("./verify-defect17-one-link-packing.js"),two=require("./verify-defect17-two-link-packing.js"),three=require("./verify-defect17-three-link-packing.js");
const g1=one.verifyOneLinkPacking(D,scope.P,near),g2=two.verifyTwoLinkPacking(D,scope.P,near),g3=three.verifyThreeLinkPacking(D,scope.P,near);
const triples=require("./defect17-mixed-triple-scopes.json").geometry.neg,support=JSON.parse(JSON.stringify(require("./defect17-capped-support-expanded.json").support));
const a=one.mixedShortfallOnly(scope,g1,g2,g3,triples,support,before,screen);assert.deepEqual(a,prior.mixedAfter[3]);
for(const [s,h]of drops)assert.ok(!(64*s+h in support.caps));
for(const h of [23,24,26]){
 assert.equal(scope.P[0][h],scope.cap[0][h]);
 if(h in support.caps)assert.equal(support.caps[h],scope.cap[0][h]);else support.caps[h]=scope.cap[0][h];
}
support.demands3=improve;
const b=one.mixedShortfallOnly(scope,g1,g2,g3,triples,support,before,screen);
const c=one.mixedShortfallOnly(scope,g1,g2,g3,triples,support,full,screen);
assert.deepEqual({baseline:a,onlyPairs:b,both:c},manifest.mixed);
console.log(JSON.stringify({scalar:manifest.scalarAfter,mixed:manifest.mixed}));
