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
 const bins={};
 for(const name of ["verify-frontier-shapes","verify-u19-special-stream","verify-u19-special-core"]){
  bins[name]=path.join(tmp,name);
  run(cxx,["-O3","-std=c++20",path.join(__dirname,name+".cpp"),"-o",bins[name]]);
 }
 const full=path.join(tmp,"full"),input=path.join(tmp,"input"),cores=path.join(tmp,"cores");
 const [,report]=run(bins["verify-frontier-shapes"],[19,42],full);
 const maxima=report.match(/maxima((?: \d+)+)/)[1].trim().split(/\s+/).map(Number);
 assert.deepEqual(maxima,[4,4,8,8,12,12,15,15,19,19,23,23,26,26,30,30,33,33,35,37]);
 for(let u=0;u<maxima.length;u++)assert(4+2*u-maxima[u]>=2*(u%2));
 const rows=fs.readFileSync(full,"utf8").trimEnd().split("\n");
 assert.equal(rows.length,3112010);
 const cycle=new Set();
 const data=rows.map(r=>{
  const [u,m,,close]=r.split(" "),d=Number(u),sl=2*d+Number(m);
  assert(+m>=0);
  if(close==="1"&&sl<42){
   cycle.add(d+":"+sl);
   assert.equal(d%2,0);
   if(d||sl)assert(Number(m)>=5);
  }
  return r.slice(0,-2);
 });
 assert.equal(cycle.size,15);
 fs.writeFileSync(input,data.join("\n")+"\n");
 const [reported]=run(bins["verify-u19-special-stream"],[input,19,858,0,0,0,0]);
 const lower=reported.trim().split("\n").map((l,i)=>{
  const [u,c]=l.split(" ").map(Number);assert.equal(u,i);return c;
 });
 assert.deepEqual(lower,[255,8,7,10,10,14,14,18,18,22,23,27,27,31,31,35,36,39,40,44]);
 const exactEven=lower.flatMap((e,u)=>u%2===0&&e<=2*u+2?[u]:[]);
 const exactOdd=lower.flatMap((e,u)=>u%2===1&&e<=2*u+4?[u]:[]);
 assert.deepEqual(exactEven,[4,6,8]);
 assert.deepEqual(exactOdd,[3,5,7,9]);
 let total=0, runs=0;
 fs.writeFileSync(cores,"");
 for(const u of [...exactEven,...exactOdd]){
  for(let h=1;h<=u;h++){
   const [raw,check]=run(bins["verify-u19-special-core"],[input,u,h]);
   assert.match(check,/truncated 0/);
   const runsHere=raw.trim().split("\n").filter(Boolean);
   for(const row of runsHere){
    const d=+row.split(":")[1];
    assert(d>=3);
    if(u%2===1){
     assert.equal(d,4);fs.appendFileSync(cores,row+"\n");total++;
    }
   }
   runs++;
  }
 }
 assert.equal(runs,42);assert.equal(total,56);
 const [rawPairs]=run(process.execPath,[path.join(__dirname,"verify-u19-repeat-pairs.js"),input]);
 const pair=JSON.parse(rawPairs);
 assert.deepEqual(pair.pairs,[602,2630]);
 assert.deepEqual(pair.overlapHistograms.map(h=>Math.min(...Object.keys(h).map(Number))),[10,9]);
 const [out]=run(process.execPath,[path.join(__dirname,"verify-u19-path-assembly.js"),input,cores,0]);
 const result=JSON.parse(out);
 assert.equal(result.central,56);
 assert.equal(result.tries,49626);
 assert.equal(result.hits,128);
 assert.equal(result.uniqueMasks,80);
 assert.deepEqual(result.status,{impossible:80,undecided:0,covered:0});
 assert.deepEqual([result.minH,result.maxH],[6,11]);
 assert.deepEqual(result.rotorCounts,[80,0]);
 assert.deepEqual(result.reasons,{"ordinary components":80});
 console.log(JSON.stringify({lower,exactEven,exactOdd,pairs:pair.pairs,result},null,2));
 console.log("Excluded deficit 19 at length <= 5904");
}finally{fs.rmSync(tmp,{recursive:true,force:true})}
