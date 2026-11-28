"use strict";
const fs=require("node:fs"),assert=require("node:assert/strict");
const os=require("node:os"),path=require("node:path");
const {execFileSync}=require("node:child_process");
const {labels,rings,rotors,pathFrom}=require("./verify-u22-ring.js");
const N=720, all=(1n<<720n)-1n, bit=i=>1n<<BigInt(i);
const mask=g=>g.reduce((m,i)=>m|bit(i),0n);
const catalogue=[...rings.map(g=>({g,m:mask(g),k:0})),...rotors.map(g=>({g,m:mask(g),k:1}))];
function excess(b){if(!b)return 0;b&=b-1n;if(!b)return 0;b&=b-1n;return b?2:1;}
function eligible(root,K,C,budget){
 let ordinary=0n;
 const base=[], extra=[];
 for(const t of catalogue){
  if(t.k?!K:!C)continue;
  const e=excess(root&t.m);
  if(!e){ordinary|=t.m;base.push(t);}
  else if(e===1&&budget)extra.push(t);
 }
 const missing=all^(root|ordinary);
 if(missing&&!extra.some(t=>(t.m&missing)===missing))return null;
 return base.concat(extra);
}
function check(K,input,maxDepth){
 const seen=new Set(),traces=[0,0],profiles=[0,0],supported=[0,0];
 const shallow=new Set();
 for(const line of input.trim().split("\n").filter(Boolean)){
  const [k,f,h,s]=line.split(":");assert.equal(+k,K);const r=Number(f);
  assert(r===0||r===1);
  const route=s.split(";").map(x=>{const [a,b]=x.split(",");return [+a,b];});
  const D=route.length-1,C=89-6*D-7*K;
  assert(D>=1&&D<=maxDepth&&C>=0&&route[0][0]===-1);
  assert(route.slice(1).every(([a])=>a>=0&&a<8));
  let u=0,m=0;
  for(const [,w] of route){const x=[...w].reduce((s,c)=>s+5-Number(c),0);u+=x;m+=5+2*x-w.length;}
  assert.equal(u,24);assert.equal(m,3-K);
  const {ids,edges}=pathFrom(route);
  assert.equal(ids.length+r,edges.length+1);
  assert.equal(ids.length+r,276+30*D+6*K);
  const M=mask(ids);assert.equal(M,BigInt("0x"+h));
  if(D<=6)shallow.add([r,0,D,h].join(":"));
  traces[r]++;
  const key=r+":"+h;
  if(seen.has(key))continue;
  seen.add(key);profiles[r]++;
  const cand=eligible(M,K,C,1-r);
  if(cand===null)continue;
  supported[r]++;

 }
 return {K,traces,profiles,supported,shallow};
}

const tmp=fs.mkdtempSync(path.join(os.tmpdir(),"haruhi-u24-repeat-"));
const p=x=>path.join(tmp,x);
function run(exe,args){
 return execFileSync(exe,args.map(String),{stdio:["ignore","inherit","inherit"]});
}
try{
 const jobs=Number(process.env.HARUHI_JOBS||4);
 assert(Number.isInteger(jobs)&&jobs>=1&&jobs<=12);
 run(process.execPath,[path.join(__dirname,"verify-u24-t4-bounded.js"),"--bank",p("bank")]);
 for(const [exe,source] of [["repeat","verify-u24-repeat.cpp"],["legacy","verify-u23-ticket.cpp"]])
   run(process.env.CXX||"g++",["-O3","-std=c++17",path.join(__dirname,source),"-o",p(exe)]);
 const want=[[[232,8],[60,2]],[[6,0],[5,0]],[[0,0],[0,0]],[[0,0],[0,0]]];
 for(let k=0;k<=3;k++){
  const D=Math.floor((89-7*k)/6);
  run(p("repeat"),[p("bank"),1,D,jobs,p("rows"),k]);
  const input=Array.from({length:jobs},(_,i)=>fs.readFileSync(p("rows")+"."+i,"utf8")).join("");
  const {shallow,...stats}=check(k,input,D);
  assert.deepEqual([stats.traces,stats.profiles],want[k]);
  assert.deepEqual(stats.supported,[0,0]);
  if(k===0){
   fs.writeFileSync(p("legacy-bank"),fs.readFileSync(p("bank"),"utf8").trim().split("\n").filter(row=>Number(row.split(" ")[1])<=3).join("\n")+"\n");
   run(p("legacy"),[p("legacy-bank"),24,3,36,0,0,1,0,1,p("control"),3]);
   const control=new Set(fs.readFileSync(p("control")+".0","utf8").trim().split("\n"));
   assert.equal(shallow.size,22);
   assert.deepEqual(control,shallow);
  }
  console.log(JSON.stringify(stats));
 }
}finally{fs.rmSync(tmp,{recursive:true,force:true});}
