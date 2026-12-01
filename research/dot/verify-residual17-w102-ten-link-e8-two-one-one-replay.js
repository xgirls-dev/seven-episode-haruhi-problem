"use strict";
const assert=require("node:assert/strict"),fs=require("node:fs"),path=require("node:path"),crypto=require("node:crypto"),cp=require("node:child_process");
const [grid,bin,mode]=process.argv.slice(2);
const allowed=new Set([undefined,"smoke","coverage-only"]);
if(!grid||!bin||!allowed.has(mode))throw Error("usage: node VERIFY.js packed.bin fill-binary [smoke|coverage-only]");
const m=require("./e8-two-one-one-certificate.json");
const bounds={1:222396,2:302576,3:320840,4:265316,5:158680,10:2749476};
const roles=[[1, 56, 56, 3088975, 222396], [2, 1492, 1446, 2605554, 302576], [3, 19363, 17363, 1713236, 320840], [4, 98992, 67973, 889831, 265316], [5, 343087, 158680, 343087, 158680], [10, 2749476, 124738, 1, 1]];
assert.equal(m.family,"two-one-one");assert.equal(m.step,-4);assert.equal(m.midpoint,true);assert.equal(m.complete,true);assert.deepEqual(m.limits,bounds);assert.deepEqual(m.accepted,bounds);assert.deepEqual(m.roles,roles);
const s=[1,2,3,4,5,10];
for(const p of s){
 let end=0;
 for(const t of m.rows[p]){
  assert.equal(t.length,9);assert.ok(t.every(x=>Number.isSafeInteger(x)&&x>=0));
  assert.equal(t[0],p);assert.equal(t[1],end);assert.ok(t[2]>end&&t[2]<=bounds[p]);
  assert.equal(t[4],t[3]*(p===10?1:5040));assert.ok(t[5]<=t[4]);if(p===10)assert.equal(t[5],t[4]);
  end=t[2];
 }
 assert.equal(end,bounds[p]);
}
const env=Object.fromEntries(Object.entries(process.env).filter(([k])=>!k.startsWith("HARUHI_FILL_")));
const common={...env,HARUHI_FILL_COMPACT:"1"};
const input=path.resolve(grid),engine=path.resolve(bin);
function run(args,e=common){
 const q=cp.spawnSync(engine,[input,"8","-4",...args.map(String)],{encoding:"utf8",env:e});
 if(q.error)throw q.error;
 assert.equal(q.status,0,q.stdout+"\n"+q.stderr);
 return q.stdout.trim();
}
(async()=>{
 const h=crypto.createHash("sha256");for await(const b of fs.createReadStream(input))h.update(b);
 assert.equal(h.digest("hex"),"989a78fde6f204102653087d014a5d8625b8a088f45bf974892804116dc28280");
 if(mode==="coverage-only"){console.log("complete coverage and input digest verified");return;}
 const p=cp.spawnSync("python3",[path.join(__dirname,"audit-residual17-w102-ten-link-e9-roles.py"),input],{encoding:"utf8",env});
 if(p.error)throw p.error;assert.equal(p.status,0,p.stderr);
 assert.equal(p.stdout.trim(),roles.map(r=>r.join(" ")).join("\n"));
 for(const r of roles)assert.equal(run([r[0],0,0],{...common,HARUHI_FILL_QUOTIENT:"1",HARUHI_FILL_QUOTIENT_COUNTS:"1"}),r.join(" "));
 for(const p of [...s].reverse()){
  const set=mode==="smoke"?m.rows[p].slice(0,1):m.rows[p];
  const opt={...common,HARUHI_FILL_MEMO:"1"};
  if(p!==10)Object.assign(opt,{HARUHI_FILL_QUOTIENT:"1",HARUHI_FILL_BUCKETS:"1",HARUHI_FILL_SCATTER:"1"});
  if(p<=3)opt.HARUHI_FILL_LEFT="1";
  if(p===5)opt.HARUHI_FILL_MIDPOINT="1";
  for(const t of set)for(const own of ["bits","literal"]){
   const args=t.slice(0,3);if(own==="literal")args.push(own);
   assert.equal(run(args,opt),t.join(" "));
  }
 }
 console.log("both occupancy modes replayed");
})().catch(e=>{console.error(e);process.exitCode=1;});
