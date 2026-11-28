"use strict";
const fs=require("node:fs"), os=require("node:os"), path=require("node:path"), assert=require("node:assert/strict");
const {spawnSync}=require("node:child_process");
const tmp=fs.mkdtempSync(path.join(os.tmpdir(),"har-u22-two-"));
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
 for(const name of ["verify-frontier-shapes","verify-u22-special-lower","verify-u20-core"]){
  bins[name]=path.join(tmp,name);
  run(cxx,["-O3","-std=c++20",path.join(__dirname,name+".cpp"),"-o",bins[name]]);
 }
 const full=path.join(tmp,"full"),thin=path.join(tmp,"thin"),cores=path.join(tmp,"cores");
 const [,shapeReport]=run(bins["verify-frontier-shapes"],[22,51],full);
 const maxima=shapeReport.match(/maxima((?: \d+)+)/)[1].trim().split(/\s+/).map(Number);
 assert.deepEqual(maxima,[4,4,8,8,12,12,15,15,19,19,23,23,26,26,30,30,33,33,35,37,39,40,42]);
 for(let u=0;u<maxima.length;u++)assert(4+2*u-maxima[u]>=2*(u%2));
 const [audit]=run("awk",['$4=="1" && 2*$1+$2<51 && ($1||$2) && $2<5 {bad++} END{print NR,bad+0}',full]);
 assert.equal(audit.trim(),"39388662 0");
 run("awk",['function w(k){return k=="5"?0:k=="4"?4:5} 2*$1+$2-w(substr($3,1,1))-w(substr($3,length($3),1))<=46 {print $1,$2,$3}',full],thin);
 process.env.HARUHI_ROWS="9689485";
 const [,lower]=run(bins["verify-u22-special-lower"],[thin,22,858,0,0,0,5]);
 assert.equal(lower.trim().split("\n").at(-1),"22 255");
 fs.writeFileSync(cores,"");
 let total=0;
 for(const u of [2,4,6,8,10,12,14,16]){
  const tiny=path.join(tmp,"small");
  run("awk",["-v","u="+u,'function w(k){return k=="5"?0:k=="4"?4:5} $1<=u && 2*$1+$2-w(substr($3,1,1))-w(substr($3,length($3),1))<=2*u+5',thin],tiny);
  for(let h=1;h<=u;h++){
   const [raw,check]=run(bins["verify-u20-core"],[tiny,u,h]);
   assert.match(check,/truncated 0/);
   for(const row of raw.trim().split("\n").filter(Boolean)){
    const e=+row.split(":")[1];assert(e>=3);
    if(e<=4){fs.appendFileSync(cores,row+"\n");total++;}
   }
  }
 }
 assert.equal(total,254);
 const pairInput=path.join(tmp,"pairs"),wingInput=path.join(tmp,"wings");
 run("awk",["$2<=6 {print $1,$2,$3}",full],pairInput);
 run("awk",["$2<=1 {print $1,$2,$3}",full],wingInput);
 const [rawPairs]=run(process.execPath,[path.join(__dirname,"verify-u22-cut-pairs.js"),pairInput]);
 const p=JSON.parse(rawPairs);
 assert.deepEqual(p.pairs,[123092,123092]);
 assert.deepEqual(p.minByLoss,[[27,21,10,8,3,2,1],[27,22,11,9,4,3,2]]);
 const [raw]=run(process.execPath,[path.join(__dirname,"verify-u22-two-assembly.js"),wingInput,cores]);
 const result=JSON.parse(raw);
 assert.deepEqual(result,{cores:254,extensions:0,mixedRaw:0,paths:{"0:bodies":50669,"0:matches":14402,"0:physical":1438},masks:983,status:{"impossible:ordinary components":968,"impossible:forest":15}});
 console.log(JSON.stringify(result));
 console.log("Excluded two surviving special components at deficit 22; the single-component case remains open.");
} finally {fs.rmSync(tmp,{recursive:true,force:true})}
