"use strict";
const fs=require("node:fs"),path=require("node:path"),cp=require("node:child_process"),A=require("node:assert/strict");
const prev=require("./verify-defect17-exact-shortfall.js"),{bank}=require("./read-defect17-cached-pair-matrix.js")();
const m=require("./defect17-four-role-witness-600.json");
const [d,r,chain,out]=process.argv.slice(2);A.ok(d&&r&&chain&&out);
const {D,scope}=prev.prepare(d,r),c=scope.cap[0];
fs.mkdirSync(out,{recursive:true});
const f=x=>path.resolve(out,x),spec=f("spec.json"),cap=f("zero-cap.txt");
fs.writeFileSync(spec,JSON.stringify({D,P:scope.P}));fs.writeFileSync(cap,c.length+" "+c.join(" ")+"\n");
const P=[],bank0=new Map(bank.map(x=>[x.id,x]));
function gen(a,b){if(!b.length){P.push(a);return;}for(let i=0;i<b.length;i++)gen(a+b[i],b.slice(0,i)+b.slice(i+1));}
gen("","0123456");A.equal(P.length,5040);
const Q=P.filter(p=>p[0]==="0"),roles=new Map(),own=new Set();
function get(id){
 if(roles.has(id))return roles.get(id);
 const t=cp.spawnSync(process.execPath,[path.join(__dirname,"verify-defect17-native-role-lost.js"),spec,String(id),"0",chain,cap],{encoding:"utf8",maxBuffer:64<<20});
 if(t.error)throw t.error;A.equal(t.status,0,t.stderr);
 const {body,...v}=JSON.parse(t.stdout);A.deepEqual(v,bank0.get(id));roles.set(id,body);return body;
}
A.equal(m.parts.length,4);A.equal(m.load,600);
for(const z of m.parts){
 const body=get(z.id);A.ok(z.template>=0&&z.template<body.length&&z.pose>=0&&z.pose<5040);
 const n=own.size,p=P[z.pose],r=body[z.template].split(" ").map(Number);
 A.equal(r.length,z.size);
 for(const i of r){
  const w=[...Q[i]].map(c=>p[+c]).join(""),j=w.indexOf("0"),cls=w.slice(j)+w.slice(0,j);
  A.ok(!own.has(cls));own.add(cls);
 }
 A.equal(own.size-n,bank0.get(z.id).size);
}
A.equal(own.size,m.load);
console.log(JSON.stringify({parts:m.parts.map(x=>x.id),disjointClasses:own.size}));
