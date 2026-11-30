"use strict";
const assert=require("node:assert/strict"),fs=require("node:fs"),path=require("node:path"),cp=require("node:child_process"),crypto=require("node:crypto");
const m=require("./defect17-w102-ten-link-e10-twoones-manifest.json");
const limits={1:146200,2:136468,3:92046,4:51521,5:22714,10:127236};
const pilot=[[1,0,64,102,514080,3539,199404,673,24],[2,0,64,3218,16218720,6204,225589,853,20],[3,0,64,22893,115380720,24847,1243374,1681,26],[4,0,64,90468,455958720,47660,1884118,1720,29],[5,0,64,273884,1380375360,137644,5952570,1529,28]];
const dataSha="d6c6aa46c48fe294d7d65459d233037225da587d7ea887336b4e11bf6cfbae6a";
async function digest(p){const h=crypto.createHash("sha256");for await(const r of fs.createReadStream(p))h.update(r);return h.digest("hex");}
function audit(rows,s,n){
 let end=0;
 for(const r of rows){
  assert.equal(r.length,9);assert.equal(r[0],s);assert.equal(r[1],end);
  assert.ok(r.every(Number.isSafeInteger)&&r[2]>end&&r[2]<=n&&r.slice(3).every(v=>v>=0));
  assert.equal(r[4],r[3]*(s===10?1:5040));
  assert.ok(r[5]<=r[4]);end=r[2];
 }
 return end;
}
function status(){
 assert.equal(audit(m.endpoint,10,limits[10]),limits[10]);
 const expected=[];
 for(let s=1;s<=5;s++){
  const z=m.interior[s];assert.equal(z.bound,limits[s]);assert.equal(audit(z.rows,s,limits[s]),z.stop);
  expected.push(z.stop===limits[s]);
 }
 assert.equal(m.complete,expected.every(Boolean));
 return expected;
}
function check(binary,input,r,mode,{left=false,memo=false}={}){
 const env={...process.env};delete env.HARUHI_FILL_MEMO;delete env.HARUHI_FILL_LEFT;
 if(left)env.HARUHI_FILL_LEFT="1";if(memo)env.HARUHI_FILL_MEMO="1";
 const args=[path.resolve(input),10,1,r[0],r[1],r[2],...(mode==="literal"?["literal"]:[])].map(String);
 const q=cp.spawnSync(path.resolve(binary),args,{encoding:"utf8",env});
 if(q.error)throw q.error;assert.equal(q.status,0,q.stdout+"\n"+q.stderr);assert.equal(q.stdout.trim(),r.join(" "));
}
(async()=>{
 const [input,binary,mode]=process.argv.slice(2);
 if(!input||!binary||mode!==undefined&&!["smoke","coverage-only","uncached"].includes(mode))throw Error("usage: node VERIFY.js geometry.bin fill-bin [smoke|coverage-only|uncached]");
 assert.equal(await digest(input),dataSha);
 const coverage=status();console.log(JSON.stringify({complete:m.complete,coverage}));
 if(mode==="coverage-only")return;
 for(const ownership of ["bits","literal"]){
  for(const r of m.endpoint)check(binary,input,r,ownership);
  for(const r of pilot)check(binary,input,r,ownership,{left:ownership==="bits",memo:false});
  if(mode==="smoke")continue;
  assert.ok(m.complete);
  for(let s=1;s<=5;s++)for(const r of m.interior[s].rows)check(binary,input,r,ownership,{left:s<=3,memo:mode!=="uncached"});
 }
 console.log("dual replay passed");
})().catch(e=>{console.error(e);process.exitCode=1;});
