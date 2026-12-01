"use strict";
const assert=require("node:assert/strict"),fs=require("node:fs"),path=require("node:path"),crypto=require("node:crypto"),cp=require("node:child_process");
const [cert,roles,grid,binary,mode]=process.argv.slice(2);
if(!cert||!roles||!grid||!binary||![undefined,"coverage-only"].includes(mode))throw Error("Usage: node REPLAY.js CERT ROLE_DIR OUTER_GRID BINARY [coverage-only]");
const m=JSON.parse(fs.readFileSync(cert,"utf8")),t=m.profile;
const profiles=[];
for(const gap of [10,9,8])for(let a=2;a<=gap;a++)for(let b=a;b<=gap;b++){
 function enumerate(n,bound,left,seq){
  if(n===0){
   if(Math.max(a,b,...seq)!==gap)return;
   const parity=Number(!seq.includes(gap));
   const c=Array(18).fill(0);
   for(const d of seq)c[d]++;
   c[6+a]++;c[6+b]++;c[gap+6*parity]--;
   assert.ok(c.slice(12).every(x=>!x));
   profiles.push({step:-200-profiles.length,gap,parity,odd:[a,b],even:seq,counts:c.slice(0,12)});
   return;
  }
  if(left)for(let d=Math.min(n,bound);d>0;d--)enumerate(n-d,d,left-1,[...seq,d]);
 }
 enumerate(12-a-b,gap,9,[]);
}
assert.deepEqual(profiles,JSON.parse(fs.readFileSync(path.join(__dirname,"two-odd-high-profiles.json"),"utf8")));
assert.deepEqual(profiles.map(x=>x.gap),[10,9,9,8,8,8,8,8]);
assert.deepEqual(t,profiles[-200-t.step]);assert.equal(m.family,"two-odd-high");
const splits=[1,2,3,4,5,10];assert.deepEqual(m.roles.map(x=>x.counts[0]),splits);
const integer=a=>a.every(x=>Number.isSafeInteger(x)&&x>=0);
const desiredGrid="e024205c6b0946b0420afad03295db4b40cac180b3e715102512aa9d40c4b2a2";
assert.equal(m.grid,desiredGrid);
async function hash(p){const h=crypto.createHash("sha256");for await(const x of fs.createReadStream(p))h.update(x);return h.digest("hex");}
const env=Object.fromEntries(Object.entries(process.env).filter(([k])=>!k.startsWith("HARUHI_")));
for(const k of ["LOAD_ROLES","BUCKETS","SCATTER","UNROLL","VECTOR","MEMO","MIDPOINT"])env["HARUHI_FILL_"+k]="1";
function run(s,lo,hi,own,extra={}){
 const a=[path.join(roles,s+".bin"),t.gap,t.step,s,lo,hi].map(String);
 if(own==="literal")a.push("literal");
 const r=cp.spawnSync(path.resolve(binary),a,{env:{...env,...s<=3?{HARUHI_FILL_LEFT:"1"}:{},...extra},encoding:"utf8"});
 if(r.error)throw r.error;
 assert.equal(r.status,0,r.stdout+"\n"+r.stderr);
 return r.stdout.trim();
}
(async()=>{
 assert.equal(await hash(grid),desiredGrid);
 assert.ok(m.search.every(q=>q.length===9&&integer(q)&&splits.includes(q[0])));
 for(const r of m.roles){
  assert.ok(r.counts.length===5&&integer(r.counts));
  const [s,a,aa,b,bb]=r.counts;
  assert.ok(a>=aa&&aa>0&&b>=bb&&bb>0);
  const f=path.join(roles,s+".bin"),n=s===10?aa:bb;
  assert.equal(fs.statSync(f).size,r.bytes);assert.equal(await hash(f),r.sha256);
  if(!mode)assert.equal(run(s,0,0,"bits",{HARUHI_FILL_QUOTIENT_COUNTS:"1"}),r.counts.join(" "));
  let at=0;
  for(const q of m.search.filter(q=>q[0]===s)){
   assert.equal(q[1],at);assert.ok(at<q[2]&&q[2]<=n);at=q[2];
   assert.equal(q[4],q[3]*(s===10?1:5040));assert.ok(q[5]<=q[4]);if(s===10)assert.equal(q[5],q[4]);
   if(!mode)for(const own of ["bits","literal"])assert.equal(run(s,q[1],q[2],own),q.join(" "));
  }
  assert.equal(at,n);
  console.log((mode?"pinned cover":"both occupancy scans replayed")+" for split "+s);
 }
 console.log(mode?"all six inputs and covers verified":"all six complete high-shortfall scans replayed in both modes");
})().catch(err=>{console.error(err);process.exitCode=1;});
