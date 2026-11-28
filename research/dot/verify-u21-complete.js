"use strict";
const fs=require("node:fs"), os=require("node:os"), path=require("node:path"), assert=require("node:assert/strict");
const {spawnSync}=require("node:child_process");
const tmp=fs.mkdtempSync(path.join(os.tmpdir(),"har-u21-complete-"));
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
 for(const name of ["verify-frontier-shapes","verify-u21-special","verify-u21-core"]){
  bins[name]=path.join(tmp,name);
  run(cxx,["-O3","-std=c++20",path.join(__dirname,name+".cpp"),"-o",bins[name]]);
 }
 const full=path.join(tmp,"full"),input=path.join(tmp,"input"),cores=path.join(tmp,"cores");
 const [,shapeReport]=run(bins["verify-frontier-shapes"],[21,48],full);
 const maxima=shapeReport.match(/maxima((?: \d+)+)/)[1].trim().split(/\s+/).map(Number);
 assert.deepEqual(maxima,[4,4,8,8,12,12,15,15,19,19,23,23,26,26,30,30,33,33,35,37,39,40]);
 for(let u=0;u<maxima.length;u++)assert(4+2*u-maxima[u]>=2*(u%2));
 const [audit]=run("awk",['$4=="1" && 2*$1+$2<48 {pairs[$1":"2*$1+$2]=1; if (($1||$2)&&$2<5) bad++; if($1%2) odd++} END{for(p in pairs)n++; print NR,n,bad+0,odd+0}',full]);
 assert.equal(audit.trim(),"17012578 30 0 0");
 run("cut",["-d"," ","-f1-3",full],input);
 process.env.HARUHI_ROWS="17012578";
 const high=path.join(tmp,"high");
 const [,marks]=run(bins["verify-u21-special"],[input,21,858,0,0,0,0],high);
 const report=marks.trim().split("\n");
 const lower=report.slice(0,22).map((l,i)=>{const [u,c]=l.split(" ").map(Number);assert.equal(u,i);return c;});
 assert.deepEqual(lower,[255,8,7,10,10,14,14,18,18,22,23,27,27,31,31,35,36,39,40,44,44,48]);
 assert.deepEqual(report.slice(22),["core 17 visits 267 tests 22875 spellings 36","core 19 visits 126 tests 15062 spellings 8","core 21 visits 32 tests 6265 spellings 0"]);
 fs.writeFileSync(cores,"");
 let runs=0,total=0;
 const add=(raw,high=false)=>{
  for(const row of raw.trim().split("\n").filter(Boolean)){
   const [u,e]=row.split(":").map(Number);
   assert(e>=3+(u%2)&&e<=(u%2?6:4));
   if(high)assert.equal(e,6);
   fs.appendFileSync(cores,row+"\n");total++;
  }
 };
 for(let u=1;u<=16;u++){
  const tiny=path.join(tmp,"small"),cap=2*u+(u%2?6:4);
  run("awk",["-v","u="+u,"-v","cap="+cap,'function w(k){return k=="5"?0:k=="4"?4:5} $1<=u && 2*$1+$2-w(substr($3,1,1))-w(substr($3,length($3),1))<=cap',input],tiny);
  for(let h=1;h<=u;h++){
   const [rows,check]=run(bins["verify-u21-core"],[tiny,u,h]);
   assert.match(check,/truncated 0/);add(rows);runs++;
  }
 }
 assert.equal(runs,136);assert.equal(total,3002);
 add(fs.readFileSync(high,"utf8"),true);
 assert.equal(total,3046);
 const pairInput=path.join(tmp,"pairs"),wingInput=path.join(tmp,"wings");
 run("awk",["$2<=5",input],pairInput);
 run("awk",["$2<=3",input],wingInput);
 const [rawPairs]=run(process.execPath,[path.join(__dirname,"verify-u21-pairs.js"),pairInput]);
 const p=JSON.parse(rawPairs);
 assert.deepEqual(p.pairs,[36443,36443]);
 assert.deepEqual(p.overlapHistograms.map(h=>Math.min(...Object.keys(h).map(Number))),[2,3]);
 const assemble=path.join(__dirname,"verify-u21-assembly.js");
 const [mixed]=run(process.execPath,[assemble,wingInput,cores,"mixed"]);
 assert.deepEqual(JSON.parse(mixed),{centerCnt:816,counts:{},status:{},cycleProfiles:[]});
 const [open]=run(process.execPath,[assemble,wingInput,cores,"open"]);
 const result=JSON.parse(open);
 assert.equal(result.centerCnt,3046);
 assert.deepEqual(result.counts,{"0:raw":21414286,"0:physical":24420,"0:0:codes":23630,"0:1:codes":790});
 assert.deepEqual(result.status,{"impossible:ordinary components":14512,"impossible:forest":626});
 assert.deepEqual(result.cycleProfiles,[]);
 console.log(JSON.stringify({lower,cores:total,pairs:p.pairs,mixed:JSON.parse(mixed),open:result}));
 console.log("Excluded deficit 21 at length <= 5904");
}finally{fs.rmSync(tmp,{recursive:true,force:true})}
