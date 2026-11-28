"use strict";
const fs=require("node:fs"), os=require("node:os"), path=require("node:path"), assert=require("node:assert/strict");
const {spawnSync}=require("node:child_process");
const tmp=fs.mkdtempSync(path.join(os.tmpdir(),"har-u22-complete-"));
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
 for(const name of ["verify-frontier-shapes","verify-u22-core-stream","verify-u22-heavy-core","verify-u21-core"]){
  bins[name]=path.join(tmp,name);
  run(cxx,["-O3","-std=c++20",path.join(__dirname,name+".cpp"),"-o",bins[name]]);
 }
 const full=path.join(tmp,"full"),thin=path.join(tmp,"thin"),low=path.join(tmp,"low");
 const [,shapeReport]=run(bins["verify-frontier-shapes"],[22,51],full);
 const maxima=shapeReport.match(/maxima((?: \d+)+)/)[1].trim().split(/\s+/).map(Number);
 assert.deepEqual(maxima,[4,4,8,8,12,12,15,15,19,19,23,23,26,26,30,30,33,33,35,37,39,40,42]);
 for(let u=0;u<maxima.length;u++)assert(4+2*u-maxima[u]>=2*(u%2));
 const [audit]=run("awk",['$4=="1" && 2*$1+$2<51 && ($1||$2) && $2<5 {bad++} END{print NR,bad+0}',full]);
 assert.equal(audit.trim(),"39388662 0");
 const calc='function w(k){return k=="5"?0:k=="4"?4:5} ';
 const e='2*$1+$2-w(substr($3,1,1))-w(substr($3,length($3),1))';
 run("awk",[calc+e+"<=46 {print $1,$2,$3}"],full,thin);
 run("awk",[calc+"$1<=16 && "+e+"<=39 {print $1,$2,$3}"],full,low);
 const high=path.join(tmp,"high"),smallEven=path.join(tmp,"small-even");
 const count=(file)=>Number(run("awk",["END { print NR }",file])[0].trim());
 process.env.HARUHI_ROWS=String(count(thin));assert.equal(+process.env.HARUHI_ROWS,9689485);
 delete process.env.HARUHI_GOALS;
 const [,highLog]=run(bins["verify-u22-core-stream"],[thin,22,858,0,0,0,0],high);
 const c=highLog.trim().split("\n");
 assert.deepEqual(c.slice(0,23).map(x=>+x.split(" ")[1]),[255,8,7,10,10,14,14,18,18,22,23,27,27,31,31,35,36,39,40,44,44,48,49]);
 assert.deepEqual(c.slice(23).map(x=>+x.split(" ").at(-1)),[365,164,50]);
 process.env.HARUHI_ROWS=String(count(low));
 process.env.HARUHI_GOALS="2,4,6,8,10,12,14,16";
 const [,lowLog]=run(bins["verify-u22-core-stream"],[low,22,858,0,0,0,12],smallEven);
 assert.deepEqual(lowLog.trim().split("\n").slice(23).map(x=>+x.split(" ").at(-1)),[29,280,1053,2253,2852,2619,1708,798]);
 const tiny=path.join(tmp,"tiny4"),tails=path.join(tmp,"tails"),heavyRows=path.join(tmp,"heavyRows");
 run("awk",[calc+e+"<=4 {print $1,$2,$3}"],full,tiny);
 assert.equal(count(tiny),31);
 run(process.execPath,[path.join(__dirname,"verify-u22-cheap-tails.js"),tiny],tails);
 assert.equal(count(tails),29);
 const [,heavyLog]=run(bins["verify-u22-heavy-core"],[full,tails],heavyRows);
 assert.equal(heavyLog.trim(),"expensive shapes 249584 compatible tails 673654 spellings 0");
 assert.equal(fs.statSync(heavyRows).size,0);
 const odd=[];
 for(const u of [3,5,7,9,11,13,15]){
  const file=path.join(tmp,"odd");
  run("awk",["-v","u="+u,calc+"$1<=u && "+e+"<=2*u+6 {print $1,$2,$3}",full],file);
  for(let h=1;h<=u;h++){
   const [raw,log]=run(bins["verify-u21-core"],[file,u,h]);
   assert.match(log,/truncated 0/);
   odd.push(...raw.trim().split("\n").filter(x=>x&&+x.split(":")[1]<=5));
  }
 }
 assert.equal(odd.length,562);
 const cores=[...fs.readFileSync(smallEven,"utf8").trim().split("\n"),...odd,...fs.readFileSync(high,"utf8").trim().split("\n")];
 assert.equal(cores.length,12733);
 const bank=path.join(tmp,"bank");
 fs.writeFileSync(bank,cores.join("\n")+"\n");
 const pairs=path.join(tmp,"pairs"),wings=path.join(tmp,"wings");
 run("awk",["$2<=6 {print $1,$2,$3}",full],pairs);
 run("awk",["$2<=4 {print $1,$2,$3}",full],wings);
 const pp=JSON.parse(run(process.execPath,[path.join(__dirname,"verify-u22-cut-pairs.js"),pairs])[0]);
 assert.deepEqual(pp.pairs,[123092,123092]);
 assert.deepEqual(pp.minByLoss,[[27,21,10,8,3,2,1],[27,22,11,9,4,3,2]]);
 const mixed=JSON.parse(run(process.execPath,[path.join(__dirname,"verify-u22-open-assembly.js"),wings,bank,"mixed"])[0]);
 assert.deepEqual(mixed,{centerCnt:3830,counts:{},status:{},cycleProfiles:[]});
 const {labels,solveMany}=require("./verify-u22-ring.js"),seen=new Map();
 let exact=0, maxNodes=0;
 const parts=[];
 const val=(row)=>row.split(":").slice(0,2).map(Number);
 for(let d=3;d<=7;d++)parts.push([cores.filter(row=>{const [u,m]=val(row);return u<16&&m===d;}),d<=4]);
 for(let i=16;i<=22;i+=2)parts.push([cores.filter(row=>val(row)[0]===i),false]);
 for(const [rows,oriented] of parts){
  const part=path.join(tmp,"part"),profiles=path.join(tmp,"profiles");
  fs.writeFileSync(part,rows.join("\n")+"\n");process.env.HARUHI_PROFILES=profiles;
  delete process.env.HARUHI_PROGRESS;delete process.env.HARUHI_ONLY_X;
  const source=path.join(__dirname,oriented?"verify-u22-one-assembly.js":"verify-u22-open-assembly.js");
  const [raw]=run(process.execPath,["--max-old-space-size=3800",source,wings,part,"open"]);
  const res=JSON.parse(raw);
  assert.equal(res.centerCnt,rows.length);
  assert(Object.keys(res.counts).every(k=>k.startsWith("0:")));
  for(const line of fs.readFileSync(profiles,"utf8").trim().split("\n").filter(Boolean)){
   const p=JSON.parse(line);
   if(seen.has(p.key))continue;
   if(p.value.startsWith("undecided")){
    const mask=BigInt("0x"+p.key.split(":")[1]);
    const root=labels.flatMap((_,i)=>((mask>>BigInt(i))&1n)?[i]:[]);
    const r=solveMany(root,p.K,10000);
    assert.equal(r.status,"impossible");
    exact++;maxNodes=Math.max(maxNodes,r.nodes??0);
   }else assert.match(p.value,/^impossible:/);
   seen.set(p.key,p.K);
  }
  console.log(JSON.stringify({cores:rows.length, wingResults:res.counts, distinctSeen:seen.size,exact}));
 }
 assert.equal(seen.size,101460);
 assert.equal(exact,18);
 const K=Array(5).fill(0);for(const k of seen.values())K[k]++;
 assert.deepEqual(K,[89452,11122,798,88,0]);
 console.log(JSON.stringify({profiles:seen.size,rotorCounts:K,exact,maxNodes}));
 console.log("Excluded the single-component case at deficit 22; combine with the two-component replay.");
}finally{fs.rmSync(tmp,{recursive:true,force:true})}
