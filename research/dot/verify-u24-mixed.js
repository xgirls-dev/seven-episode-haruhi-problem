"use strict";
const fs=require("node:fs"),assert=require("node:assert/strict");
const os=require("node:os"),path=require("node:path");
const {spawnSync}=require("node:child_process");
const {rings,rotors}=require("./verify-u22-ring.js");
const tmp=fs.mkdtempSync(path.join(os.tmpdir(),"haruhi-u24-mixed-"));
const p=x=>path.join(tmp,x);
function run(exe,args,out){
 const fd=out?fs.openSync(out,"w"):null;
 try{
  const r=spawnSync(exe,args.map(String),{stdio:["ignore",fd===null?"inherit":fd,"pipe"],encoding:"utf8",maxBuffer:8*1024*1024});
  process.stderr.write(r.stderr||"");
  if(r.status!==0)throw Error(r.error||r.signal||String(r.status));
  return r.stderr;
 }finally{if(fd!==null)fs.closeSync(fd);}
}
function shards(prefix,jobs){return Array.from({length:jobs},(_,i)=>prefix+"."+i);}
const bit=g=>g.reduce((m,v)=>m|(1n<<BigInt(v)),0n).toString(16);
function count(name){return fs.readFileSync(name,"utf8").trim().split("\n").filter(Boolean).length;}
try{
 const jobs=Number(process.env.HARUHI_JOBS||4);
 assert(Number.isInteger(jobs)&&jobs>=1&&jobs<=12);
 run(process.execPath,[path.join(__dirname,"verify-u24-t4-bounded.js"),"--bank",p("full")]);
 const rows=fs.readFileSync(p("full"),"utf8").trim().split("\n").map(x=>x.split(" "));
 assert(rows.every(([u,m])=>+m>=2*(+u%2)));
 for(const [exe,src] of [["ticket","verify-u23-ticket.cpp"],["cover","verify-u24-mixed-cover.cpp"],["old","verify-u22-mix-cover.cpp"]])
   run(process.env.CXX||"g++",["-O3","-std=c++17",path.join(__dirname,src),"-o",p(exe)]);
 fs.writeFileSync(p("masks"),[...rings.map(g=>"0 "+bit(g)),...rotors.map(g=>"1 "+bit(g))].join("\n")+"\n");
 function pair(U,L,base,wantPaths,wantCycles){
  fs.writeFileSync(p("bank"),rows.filter(([u,m])=>+u%2===0&&+m<=L).map(x=>x.join(" ")).join("\n")+"\n");
  for(const [mode,name,n] of [[2,"paths",wantPaths],[3,"cycles",wantCycles]]){
   const prefix=p("shard");
   run(p("ticket"),[p("bank"),U,L,base,L,0,mode,0,jobs,prefix,3]);
   run("sort",["-u",...shards(prefix,jobs)],p(name));
   assert.equal(count(p(name)),n);
  }
  const s=run(p("cover"),[p("paths"),p("cycles"),p("masks"),U,L,base],p("hits"));
  assert.equal(count(p("hits")),0);
  return s;
 }
 const control=pair(22,1,91,13537,67);
 assert.match(control,/buckets 10936 pairs 23895060 after-optimistic-and-overlap \d+ coverage 0/);
 assert.match(run(p("old"),[p("paths"),p("cycles"),p("masks")],p("old-hits")),/buckets 10936 pairs 23895060 eligible 34 coverage 0/);
 assert.equal(count(p("old-hits")),0);
 const s=pair(24,3,89,491342,1256);
 assert.match(s,/buckets 396840 pairs 1180814670 after-optimistic-and-overlap \d+ coverage 0/);
 console.log("Excluded the unmarked one-mixed-cycle branch at deficit 24.");
}finally{fs.rmSync(tmp,{recursive:true,force:true});}
