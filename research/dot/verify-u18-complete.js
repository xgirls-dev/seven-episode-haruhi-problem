"use strict";
const fs=require("node:fs"), os=require("node:os"), path=require("node:path"), assert=require("node:assert/strict");
const {spawnSync}=require("node:child_process");
const tmp=fs.mkdtempSync(path.join(os.tmpdir(),"har-u18-complete-"));
const cxx=process.env.CXX||"g++";
function run(program,args,file=null){
 const fd=file===null?null:fs.openSync(file,"w");
 try{
  const r=spawnSync(program,args.map(String),{encoding:"utf8",stdio:["ignore",fd??"pipe","pipe"],maxBuffer:8*1024*1024});
  if(r.error||r.status!==0)throw Error(String(r.error||r.stderr||program+": "+r.status+"/"+r.signal));
  return [r.stdout||"",r.stderr||""];
 }finally{if(fd!==null)fs.closeSync(fd)}
}
try{
 const ring=path.join(__dirname,"verify-rooted-ring-cover.js");
 const [control]=run(process.execPath,[ring,"--self-test",path.resolve(__dirname,"../../witness/teodorescu-5905.txt")]);
 process.stdout.write(control);
 const bins={};
 for(const name of ["verify-frontier-shapes","verify-u18-special-lower","verify-u18-special-core"]){
  bins[name]=path.join(tmp,name);
  run(cxx,["-O3","-std=c++20",path.join(__dirname,name+".cpp"),"-o",bins[name]]);
 }
 const full=path.join(tmp,"full"),input=path.join(tmp,"input"),cores=path.join(tmp,"cores");
 run(bins["verify-frontier-shapes"],[18,39],full);
 const rows=fs.readFileSync(full,"utf8").trimEnd().split("\n");
 assert.equal(rows.length,1317928);
 let small=[0,0];
 const data=rows.map(r=>{
  const [u,m]=r.split(" ",2).map(Number);
  assert(m>=0);
  if(u<=16&&m<=1)small[m]++;
  return r.slice(0,-2);
 });
 assert.deepEqual(small,[3,15]);
 fs.writeFileSync(input,data.join("\n")+"\n");
 const [reported]=run(bins["verify-u18-special-lower"],[input,18,858,0,0,0,0]);
 const lower=reported.trim().split("\n").map((l,i)=>{
  const [u,c]=l.split(" ").map(Number);assert.equal(u,i);return c;
 });
 assert.deepEqual(lower,[255,8,7,10,10,14,14,18,18,22,23,27,27,31,31,35,36,39,43]);
 const eligible=lower.flatMap((e,u)=>e<=2*u+3&&e<=39?[u]:[]);
 assert.deepEqual(eligible,[2,4,6,8,10,12,14]);
 let total=0, runs=0;
 const expected=new Map([["2:1",4],["4:1",7],["4:2",3],["6:1",6],["6:2",6],["8:2",3]]);
 fs.writeFileSync(cores,"");
 for(const u of eligible){
  for(let h=1;h<=u;h++){
   const [rows,report]=run(bins["verify-u18-special-core"],[input,u,h]);
   assert.match(report,/truncated 0/);
   const count=rows.trim().split("\n").filter(Boolean).length;
   assert.equal(count,expected.get(u+":"+h)||0,report);
   fs.appendFileSync(cores,rows);
   total+=count;runs++;
  }
 }
 assert.equal(runs,56);assert.equal(total,29);
 console.log("Special charges:",lower,"total geometry checks:",runs,"core spellings:",total);
 const [out]=run(process.execPath,[path.join(__dirname,"verify-u18-path-assembly.js"),input,cores,0]);
 const result=JSON.parse(out);
 assert.equal(result.central,29);
 assert.equal(result.tries,27434);
 assert.equal(result.hits,168);
 assert.equal(result.uniqueMasks,118);
 assert.deepEqual(result.status,{impossible:118,undecided:0,covered:0});
 assert.deepEqual([result.minH,result.maxH],[6,11]);
 assert.deepEqual(result.rotorCounts,[118,0]);
 assert.deepEqual(result.reasons,{"ordinary components":118});
 console.log(JSON.stringify(result));
 console.log("Excluded deficit 18 at length <= 5904");
}finally{fs.rmSync(tmp,{recursive:true,force:true})}
