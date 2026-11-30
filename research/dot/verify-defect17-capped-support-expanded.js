"use strict";
const fs=require("node:fs"),path=require("node:path"),cp=require("node:child_process"),crypto=require("node:crypto");
const {twoLinkCatalogues}=require("./verify-defect17-two-link-packing.js");
const prior=require("./defect17-capped-support-scopes.json"),m=require("./defect17-capped-support-expanded.json");
function lex(a,b){for(let i=0;i<Math.min(a.length,b.length);i++)if(a[i]!==b[i])return a[i]-b[i];return a.length-b.length;}
function subsets(raw,visit){
 for(let bits=1;bits<(1<<raw.length)-1;bits++){
  const u=raw.filter((_,i)=>(bits>>i)&1).sort((a,b)=>a-b);if(u.length>=2)visit(u);
 }
}
function list(D,P,near){
 const c=twoLinkCatalogues(D,P,near),ids=[...new Set(m.plans.flatMap(p=>p.types))].sort((a,b)=>a-b),idx=new Map(ids.map((x,i)=>[x,i]));
 if(m.plans.length!==24)throw Error("selected family");
 const head=[String(ids.length)],cats=new Map();
 for(const k of ids){
  const s=k>>6,h=k&63,q=c.at(s,h);
  if(q.R!==m.support.caps[k]||!q.rows.length||q.rows.length>120)throw Error("capped catalogue parameters");
  head.push([s,h,q.R,q.rows.length].join(" "));
  for(const row of q.rows){if(row.length!==6*q.R-h)throw Error("class count");head.push(row.join(" "));}
  cats.set(k,q);
 }
 const have=new Set();
 for(const p of prior.plans){have.add(String(p.types.slice().sort((a,b)=>a-b)));subsets(p.types,u=>have.add(String(u)));}
 const full=[],sub=new Map(),reuse=new Set();
 for(const p of m.plans){
  const raw=p.types.map(k=>idx.get(k)),space=p.types.reduce((a,k)=>a+6*cats.get(k).R-(k&63),0),product=p.types.reduce((a,k)=>a*cats.get(k).rows.length,1);
  if(p.W<96||p.W>=102||space!==210+5*p.W||product!==p.prod||product>5000)throw Error("profile parameters");
  full.push([p.W,raw.length,...raw].join(" "));
  subsets(raw,u=>{const key=String(u.map(i=>ids[i]));if(have.has(key))reuse.add(key);else sub.set(String(u),u);});
 }
 const sample=[...sub.values()].sort(lex);
 if(sample.length!==133||reuse.size!==22)throw Error("proper subset count");
 const raw=[head.concat([String(full.length)],full),head.concat([String(sample.length)],sample.map(r=>[0,r.length,...r].join(" ")))].map(r=>r.join("\n")+"\n");
 return {raw,groups:[m.plans.map(p=>p.types),sample.map(r=>r.map(i=>ids[i]))]};
}
function check(D,P,near,binary,prefix){
 const {raw,groups}=list(D,P,near),seen=new Map(prior.support.neg.map(r=>[String(r),r]));
 for(let i=0;i<2;i++){
  const data=raw[i],file=prefix+"-"+i+".txt",expected=i?m.support.subRows:m.support.fullRows;
  if(crypto.createHash("sha256").update(data).digest("hex")!==m.digests[i])throw Error("frozen input digest");
  fs.writeFileSync(file,data);
  for(const mode of ["bits","literal"]){
   const r=cp.spawnSync(path.resolve(binary),[path.resolve(file),"0",String(expected.length),"65000000",mode],{encoding:"utf8"});
   if(r.error)throw r.error;if(r.status!==0)throw Error("packing "+r.status+" "+r.stdout+" "+r.stderr);
   const a=r.stdout.trim().split("\n").map(x=>x.split(/\s+/).map(Number));
   if(JSON.stringify(a)!==JSON.stringify(expected)||a.some(z=>z[6]))throw Error("packing counts disagree");
  }
  expected.forEach((r,j)=>{if(!r[5]){const key=groups[i][j].slice().sort((a,b)=>b-a);seen.set(String(key),key);}});
 }
 const neg=[],contains=(a,b)=>{const d=a.slice();for(const z of b){const x=d.indexOf(z);if(x<0)return false;d.splice(x,1);}return true;};
 for(const p of [...seen.values()].sort((a,b)=>a.length-b.length||lex(a,b)))if(!neg.some(a=>contains(p,a)))neg.push(p);
 if(JSON.stringify(neg)!==JSON.stringify(m.support.neg))throw Error("minimal support audit");
 return {neg,caps:m.support.caps};
}
if(require.main===module){
 const screen=require("./screen-defect17-complements.js"),sat=require("./verify-residual17-max-link-kernels.js"),base=require("./verify-residual17-near-max-kernel.js"),overlay=require("./verify-defect17-sequence-cap-overlay.js"),one=require("./verify-defect17-one-link-packing.js"),two=require("./verify-defect17-two-link-packing.js"),three=require("./verify-defect17-three-link-packing.js"),triples=require("./defect17-mixed-triple-scopes.json");
 const [dPath,rPath,binary,prefix,mode]=process.argv.slice(2);
 if(!dPath||!rPath||!binary||!prefix||mode!==undefined&&mode!=="rules-only")throw Error("usage: node VERIFY.js capD.txt capD_r.txt binary output-prefix [rules-only]");
 const D=screen.read(dPath,"7a586e78788179679737c6ffa961eb1e7fb00abb"),RX=screen.read(rPath,"11a13730ed6624e7c5708348976bcbb304bada02");
 const cls=w=>w.slice(w.indexOf("0"))+w.slice(0,w.indexOf("0")),rename=(w,p)=>[...w].map(c=>p[+c]).join("");
 function permutations(p,t,cb){if(!t){cb(p);return;}for(let i=0;i<t.length;i++)permutations(p+t[i],t.slice(0,i)+t.slice(i+1),cb);}
 function successors(a,w){const out=[];permutations(a.slice(w),a.slice(0,w),p=>out.push(p));return out;}
 const near={...base,cls,rename,permutations,successors},scope=one.makeRows(D,RX,screen,near,sat,overlay);
 const support=check(D,scope.P,near,binary,prefix);
 console.log(JSON.stringify({full:24,subsets:133,reused:22,total:support.neg.length,added:m.support.newMinimal.length,checks:m.support.checks}));
 if(mode!=="rules-only"){
  const old=require("./verify-defect17-capped-support-packing.js").check(D,scope.P,near,binary,prefix+"-prior");
  const g1=one.verifyOneLinkPacking(D,scope.P,near),g2=two.verifyTwoLinkPacking(D,scope.P,near),g3=three.verifyThreeLinkPacking(D,scope.P,near);
  const res=one.verifyExpandedCappedSupportCensus(scope,g1,g2,g3,triples.geometry.neg,old,support,screen);
  if(JSON.stringify(res)!==JSON.stringify(m.census))throw Error("census replay");
  console.log(JSON.stringify(res));
 }
}
module.exports={list,check};
