"use strict";
const assert=require("node:assert/strict"),fs=require("node:fs"),cp=require("node:child_process"),path=require("node:path"),crypto=require("node:crypto");
const m=require("./defect17-w102-ten-link-even-two-sixes-manifest.json");
function run(bin,args,env){
 const p=cp.spawnSync(path.resolve(bin),args.map(String),{env,encoding:"utf8"});
 if(p.error)throw p.error;
 assert.equal(p.status,0,p.stdout+"\n"+p.stderr);
 return p.stdout.trim();
}
function sha(p){return crypto.createHash("sha256").update(fs.readFileSync(p)).digest("hex");}
const [gridPath,zeroPath,low,ends,mode]=process.argv.slice(2);
if(!gridPath||!zeroPath||!low||!ends||(mode!==undefined&&mode!=="coverage-only"))
 throw Error("usage: node REPLAY.js max6-grid.txt zero-runs.bin low-roots-bin endpoints-bin [coverage-only]");
assert.equal(sha(gridPath),"c53ba60d25591436fbf8d7ce0d528fb57015d130760e90a483404107dcd3f207");
assert.equal(sha(zeroPath),"dddd29e8db6427be3019db8592a2af319bea0b01433db80f810eb9980a475a61");
const rows=fs.readFileSync(gridPath,"utf8").trim().split("\n").slice(12);
assert.equal(rows.length,3717);
const possible=rows.map(s=>s.split(" ").slice(0,2).map(Number)).filter(([h,d])=>!(h%2)&&(d===0||d===6));
assert.equal(possible.length,2651);
const max0=Math.max(...possible.filter(([,d])=>d===0).map(([h])=>7*h));
const needed=possible.flatMap(([h,d],i)=>7*h+d<=max0?[i]:[]);
assert.deepEqual(needed,[0,1,2,3,4,5,6,7,8,9]);
assert.deepEqual(m.endpoint,[0,4408,14120,114082560,2080,0]);
const covered=[];
for(const r of m.low){
 assert.equal(r.length,18);
 assert.ok(r.every(x=>Number.isSafeInteger(x)&&x>=0));
 assert.equal(r[0],2651);assert.ok(r[1]<r[2]);assert.deepEqual(r.slice(4,6),[0,0]);
 assert.equal(r[17],0);assert.equal(r[3],r.slice(6).reduce((a,b)=>a+b,0));
 for(let i=r[1];i<r[2];i++)covered.push(i);
}
assert.deepEqual(covered,needed);
console.log(JSON.stringify({complete:true,lowRoots:covered.length,endpointRuns:m.endpoint[1]}));
if(mode!=="coverage-only"){
 const base=Object.fromEntries(Object.entries(process.env).filter(([k])=>!k.startsWith("HARUHI_MAX")));
 const env={...base,HARUHI_MAX6_QUOTA:"9 0 0 0 0 0 2",HARUHI_MAX6_MERGE:"1"};
 for(const mode of ["bits","literal"]){
  for(const r of m.low)
   assert.equal(run(low,[gridPath,r[1],r[2],"18446744073709551615",mode],env),r.join(" "));
  assert.equal(run(ends,[gridPath,zeroPath,0,4408,mode],base),m.endpoint.join(" "));
 }
 console.log("dual replay passed");
}
