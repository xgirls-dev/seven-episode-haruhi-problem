"use strict";
const fs=require("node:fs"), os=require("node:os"), path=require("node:path"), assert=require("node:assert/strict");
const {spawnSync}=require("node:child_process"),{labels,pathFrom}=require("./verify-u22-ring.js");
const temp=fs.mkdtempSync(path.join(os.tmpdir(),"haruhi-three-"));
function run(cmd,args=[],env=process.env){
 const r=spawnSync(cmd,args,{env,encoding:"utf8",maxBuffer:32*1024*1024});
 if(r.error||r.status!==0)throw Error(r.error||r.stderr||String(r.status));
 return r;
}
const p=x=>path.join(temp,x);
const build=(file,out)=>run(process.env.CXX||"g++",["-std=c++20","-O3",path.join(__dirname,file+".cpp"),"-o",p(out)]);
function fields(stdout){return stdout.trim().split("\n").filter(Boolean).map(x=>x.split(" "));}
try{
 build("verify-frontier-shapes","frontier");
 build("verify-u22-shapes","shapes");
 build("verify-u23-core","core");
 build("verify-u24-three","three");
 const w=k=>k==="5"?0:k==="4"?4:5;
 const raw=fields(run(p("frontier"),["14","31"]).stdout);
 const low=raw.filter(([u,m,s])=>2*+u+ +m-w(s[0])-w(s.at(-1))<=31);
 assert.equal(low.length,128840);
 fs.writeFileSync(p("low"),low.map(x=>x.slice(0,3).join(" ")).join("\n")+"\n");
 const a=run(p("core"),[p("low"),"24","858","0","0","10","26"],{
  ...process.env,HARUHI_ROWS:String(low.length),HARUHI_GOALS:"2,4,6,8,10,12,14"
 });
 const cs=new Set(),hist={};
 for(const s of a.stdout.trim().split("\n")){
  const [u,d,h,r]=s.split(":");
  if(+u%2||+d!==3)continue;
  const q=pathFrom(r.split(";").filter(Boolean).map(x=>{const [k,word]=x.split(",");return [+k,word]}));
  const b=q.ids.reduce((m,i)=>m|(1n<<BigInt(i)),0n);assert.equal(b,BigInt("0x"+h));
  const k=[+u,b.toString(16),q.tail].join(" ");
  if(!cs.has(k))hist[u]=(hist[u]||0)+1;
  cs.add(k);
 }
 assert.deepEqual(hist,{2:4,4:10,6:12,8:3});
 fs.writeFileSync(p("cores"),[...cs].join("\n")+"\n");
 const neutral=fields(run(p("shapes"),["18","0"]).stdout).filter(([,m])=>m==="0");
 fs.writeFileSync(p("neutral"),neutral.map(x=>x.slice(0,3).join(" ")).join("\n")+"\n");
 const t=run(p("three"),[p("neutral"),p("cores")]);
 assert.equal(t.stdout,"");
 assert.match(t.stderr,/nuclei 29 pairs 327393 disjoint 0 distinct 0 support 0\s*$/);
 console.log(t.stderr.trim().split("\n").at(-1));
 console.log("Excluded the three-core branch at deficit 24 and length <= 5904.");
}finally{fs.rmSync(temp,{recursive:true,force:true})}
