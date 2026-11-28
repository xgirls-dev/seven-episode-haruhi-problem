"use strict";
const fs=require("node:fs"),os=require("node:os"),path=require("node:path");
const assert=require("node:assert/strict");
const {spawnSync}=require("node:child_process");
function hasRepeat(blocks){
 let s="123456";const seen=new Set([s]);
 const keep=t=>{s=t;if(seen.has(s))return false;seen.add(s);return true};
 for(const b of blocks){
  for(let i=0;i<+b;i++)if(!keep(s.slice(1)+s[0]))return true;
  if(!keep(s.slice(2)+s[1]+s[0]))return true;
 }
 return false;
}
for(const w of ["54","44","55555"])assert(hasRepeat(w));
const shapes=(function run(nmax,lossmax){
const P=s=>s?[...s].flatMap((a,i)=>P(s.slice(0,i)+s.slice(i+1)).map(x=>a+x)):[""],W=P("123456"),ix=new Map(W.map((x,i)=>[x,i])),O=W.map(x=>ix.get(x.slice(1)+x[0])),A=W.map(x=>ix.get(x.slice(2)+x[1]+x[0]));
const vs=new Uint8Array(720),steps=[],keep=[];let best=Array(nmax+1).fill(-1),calls=0;vs[0]=1;
function f(x,u,len){calls++;let v=x;const rem=[];for(let l=0;l<=5;l++){if(l&&vs[v])break;if(l){vs[v]=1;rem.push(v)}
const d=u+5-l;if(d<=nmax){best[d]=Math.max(best[d],len);const loss=4+2*d-len;if(loss<=lossmax)keep.push({deficit:d,n:len,loss,steps:[...steps,l],start:W[0],end:W[v],closes:A[v]===0});if(!vs[A[v]]){vs[A[v]]=1;steps.push(l);f(A[v],d,len+1);steps.pop();vs[A[v]]=0}}v=O[v]}for(const v of rem)vs[v]=0}
f(0,0,0);return {calls,best,keep};})(11,30);
const weight=x=>x===0?0:x===1?4:5;
const best=Array(12).fill(-Infinity);
const rows=[];
const closures=[];
for(const s of shapes.keep){
 const u=s.deficit,m=s.loss,x=5-s.steps[0],y=5-s.steps.at(-1);
 const e=2*u+m-weight(x)-weight(y);
 assert(e>=0);
 best[u]=Math.max(best[u],3*u-e);
 if(e<=9)rows.push([u,m,s.steps.join("")].join(" "));
 if(s.closes&&2*u+m<=8)closures.push([u,m,s.steps.join("")]);
}
assert.equal(shapes.keep.length,164998);
assert.deepEqual(best,[0,3,6,6,8,8,10,10,11,11,13,13]);
assert.deepEqual(closures,[[0,0,"55555"]]);
assert.equal(rows.length,164);
const tmp=fs.mkdtempSync(path.join(os.tmpdir(),"har-endpoint-"));
function run(exe,args){
 let r;
 for(let t=0;t<=6;t++){
  r=spawnSync(exe,args.map(String),{encoding:"utf8"});
  if(r.error?.code!=="ETXTBSY"||t===6)break;
  Atomics.wait(new Int32Array(new SharedArrayBuffer(4)),0,0,50*(t+1));
 }
 if(r.error||r.status!==0)throw Error(r.error||r.stderr||("failed "+exe+", status "+r.status+", signal "+r.signal));
 return r;
}
try{
 const input=path.join(tmp,"chains"),exe=path.join(tmp,"paths");
 fs.writeFileSync(input,rows.join("\n")+"\n");
 run(process.env.CXX||"g++",["-O3","-std=c++20",path.join(__dirname,"verify-endpoint-paths.cpp"),"-o",exe]);
 const cases=[[5,858,30],[6,858,2607],[7,857,88],[7,858,303180],[8,857,14739],[8,858,24053838],[9,856,694],[9,857,1462211],[10,855,30],[10,856,73437],[11,855,2607]];
 for(const [u,r,calls] of cases){
  const res=run(exe,[input,u,r]);
  assert.equal(res.stdout.trim(),"");
  assert.match(res.stderr,new RegExp("prefixes "+calls+" bridges [0-9]+ profiles 0"));
  process.stdout.write(res.stderr);
 }
 const pos=path.join(tmp,"positive");
 run(process.env.CXX||"g++",["-O3","-std=c++20",path.join(__dirname,"verify-endpoint-overlap-paths.cpp"),"-o",pos]);
 for(const [u,r,max,expected] of [[6,858,3,1772],[7,857,1,60],[8,857,4,7858],[9,856,2,266]]){
  let seen=0;
  for(let s=1;s<=max;s++)for(let k=0;k<=s;k++){
   const res=run(pos,[input,u,r,s,k]);
   assert.equal(res.stdout.trim(),"");
   const m=res.stderr.match(/prefixes ([0-9]+) bridges [0-9]+ profiles 0/);
   assert(m);
   seen+=+m[1];
   process.stdout.write(res.stderr);
  }
  assert.equal(seen,expected);
 }
 for(const [u,r,max] of [[7,858,6],[8,858,9],[10,856,5],[11,855,3]]){
  for(let s=1;s<=max;s++)for(let k=0;k<=s;k++){
   const res=run(pos,[input,u,r,s,k]);
   assert.equal(res.stdout.trim(),"");
   assert.match(res.stderr,/profiles 0/);
   process.stdout.write(res.stderr);
  }
 }
 const mixed=path.join(tmp,"mixed");
 run(process.env.CXX||"g++",["-O3","-std=c++20",path.join(__dirname,"verify-endpoint-mixed-equality.cpp"),"-o",mixed]);
 const p=run(mixed,[0]).stdout.trim().split("\n");
 const c=run(mixed,[1]).stdout.trim().split("\n");
 assert.equal(p.length,4);
 assert.equal(c.length,1);
 assert([...p,...c].every(x=>x.startsWith("0:")));
 const more=path.join(tmp,"mixed-eight");
 run(process.env.CXX||"g++",["-O3","-std=c++20",path.join(__dirname,"verify-endpoint-mixed-eight.cpp"),"-o",more]);
 for(let s=1;s<=4;s++)for(let x=0;x<s;x++){
  for(const branch of [0,1]){
   const out=run(more,[input,4-s,x,branch]);
   assert(out.stdout.trim());
   assert(out.stdout.trim().split("\n").every(line=>line.startsWith("0:")));
   process.stdout.write(out.stderr);
  }
 }
 console.log("Unrestricted deficit bounds: >=9 through 5904, >=11 through 5902, and >=12 through 5901.");
}finally{fs.rmSync(tmp,{recursive:true,force:true})}
