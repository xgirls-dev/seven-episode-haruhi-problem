"use strict";
const a=require("node:assert/strict"),fs=require("node:fs"),os=require("node:os"),path=require("node:path"),cp=require("node:child_process");
const cap=path.resolve(__dirname,"residual17-w102-nine-link-315-even-2-42-capD.txt"),program=path.join(__dirname,"collect-residual17-w102-315-first-interior.cjs");
const cases=[[16,32,2],[14,34,2],[12,36,2],[10,38,2],[8,40,2],[6,42,2],[4,16,30],[2,18,32],[0,20,32],[16,30,40],[14,32,40],[12,34,40],[6,16,144],[4,18,190],[0,22,192],[2,20,192],[8,16,474]];
const cwd=fs.mkdtempSync(path.join(os.tmpdir(),"haruhi-first-interior-"));
try {
 for(const [l,h,n] of [...cases,[16,28,249]]){
  const rightOnly=!(l===16&&h===28), env={...process.env,RIGHT_ONLY:rightOnly?"1":"0",FIRST_PROFILE:"0"};
  cp.execFileSync(process.execPath,[program,cap,String(l),String(h),rightOnly?"180000":"7000000"],{cwd,env,timeout:120000,stdio:"pipe"});
  const x=JSON.parse(fs.readFileSync(path.join(cwd,"pilot.json")));
  a.deepEqual(x.pair,[l,h]);a.equal(x.profiles.length,n);a.equal(x.hit,false);a.equal(x.legal,0);a.equal(x.signatures,0);a.equal(x.rightCount,rightOnly?0:448);
  if(!rightOnly)a.equal(x.joinAttempts,6773760);
  console.log(l+","+h,n,rightOnly?"no right exterior":"no disjoint join");
 }
}finally{fs.rmSync(cwd,{recursive:true,force:true});}
