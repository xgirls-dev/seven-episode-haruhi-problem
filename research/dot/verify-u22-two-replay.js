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
 if(process.argv.includes("--cheap")){
  const [,highLower]=run(bins["verify-u22-special-lower"],[thin,22,858,0,0,0,0]);
  assert.equal(highLower.trim().split("\n").at(-1),"22 49");
  const tiny=path.join(tmp,"tiny4"),tails=path.join(tmp,"tails"),heavy=path.join(tmp,"heavy"),heavyProfiles=path.join(tmp,"heavyProfiles");
  run("awk",['function w(k){return k=="5"?0:k=="4"?4:5} 2*$1+$2-w(substr($3,1,1))-w(substr($3,length($3),1))<=4',thin],tiny);
  assert.equal(fs.readFileSync(tiny,"utf8").trim().split("\n").length,31);
  run(process.execPath,[path.join(__dirname,"verify-u22-cheap-tails.js"),tiny],tails);
  assert.equal(fs.readFileSync(tails,"utf8").trim().split("\n").length,29);
  run(cxx,["-O3","-std=c++20",path.join(__dirname,"verify-u22-heavy-core.cpp"),"-o",heavy]);
  const [,h]=run(heavy,[full,tails],heavyProfiles);
  assert.equal(h.trim(),"expensive shapes 249584 compatible tails 673654 spellings 0");
  assert.equal(fs.statSync(heavyProfiles).size,0);
  const [control]=run(process.execPath,[path.join(__dirname,"verify-u22-ring.js"),"--self-test",path.resolve(__dirname,"../../witness/teodorescu-5905.txt")]);
  process.stdout.write(control);
  const wing4=path.join(tmp,"wing4");
  run("awk",["$2<=4 {print $1,$2,$3}",full],wing4);
  const cheap=path.join(tmp,"cheap");
  run("awk",["-F:","$2==3",cores],cheap);
  const [raw]=run(process.execPath,["--max-old-space-size=3800",path.join(__dirname,"verify-u22-one-assembly.js"),wing4,cheap,"open"]);
  const res=JSON.parse(raw);
  assert.deepEqual(res,{centerCnt:29,counts:{"0:raw":104187307,"0:physical":18832,"0:0:codes":16120,"0:1:codes":2344,"0:2:codes":364,"0:3:codes":4},status:{"impossible:uncovered class":14225,"impossible:forest":6},cycleProfiles:[]});
  console.log(JSON.stringify(res));
  const odd=path.join(tmp,"odd"),delta4=path.join(tmp,"delta4");
  run(cxx,["-O3","-std=c++20",path.join(__dirname,"verify-u19-special-core.cpp"),"-o",odd]);
  run("awk",["-F:","$2==4",cores],delta4);
  let oddCount=0;
  for(const u of [3,5,7,9]){
   const small=path.join(tmp,"small-odd");
   run("awk",["-v","u="+u,'function w(k){return k=="5"?0:k=="4"?4:5} $1<=u && 2*$1+$2-w(substr($3,1,1))-w(substr($3,length($3),1))<=2*u+4',thin],small);
   for(let j=1;j<=u;j++){
    const [cores,log]=run(odd,[small,u,j]);
    assert.match(log,/truncated 0/);
    for(const row of cores.trim().split("\n").filter(Boolean)){
     assert.equal(+row.split(":")[1],4);fs.appendFileSync(delta4,row+"\n");oddCount++;
    }
   }
  }
  assert.equal(oddCount,56);
  const [open4]=run(process.execPath,["--max-old-space-size=3800",path.join(__dirname,"verify-u22-one-assembly.js"),wing4,delta4,"open"]);
  const m=JSON.parse(open4);
  assert.deepEqual(m,{centerCnt:281,counts:{"0:raw":123847111,"0:physical":42034,"0:0:codes":34927,"0:1:codes":6255,"0:2:codes":690,"0:3:codes":162},status:{"impossible:uncovered class":29646,"impossible:forest":34,"impossible:ordinary components":28},cycleProfiles:[]});
  const both=path.join(tmp,"both");
  fs.writeFileSync(both,fs.readFileSync(cheap,"utf8")+fs.readFileSync(delta4,"utf8"));
  const [mixed]=run(process.execPath,[path.join(__dirname,"verify-u22-one-assembly.js"),wing4,both,"mixed"]);
  assert.deepEqual(JSON.parse(mixed),{centerCnt:310,counts:{},status:{},cycleProfiles:[]});
  console.log(JSON.stringify(m));
  console.log("Excluded one surviving special component through excess four at deficit 22.");
 }
} finally {fs.rmSync(tmp,{recursive:true,force:true})}
