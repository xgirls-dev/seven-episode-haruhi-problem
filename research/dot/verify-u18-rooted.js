"use strict";
// Reproduce the bounded exact-path checks and optionally try to
// complete any emitted path with ordinary rings and one rotor.
const fs=require("node:fs"), os=require("node:os"), path=require("node:path"), assert=require("node:assert/strict");
const {spawnSync}=require("node:child_process");
const tmp=fs.mkdtempSync(path.join(os.tmpdir(),"har-rooted-"));
const cxx=process.env.CXX||"g++";
function run(program,args,file=null){
 const fd=file===null?null:fs.openSync(file,"w");
 try {
  const r=spawnSync(program,args.map(String),{encoding:"utf8",stdio:["ignore",fd??"pipe","pipe"],maxBuffer:8*1024*1024});
  if(r.error||r.status!==0)throw Error(String(r.error||r.stderr||(program+": "+r.status+" "+r.signal)));
  return [r.stdout||"",r.stderr||""];
 } finally {if(fd!==null)fs.closeSync(fd)}
}
try{
 const ring=path.join(__dirname,"verify-rooted-ring-cover.js"), record=path.resolve(__dirname,"../../witness/teodorescu-5905.txt");
 const [test]=run(process.execPath,[ring,"--self-test",record]);
 process.stdout.write(test);
 for(const base of ["verify-frontier-shapes","verify-u18-rooted-path"]){
  run(cxx,["-O3","-std=c++20",path.join(__dirname,base+".cpp"),"-o",path.join(tmp,base)]);
 }
 const full=path.join(tmp,"full"), input=path.join(tmp,"input");
 run(path.join(tmp,"verify-frontier-shapes"),[18,39],full);
 const shapeData=fs.readFileSync(full,"utf8").replace(/ [01]$/gm,"");
 assert.equal(shapeData.split("\n").length-1,1317928);
 fs.writeFileSync(input,shapeData);
 const depths=process.argv.length>2?process.argv.slice(2).map(Number):[1,2,3,4,5];
 const checked=new Map([[1,975],[2,32442],[3,572558],[4,6845590],[5,62021946]]);
 for(const n of depths){
  assert(Number.isInteger(n)&&n>=1&&n<=35);
  const out=path.join(tmp,"profiles");
  const [,report]=run(path.join(tmp,"verify-u18-rooted-path"),[input,n],out);
  assert.match(report,/truncated 0/);
  process.stdout.write(report);
  if(checked.has(n)){
   assert(report.includes("visits "+checked.get(n)+" "));
   assert.match(report,/profiles 0/);
  }
  if(fs.statSync(out).size>0){
   const [w,counts]=run(process.execPath,[ring,"--profiles",out,0]);
   process.stdout.write(counts);
   if(w){console.log("Verified length 5904:");process.stdout.write(w);}
  }
 }
}finally{fs.rmSync(tmp,{recursive:true,force:true})}
