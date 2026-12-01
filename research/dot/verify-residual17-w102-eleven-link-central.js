"use strict";
const assert=require("node:assert/strict"),fs=require("node:fs"),path=require("node:path"),crypto=require("node:crypto"),cp=require("node:child_process");
const cases=require("./residual17-w102-eleven-link-central.json");
const pairs=require("./residual17-w102-eleven-link-two-mark.json");
const [grid,binary,mode]=process.argv.slice(2);
const sha=crypto.createHash("sha256").update(fs.readFileSync(grid)).digest("hex");
assert.equal(sha,"9e8566acdd54810ee1efb2bf4cc710a7163033b755bb5ecbb185f536aa603cd8");
function* partitions(n,cap=n){
 if(!n){yield [];return;}
 for(let q=Math.min(cap,n);q>=1;q--)for(const r of partitions(n-q,q))yield [q,...r];
}
const ms=[];
for(const e of partitions(6))ms.push(e.map(d=>"e"+d));
for(let x=2;x<=4;x++)for(let y=x;x+y<=6;y++)for(const e of partitions(6-x-y))ms.push([...e.map(d=>"e"+d),"o"+x,"o"+y]);
const canon=p=>p.slice().sort().join(",");
assert.equal(ms.length,16);
assert.equal(new Set(ms.map(canon)).size,16);
const levels=Array(7).fill(0);for(const s of ms)levels[s.length]++;
assert.deepEqual(levels,[0,1,5,5,3,1,1]);
assert.deepEqual(ms.filter(a=>a.length===1),[["e6"]]);
assert.deepEqual(Object.values(pairs).map(({shape:[a,b,p]})=>canon([a,b].map(d=>(p?"o":"e")+d))).sort(),ms.filter(a=>a.length===2).map(canon).sort());
assert.deepEqual(Object.keys(cases).map(k=>canon(k.split(","))).sort(),ms.filter(a=>a.length>2).map(canon).sort());
let tested=0,roles=0;
for(const [key,expect]of Object.entries(cases)){
 assert.equal(expect.length,3);assert.equal(expect[1],"CONTROLS 3628800");
 const role=expect[0].split(" "),last=expect[2].split(" ");
 assert.equal(role[0],"ROLE");assert.equal(role[1],key);
 assert.equal(last[0],"JOIN");assert.equal(last[1],key);
 const [n,a,b,c]=last.slice(2).map(Number);
 assert.ok(n>0&&a>0&&b===0&&c===0);
 assert.ok(a<=+role[3]);
 roles+=+role[3];tested+=a;
 if(mode==="coverage-only")continue;
 for(const owner of ["bits","literal"]){
  const z=cp.spawnSync(path.resolve(binary),[path.resolve(grid),key,owner],{encoding:"utf8",maxBuffer:1<<20});
  if(z.error)throw z.error;
  assert.equal(z.status,0,z.stdout+"\n"+z.stderr);
  assert.deepEqual(z.stdout.trim().split("\n"),expect);
 }
 console.log(key,a,"left halves with arithmetic partners; zero matching right signatures");
}
console.log(JSON.stringify({profiles:levels,typedProfiles:ms.length,centralCases:Object.keys(cases).length,roles,tested,mode:mode??"full"}));
