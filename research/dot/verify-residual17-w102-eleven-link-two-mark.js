"use strict";
const assert=require("node:assert/strict"),fs=require("node:fs"),path=require("node:path"),crypto=require("node:crypto"),cp=require("node:child_process");
const cases=require("./residual17-w102-eleven-link-two-mark.json");
const [grid,binary,only]=process.argv.slice(2);
assert.ok(grid&&binary&&(!only||only in cases));
const sha=crypto.createHash("sha256").update(fs.readFileSync(grid)).digest("hex");
assert.equal(sha,"9e8566acdd54810ee1efb2bf4cc710a7163033b755bb5ecbb185f536aa603cd8");
const opts=[];
for(let a=1;a<=3;a++)for(let p=0;p<2;p++){
 if(p&&a<2)continue;
 const b=6-a;
 opts.push([a,b,p]);
}
assert.deepEqual(Object.values(cases).map(x=>x.shape),opts);
for(const [name,{shape,report}]of Object.entries(cases)){
 if(only&&only!==name)continue;
 for(const mode of ["bits","literal"]){
  const r=cp.spawnSync(path.resolve(binary),[path.resolve(grid),...shape.map(String),mode,"0","12"],{encoding:"utf8",maxBuffer:1<<20});
  if(r.error)throw r.error;
  assert.equal(r.status,0,r.stdout+"\n"+r.stderr);
  assert.deepEqual(r.stdout.trim().split("\n"),report);
 }
 assert.equal(report[12],"CONTROLS 3628800");
 const rows=report.slice(13).map(x=>x.split(" ").slice(1).map(Number));
 assert.equal(rows.length,12);
 let tested=0,disjoint=0;
 for(const [l,x]of rows.entries()){
  assert.deepEqual(x.slice(0,2),[l,11-l]);
  assert.ok(x.every(t=>Number.isSafeInteger(t)&&t>=0)&&x[2]>=x[3]&&x[4]===0&&x[5]===0);
  tested+=x[2];disjoint+=x[3];
 }
 console.log(JSON.stringify({name,tested,disjoint,matches:0}));
}
