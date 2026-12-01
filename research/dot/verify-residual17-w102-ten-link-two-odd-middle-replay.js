"use strict";
const assert=require("node:assert/strict");
const fs=require("node:fs"),path=require("node:path"),crypto=require("node:crypto"),cp=require("node:child_process");
const [certificate,roles,grid,engine,mode]=process.argv.slice(2);
if(!certificate||!roles||!grid||!engine||![undefined,"coverage-only","shards"].includes(mode)){
 throw Error("Usage: node REPLAY.js CERTIFICATE.json ROLE_DIR CATALOGUE_GRID ENGINE [coverage-only|shards]");
}
const m=JSON.parse(fs.readFileSync(certificate,"utf8"));
const table=[];
for(const gap of [7,6])for(let a=2;a<=gap;a++)for(let b=a;b<=gap;b++){
 function* parts(n,limit,len){
  if(n===0){yield [];return;}
  if(len)for(let d=Math.min(n,limit);d>0;d--)for(const rest of parts(n-d,d,len-1))yield [d,...rest];
 }
 for(const even of parts(12-a-b,gap,9)){
  if(Math.max(a,b,...even)!==gap)continue;
  const parity=Number(!even.includes(gap)),x=Array(15).fill(0);
  x[7+a]++;x[7+b]++;for(const z of even)x[z]++;
  x[gap+7*parity]--;
  assert.equal(x[14],0);
  table.push({step:-300-table.length,gap,parity,odd:[a,b],even,counts:x.slice(0,14)});
 }
}
assert.deepEqual(table,JSON.parse(fs.readFileSync(path.join(__dirname,"two-odd-middle-profiles.json"),"utf8")));
assert.equal(table.filter(q=>q.gap===6).length,17);
assert.equal(table.filter(q=>q.gap===7).length,9);
const p=m.profile;
assert.deepEqual(p,table[-300-m.step]);
assert.equal(m.family,"two-odd-middle");assert.equal(m.gap,p.gap);
const splits=[1,2,3,4,5,10];
assert.deepEqual(m.roles.map(r=>r.counts[0]),splits);
assert.equal(m.joins.length,5);
const catalogueSha="9e8566acdd54810ee1efb2bf4cc710a7163033b755bb5ecbb185f536aa603cd8";
assert.equal(m.catalogue.sha256,catalogueSha);
const count={6:[2648,2852],7:[9054,8264]}[p.gap][p.parity];
assert.equal(m.catalogue.normalized,count);
const H=new Set();
for(const row of fs.readFileSync(grid,"utf8").trimEnd().split("\n").slice(12)){
 const [h,d]=row.split(" ",2).map(Number);
 if(d===p.gap&&h%2===p.parity)H.add(h);
}
assert.ok(m.controls.length===4&&m.controls.every(Number.isSafeInteger));
assert.deepEqual([m.controls[0],m.controls[3]],[4*H.size,24*count]);
assert.ok(m.controls[1]>=2*H.size&&m.controls[2]>0);
assert.equal(m.controls[1]+m.controls[2],m.controls[0]);
assert.equal(m.catalogue.embedded,24*m.catalogue.normalized);
const common=Object.fromEntries(Object.entries(process.env).filter(([k])=>!k.startsWith("HARUHI_")));
common.HARUHI_FILL_LOAD_ROLES="1";
common.HARUHI_FILL_MIDPOINT="1";
common.HARUHI_FILL_MEMO="1";
const withCatalogue={...common,HARUHI_DEFERRED_CATALOGUE:path.resolve(grid)};
function run(s,lo,hi,env=common,mode="bits"){
 const command=path.resolve(engine),rfile=path.resolve(roles,s+".bin");
 const args=[rfile,m.gap,m.step,s,lo,hi].map(String);
 if(mode==="literal")args.push(mode);
 const p=cp.spawnSync(command,args,{env,encoding:"utf8"});
 if(p.error)throw p.error;
 assert.equal(p.status,0,p.stdout+"\n"+p.stderr);
 return p;
}
const integers=a=>a.every(q=>Number.isSafeInteger(q)&&q>=0);
async function sha(f){
 const h=crypto.createHash("sha256");for await(const b of fs.createReadStream(f))h.update(b);
 return h.digest("hex");
}
(async()=>{
 assert.equal(await sha(grid),catalogueSha);
 for(const r of m.roles){
  assert.ok(r.counts.length===5&&integers(r.counts));
  const [s,a,al,b,br]=r.counts;
  assert.ok(a>=al&&al>0&&b>=br&&br>0);
  const f=path.resolve(roles,s+".bin");
  assert.equal(fs.statSync(f).size,r.bytes);
  assert.equal(await sha(f),r.sha256);
  if(s!==10){
   const row=m.joins[s-1];
   assert.ok(row.length===10&&integers(row));
   assert.deepEqual(row.slice(0,4),[s,0,br,al]);
   assert.ok(row[4]<=br&&row[5]>=row[6]&&row[7]>=row[6]);
   assert.equal(row[9],0);
  }
  if(mode!=="coverage-only"){
   assert.equal(run(s,0,0,{...common,HARUHI_FILL_QUOTIENT_COUNTS:"1"}).stdout.trim(),r.counts.join(" "));
  }
 }
 const n=m.roles[5].counts[2];
 let covered=0,eligible=0,visits=0,maxVisits=0,maxDepth=0;
 for(const t of m.endpointDfs){
  assert.ok(t.length===9&&integers(t));
  assert.equal(t[0],10);assert.equal(t[1],covered);
  assert.ok(t[2]>covered&&t[2]<=n);covered=t[2];
  assert.equal(t[3],t[4]);assert.equal(t[4],t[5]);eligible+=t[3];
  visits+=t[6];maxVisits=Math.max(maxVisits,t[7]);maxDepth=Math.max(maxDepth,t[8]);
  if(mode==="shards")
   for(const own of ["bits","literal"])assert.equal(run(10,t[1],t[2],common,own).stdout.trim(),t.join(" "));
 }
 assert.equal(covered,n);
 assert.deepEqual(m.endpointLookup,[10,0,n,eligible,eligible,eligible,0,0,0]);
 if(mode==="coverage-only"){console.log("all six input hashes and coverage verified");return;}
 const dfs=[10,0,n,eligible,eligible,eligible,visits,maxVisits,maxDepth];
 assert.ok(integers(dfs));
 for(const own of ["bits","literal"]){
  if(mode!=="shards")assert.equal(run(10,0,n,common,own).stdout.trim(),dfs.join(" "));
  assert.equal(run(10,0,n,{...withCatalogue,HARUHI_DEFERRED_CATALOGUE_PRUNE:"1"},own).stdout.trim(),m.endpointLookup.join(" "));
  const test=run(5,0,0,{...withCatalogue,HARUHI_DEFERRED_CATALOGUE_CONTROL:"1"},own).stderr.trim();
  const want=m.controls.join(" ");
  assert.equal(test,"catalogue_controls "+want);
 }
 for(const row of m.joins){
  const result=run(row[0],row[1],row[2],{...withCatalogue,HARUHI_DEFERRED_CATALOGUE_JOIN:"1"});
  assert.equal(result.stdout.trim(),"JOIN "+row.join(" "));
  console.log("independent complement join replayed for split "+row[0]);
 }
 console.log("all five complement joins and both endpoint modes replayed");
})().catch(e=>{console.error(e);process.exitCode=1;});
