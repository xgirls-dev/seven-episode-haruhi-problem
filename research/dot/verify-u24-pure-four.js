"use strict";
const fs=require("node:fs"),assert=require("node:assert/strict");
const os=require("node:os"),path=require("node:path");
const {spawnSync}=require("node:child_process");
const {rings,rotors,pathFrom,labels,solveMany}=require("./verify-u22-ring.js");
const rows=s=>s.trim().split("\n").filter(Boolean);
const mask=g=>g.reduce((m,v)=>m|(1n<<BigInt(v)),0n).toString(16);
function* perms(s,t=""){if(!s)yield t;else for(let i=0;i<s.length;i++)yield* perms(s.slice(0,i)+s.slice(i+1),t+s[i]);}
const tmp=fs.mkdtempSync(path.join(os.tmpdir(),"haruhi-u24-pure-four-"));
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
try{
 const K=Number(process.argv[2]||4);
 assert(K===2||K===3||K===4);
 const M=9-K,C=96-7*K;
 const jobs=Number(process.env.HARUHI_JOBS||6);
 assert(Number.isInteger(jobs)&&jobs>=1&&jobs<=12);
 for(const [exe,src] of [["shapes","verify-u22-shapes.cpp"],["stitch","verify-u24-bank9.cpp"],["ticket","verify-u23-ticket.cpp"],["cover","verify-u22-cover.cpp"],["fill","verify-u22-fill.cpp"]])
  run(process.env.CXX||"g++",["-O3","-std=c++20",path.join(__dirname,src),"-o",p(exe)]);
 run(p("shapes"),[14,14],p("halves"));
 assert.match(run(p("stitch"),[p("halves")],p("high")),/halves 530866 retained 530586 pairs 138596743 disjoint 164867 words 12601/);
 run(p("shapes"),[19,9],p("direct"));
 const direct=rows(fs.readFileSync(p("direct"),"utf8")).map(s=>s.split(" ").slice(0,3).join(" "));
 const low=direct.filter(s=>+s.split(" ")[0]<=18),high=rows(fs.readFileSync(p("high"),"utf8"));
 assert.deepEqual(new Set(high.filter(s=>s.startsWith("19 "))),new Set(direct.filter(s=>s.startsWith("19 "))));
 assert.equal(low.length,62304);assert.equal(high.length,12601);
 const bank=[...low,...high];
 assert.equal(new Set(bank).size,74905);
 assert(bank.every(s=>{const [u,m]=s.split(" ").map(Number);return m>=2*(u%2);}));
 fs.writeFileSync(p("bank"),bank.filter(s=>{const [u,m]=s.split(" ").map(Number);return m<=M&&(!(u%2)||m<=M-2);}).join("\n")+"\n");
 assert.equal(rows(fs.readFileSync(p("bank"),"utf8")).length,({2:6547,3:2454,4:889})[K]);
 const pre=p("shard");
 run(p("ticket"),[p("bank"),24,M,C,0,0,0,0,jobs,pre,3]);
 run("sort",["-u",...Array.from({length:jobs},(_,i)=>pre+"."+i)],p("profiles"));
 const profiles=rows(fs.readFileSync(p("profiles"),"utf8"));
 assert.equal(profiles.length,({2:159217,3:24268,4:3777})[K]);
 fs.writeFileSync(p("tagged"),profiles.map(s=>{assert(s.startsWith("0:0:"));return s.replace(/^0:0:/,"0:"+K+":");}).join("\n")+"\n");
 // The existing cover executable requires its full three-species
 // control catalogue; the nonrotor species is disabled in this run.
 const controls=new Set([...perms("1234567")].map(s=>mask(pathFrom([[-1,"3555355535553555"]],s).ids)));
 assert.equal(controls.size,1260);
 const cycles=[...rings.map(g=>"0 "+mask(g)),...rotors.map(g=>"1 "+mask(g)),...[...controls].map(h=>"2 "+h)];
 assert.equal(cycles.length,2604);
 fs.writeFileSync(p("cycles"),cycles.join("\n")+"\n");
 const summary=run(p("cover"),[p("cycles"),p("tagged"),96,0],p("hits"));
 const hits=rows(fs.readFileSync(p("hits"),"utf8")).length;
 assert.equal(summary.trim(),[0,K,profiles.length,hits].join(" "));
 assert.equal(hits,({2:54,3:4,4:0})[K]);
 if(K===2){
  const depths=Array(14).fill(0),counts=Array(14).fill(0);
  for(const row of profiles)depths[+row.split(":")[2]]++;
  for(const row of rows(fs.readFileSync(p("hits"),"utf8")))counts[+row.split(":")[2]]++;
  assert.deepEqual(depths,[14,254,2547,9075,19926,31932,36674,30267,18037,6972,2347,1096,76,0]);
  assert.deepEqual(counts,[8,8,24,12,0,2,0,0,0,0,0,0,0,0]);
 }
 if(hits){
  run(p("fill"),[p("cycles"),p("hits"),96,0],p("exact"));
  assert.equal(fs.readFileSync(p("exact"),"utf8").trim(),K===2?"2 54 1153 313":"3 4 15 5");
  for(const row of rows(fs.readFileSync(p("hits"),"utf8"))){
   const h=BigInt("0x"+row.split(":")[3]);
   const ids=labels.map((_,i)=>i).filter(i=>h&(1n<<BigInt(i)));
   assert.equal(solveMany(ids,K,1000000).status,"impossible");
  }
 }
 console.log("Excluded all "+K+"-rotor profiles in the remaining unmarked deficit-24 branch.");
}finally{fs.rmSync(tmp,{recursive:true,force:true});}
