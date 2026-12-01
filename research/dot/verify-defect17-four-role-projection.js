"use strict";
const fs=require("node:fs"),path=require("node:path"),cp=require("node:child_process"),A=require("node:assert/strict"),crypto=require("node:crypto");
const old=require("./read-defect17-quadruple-bank-692.js")(),base=require("./verify-defect17-exact-shortfall.js"),wish=require("./defect17-four-role-witness-599.json");
const {bank}=require("./read-defect17-cached-pair-matrix.js")();
const [d,r,chain,bin,high,out]=process.argv.slice(2);A.ok(d&&r&&chain&&bin&&high&&out);
const {D,scope}=base.prepare(d,r),cap0=scope.cap[0];
A.equal(crypto.createHash("sha256").update(fs.readFileSync(high)).digest("hex"),old.sha);
fs.mkdirSync(out,{recursive:true});
const f=x=>path.resolve(out,x),spec=f("spec.json"),cap=f("zero-cap.txt");
fs.writeFileSync(spec,JSON.stringify({D,P:scope.P}));fs.writeFileSync(cap,cap0.length+" "+cap0.join(" ")+"\n");
const env={...process.env};delete env.HARUHI_ALL_RELABELS_CONTROL;delete env.HARUHI_FIRST_WITNESS_ONLY;
function run(cmd,args,settings={}){
 const z=cp.spawnSync(cmd,args,{encoding:"utf8",maxBuffer:64<<20,env:{...env,...settings}});
 if(z.error)throw z.error;A.equal(z.status,0,z.stderr);return z.stdout.trimEnd();
}
const data=wish.parts.map(z=>{
 const j=JSON.parse(run(process.execPath,[path.join(__dirname,"verify-defect17-native-role-lost.js"),spec,String(z.id),"0",chain,cap]));
 const {body,...m}=j;A.deepEqual(m,bank.find(x=>x.id===z.id));A.ok(body[z.template]);return {id:z.id,size:z.size,body:body[z.template]};
});
const small=f("positive.txt");fs.writeFileSync(small,["1","0",...data.flatMap((x,i)=>[i+" "+x.size+" 1",x.body])].join("\n")+"\n");
const P=[];function perm(a,b){if(!b.length){P.push(a);return;}for(let i=0;i<b.length;i++)perm(a+b[i],b.slice(0,i)+b.slice(i+1));}perm("","0123456");
const C=P.filter(p=>p[0]==="0");A.equal(C.length,720);
let report=null,previous=null;
for(const mode of ["bits","literal"]){
 const rows=run(path.resolve(bin),[path.resolve(high),mode]).split("\n");A.equal(rows.length,440);
 if(previous)A.deepEqual(previous,rows);previous=rows;
 const totals=[0,0,0,0];
 for(const [i,l]of rows.entries()){
  const x=l.split(" "),y=old.results[i].split(" ");
  A.equal(x.length,19);A.deepEqual(x.slice(0,10),y.slice(0,10));A.deepEqual(x.slice(12),Array(7).fill("-1"));
  totals[0]+=+y[9];totals[1]+=+y[10];totals[2]+=+x[10];totals[3]+=+x[11];
 }
 A.deepEqual(totals,[125,630000,253,0]);report=totals;
 for(const brute of [false,true]){
  const a=run(path.resolve(bin),[small,mode],brute?{HARUHI_FIRST_WITNESS_ONLY:"1",HARUHI_ALL_RELABELS_CONTROL:"1"}:{HARUHI_FIRST_WITNESS_ONLY:"1"}).split(" ");
  A.deepEqual(a.slice(0,3),["CASE","0","599"]);
  const [w0,w1,t0,w2,w3,t1,t2]=a.slice(12).map(Number);
  A.deepEqual([w0,w1,w2,w3],[0,0,0,0]);A.ok([t0,t1,t2].every(t=>Number.isSafeInteger(t)&&t>=0&&t<5040));
  const comp=[P[0],P[t0],P[t2],[...P[t1]].map(c=>P[t2][+c]).join("")],used=new Set();
  for(const [i,v]of data.entries())for(const b of v.body.split(" ")){
   const s=[...C[+b]].map(c=>comp[i][+c]).join(""),j=s.indexOf("0"),k=s.slice(j)+s.slice(0,j);
   A.ok(!used.has(k));used.add(k);
  }
  A.equal(used.size,599);
 }
}
console.log(JSON.stringify({negativeControls:440,coarseCandidates:report[0],oldRelativeTests:report[1],newPartialMaps:report[2],newFullMaps:report[3],positiveControls:4,load:599}));
