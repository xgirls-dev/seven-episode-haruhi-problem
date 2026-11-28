"use strict";
const fs=require("node:fs"), os=require("node:os"), path=require("node:path"), assert=require("node:assert/strict");
const {spawnSync}=require("node:child_process");
const tmp=fs.mkdtempSync(path.join(os.tmpdir(),"har-u20-complete-"));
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
 const [control]=run(process.execPath,[path.join(__dirname,"verify-u20-ring.js"),"--self-test",path.resolve(__dirname,"../../witness/teodorescu-5905.txt")]);
 process.stdout.write(control);
 for(const name of ["verify-frontier-shapes","verify-u20-special","verify-u20-core"]){
  bins[name]=path.join(tmp,name);
  run(cxx,["-O3","-std=c++20",path.join(__dirname,name+".cpp"),"-o",bins[name]]);
 }
 const full=path.join(tmp,"full"),input=path.join(tmp,"input"),cores=path.join(tmp,"cores");
 const [,shapeReport]=run(bins["verify-frontier-shapes"],[20,45],full);
 const maxima=shapeReport.match(/maxima((?: \d+)+)/)[1].trim().split(/\s+/).map(Number);
 assert.deepEqual(maxima,[4,4,8,8,12,12,15,15,19,19,23,23,26,26,30,30,33,33,35,37,39]);
 for(let u=0;u<maxima.length;u++)assert(4+2*u-maxima[u]>=2*(u%2));
 const [audit]=run("awk",['$4=="1" && 2*$1+$2<45 {pairs[$1":"2*$1+$2]=1; if (($1||$2)&&$2<5) bad++} END{for(p in pairs)n++; print NR,n,bad+0}',full]);
 assert.equal(audit.trim(),"7303556 22 0");
 run("cut",["-d"," ","-f1-3",full],input);
 const high=path.join(tmp,"high");
 const [,marks]=run(bins["verify-u20-special"],[input,20,858,0,0,0,0],high);
 const report=marks.trim().split("\n");
 const lower=report.slice(0,21).map((l,i)=>{const [u,c]=l.split(" ").map(Number);assert.equal(u,i);return c;});
 assert.deepEqual(lower,[255,8,7,10,10,14,14,18,18,22,23,27,27,31,31,35,36,39,40,44,44]);
 assert.deepEqual(report.slice(21),["core 18 visits 106 tests 6063 spellings 18","core 20 visits 56 tests 4028 spellings 6"]);
 fs.writeFileSync(cores,"");
 let runs=0,total=0;
 const add=(raw,high=false)=>{
  for(const row of raw.trim().split("\n").filter(Boolean)){
   const [u,e]=row.split(":").map(Number);assert(u%2===0&&e>=3&&e<=5);
   if(high)assert.equal(e,5);
   fs.appendFileSync(cores,row+"\n");total++;
  }
 };
 for(const u of [2,4,6,8,10,12,14,16]){
  const tiny=path.join(tmp,"small");
  run("awk",["-v","u="+u,'function w(k){return k=="5"?0:k=="4"?4:5} $1<=u && 2*$1+$2-w(substr($3,1,1))-w(substr($3,length($3),1))<=2*u+5',input],tiny);
  for(let h=1;h<=u;h++){
   const [rows,check]=run(bins["verify-u20-core"],[tiny,u,h]);
   assert.match(check,/truncated 0/);add(rows);runs++;
  }
 }
 assert.equal(runs,72);assert.equal(total,958);
 add(fs.readFileSync(high,"utf8"),true);
 assert.equal(total,982);
 const pairInput=path.join(tmp,"pairs"),wingInput=path.join(tmp,"wings");
 run("awk",["$2<=5",input],pairInput);
 run("awk",["$2<=2",input],wingInput);
 const [rawPairs]=run(process.execPath,[path.join(__dirname,"verify-u20-pairs.js"),pairInput]);
 const p=JSON.parse(rawPairs);
 assert.deepEqual(p.pairs,[35719,35719]);
 assert.deepEqual(p.overlapHistograms.map(h=>Math.min(...Object.keys(h).map(Number))),[2,3]);
 const assemble=path.join(__dirname,"verify-u20-assembly.js");
 const [mixed]=run(process.execPath,[assemble,wingInput,cores,"mixed"]);
 assert.deepEqual(JSON.parse(mixed),{centerCnt:254,counts:{},status:{},cycleProfiles:[]});
 const [open]=run(process.execPath,[assemble,wingInput,cores,"open"]);
 const result=JSON.parse(open);
 assert.equal(result.centerCnt,982);
 assert.deepEqual(result.counts,{"0:raw":8656449,"0:physical":11766,"0:0:codes":10816,"0:1:codes":930,"0:2:codes":20});
 assert.deepEqual(result.status,{"impossible:ordinary components":6809,"impossible:forest":668,"impossible:uncovered class":14});
 console.log(JSON.stringify({lower,cores:total,pairs:p.pairs,mixed:JSON.parse(mixed),open:result}));
 console.log("Excluded deficit 20 at length <= 5904");
}finally{fs.rmSync(tmp,{recursive:true,force:true})}
