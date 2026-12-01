"use strict";
const assert=require("node:assert/strict");
const fs=require("node:fs"),path=require("node:path"),crypto=require("node:crypto"),cp=require("node:child_process");
const [certificate,roles,grid,engine,mode]=process.argv.slice(2);
if(!certificate||!roles||!grid||!engine||![undefined,"coverage-only","shards"].includes(mode)){
 throw Error("Usage: node REPLAY.js CERTIFICATE.json ROLE_DIR CATALOGUE_GRID ENGINE [coverage-only|shards]");
}
const m=JSON.parse(fs.readFileSync(certificate,"utf8"));
const master=m.family==="two-odd-max5";
const oddProfile=master||m.family==="odd-3-4-even-5";
let deferredParity=0;
if(master){
 const table=JSON.parse(fs.readFileSync(path.join(__dirname,"two-odd-max5-profiles.json"),"utf8"));
 assert.equal(table.length,25);
 assert.ok(Number.isInteger(m.step)&&m.step<=-100&&m.step>=-124);
 assert.deepEqual(m.profile,table[-100-m.step]);
 assert.deepEqual(m.profile.odd,[...m.profile.odd].sort((a,b)=>a-b));
 assert.ok(m.profile.odd.length===2&&m.profile.odd.every(x=>2<=x&&x<=5));
 const all=m.profile.odd.concat(m.profile.even);
 assert.ok(all.length<=11&&all.every(x=>Number.isInteger(x)&&x>=1&&x<=5));
 assert.equal(all.reduce((a,b)=>a+b),12);
 assert.equal(Math.max(...all),5);
 deferredParity=Number(!m.profile.even.includes(5));
 assert.equal(m.profile.deferredParity,deferredParity);
 const c=Array(12).fill(0);
 for(const d of m.profile.odd)c[6+d]++;
 for(const d of m.profile.even)c[d]++;
 c[5+6*deferredParity]--;
 assert.deepEqual(c,m.profile.counts);
}
const [major,...parts]=master?[5,...m.profile.counts.flatMap((n,i)=>Array(n).fill(i%6))]:oddProfile?[5,4,3]:m.family.split("+").map(Number);
assert.equal(major,m.gap);
assert.ok([5,6,7].includes(major));
assert.ok(parts.length&&parts.every(x=>Number.isInteger(x)&&x>=1));
assert.equal(major+parts.reduce((a,b)=>a+b,0),12);
const typed={"1+4":-5,"4+1":-5,"3+2":-6,"3+1+1":-7,"2+2+1":-8,"2+1+1+1":-9,"4+2":-10,"4+1+1":-11,"3+2+1":-12,"3+1+1+1":-13,"2+2+1+1":-14,"2+1+1+1+1":-15,"5+1":-16};
const step=master?m.profile.step:oddProfile?-35:parts.every(x=>x===parts[0])?parts[0]:typed[parts.join("+")];
assert.equal(m.step,step);
const splits=[1,2,3,4,5,10];
assert.deepEqual(m.roles.map(r=>r.counts[0]),splits);
assert.equal(m.joins.length,5);
const catalogueSha=oddProfile?"e024205c6b0946b0420afad03295db4b40cac180b3e715102512aa9d40c4b2a2":"80101b1b7116fe1801aaca292c6f5bf9841ffe7086164d8f1873e6f4a3c70dbc";
assert.equal(m.catalogue.sha256,catalogueSha);
assert.equal(m.catalogue.normalized,oddProfile?(deferredParity?946:709):major===6?2648:9054);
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
  const want=oddProfile?(deferredParity?"40 20 20 22704":"40 20 20 17016"):major===6?"44 22 22 63552":"52 26 26 217296";
  assert.equal(test,"catalogue_controls "+want);
 }
 for(const row of m.joins){
  const result=run(row[0],row[1],row[2],{...withCatalogue,HARUHI_DEFERRED_CATALOGUE_JOIN:"1"});
  assert.equal(result.stdout.trim(),"JOIN "+row.join(" "));
  console.log("independent complement join replayed for split "+row[0]);
 }
 console.log("all five complement joins and both endpoint modes replayed");
})().catch(e=>{console.error(e);process.exitCode=1;});
