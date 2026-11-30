"use strict";
const assert=require("node:assert/strict"),fs=require("node:fs"),path=require("node:path"),cp=require("node:child_process"),crypto=require("node:crypto");
const families={
 threeones:{step:1,digest:"22d6b16d46b70e4c618469132c91bb456f5711752052aabb3fb607dc066eafa7",
 counts:[[1,18,18,389612,24612],[2,304,290,335384,33927],[3,2783,2358,216796,35160],[4,12468,7457,114979,29244],[5,44260,17110,44260,17110],[10,340524,13831,1,1]]},
 twoplusone:{step:0,digest:"ff7bb7669ee5459a145b9bc8fa7d446a3e9c63e4745b7443b4e4d49f4f9fa6dc",
 counts:[[1,56,56,755924,44550],[2,1314,1268,677150,64420],[3,8869,7110,457413,70466],[4,36176,21141,255437,63428],[5,110824,42902,110824,42902],[10,675520,24689,1,1]]}
};
async function digest(file){
 const h=crypto.createHash("sha256");
 for await(const r of fs.createReadStream(file))h.update(r);
 return h.digest("hex");
}
function audit(rows,s,n){
 let end=0;
 for(const r of rows){
  assert.equal(r.length,9);assert.equal(r[0],s);assert.equal(r[1],end);
  assert.ok(r.every(Number.isSafeInteger)&&r[2]>end&&r[2]<=n&&r.slice(3).every(x=>x>=0));
  assert.equal(r[4],r[3]*(s===10?1:5040));
  assert.ok(r[5]<=r[4]);end=r[2];
 }
 return end;
}
function run(binary,args,env={}){
 const q=cp.spawnSync(binary,args.map(String),{encoding:"utf8",env});
 if(q.error)throw q.error;assert.equal(q.status,0,q.stdout+"\n"+q.stderr);
 return q.stdout.trim();
}
(async()=>{
 const [family,input,binary,mode]=process.argv.slice(2);
 if(!Object.hasOwn(families,family)||!input||!binary||mode!==undefined&&!["smoke","coverage-only","uncached"].includes(mode))
  throw Error("usage: node REPLAY.js threeones|twoplusone geometry.bin fill-bin [smoke|coverage-only|uncached]");
 const f=families[family];
 const m=require("./e9-"+family+"-manifest.json");
 assert.equal(await digest(input),f.digest);
 assert.deepEqual(m.roles,f.counts);
 assert.equal(audit(m.endpoint,10,f.counts[5][1]),f.counts[5][1]);
 assert.deepEqual(Object.keys(m.interior),["1","2","3","4","5"]);
 const coverage=f.counts.slice(0,5).map(([s,,,,n])=>{
  const z=m.interior[s];assert.equal(z.bound,n);assert.equal(audit(z.rows,s,n),z.stop);
  return [s,z.stop,n];
 });
 assert.equal(m.complete,coverage.every(([,got,n])=>got===n));
 console.log(JSON.stringify({family,complete:m.complete,coverage}));
 if(mode==="coverage-only")return;
 const inputPath=path.resolve(input),binPath=path.resolve(binary);
 const independent=run("python3",[path.join(__dirname,"audit-residual17-w102-ten-link-e9-roles.py"),inputPath],process.env);
 assert.equal(independent,f.counts.map(r=>r.join(" ")).join("\n"));
 for(const ownership of ["bits","literal"]){
  const env=Object.fromEntries(Object.entries(process.env).filter(([k])=>!k.startsWith("HARUHI_FILL_")));
  env.HARUHI_FILL_COMPACT="1";
  const args=[inputPath,9,f.step],suffix=ownership==="literal"?["literal"]:[];
  for(const r of f.counts){
   const got=run(binPath,[...args,r[0],0,0,...suffix],{...env,HARUHI_FILL_QUOTIENT:"1",HARUHI_FILL_QUOTIENT_COUNTS:"1"});
   assert.equal(got,r.join(" "));
  }
  if(!mode||mode==="uncached")assert.ok(m.complete);
  for(const s of [10,1,2,3,4,5]){
   const e={...env};
   if(s!==10)e.HARUHI_FILL_QUOTIENT="1";
   if(s<=3)e.HARUHI_FILL_LEFT="1";
   if(mode!=="uncached")e.HARUHI_FILL_MEMO="1";
   const rows=s===10?m.endpoint:m.interior[s].rows;
   for(const r of mode==="smoke"?rows.slice(0,1):rows){
    assert.equal(run(binPath,[...args,...r.slice(0,3),...suffix],e),r.join(" "));
   }
  }
 }
 console.log("dual replay passed");
})().catch(e=>{console.error(e);process.exitCode=1;});
