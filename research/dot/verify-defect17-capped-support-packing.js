"use strict";
const fs=require("node:fs"),path=require("node:path"),cp=require("node:child_process"),crypto=require("node:crypto");
const {twoLinkCatalogues}=require("./verify-defect17-two-link-packing.js"),m=require("./defect17-capped-support-scopes.json");
function list(D,P,near){
 const c=twoLinkCatalogues(D,P,near),ids=[...new Set(m.plans.flatMap(p=>p.types))].sort((a,b)=>a-b),idx=new Map(ids.map((x,i)=>[x,i]));
 if(m.plans.length!==69||ids.length!==61)throw Error("selected family");
 const head=[String(ids.length)],cats=new Map();
 for(const k of ids){
  const s=k>>6,h=k&63,q=c.at(s,h);
  if(q.R!==m.support.caps[k]||!q.rows.length)throw Error("capped catalogue parameters");
  head.push([s,h,q.R,q.rows.length].join(" "));
  for(const row of q.rows){if(row.length!==6*q.R-h)throw Error("class count");head.push(row.join(" "));}
  cats.set(k,q);
 }
 const full=[],sub=new Map();
 for(const p of m.plans){
  const raw=p.types.map(k=>idx.get(k)),space=p.types.reduce((a,k)=>a+6*cats.get(k).R-(k&63),0),product=p.types.reduce((a,k)=>a*cats.get(k).rows.length,1);
  if(p.W<96||p.W>102||space!==210+5*p.W||product!==p.prod||product>1000)throw Error("profile parameters");
  full.push([p.W,raw.length,...raw].join(" "));
  for(let bits=1;bits<(1<<raw.length)-1;bits++){
   const u=raw.filter((_,i)=>(bits>>i)&1).sort((a,b)=>a-b);if(u.length>=2)sub.set(String(u),u);
  }
 }
 const lex=(a,b)=>{for(let i=0;i<Math.min(a.length,b.length);i++)if(a[i]!==b[i])return a[i]-b[i];return a.length-b.length;};
 const subsets=[...sub.values()].sort(lex);
 if(subsets.length!==380)throw Error("proper subset count");
 const raw=[head.concat([String(full.length)],full),head.concat([String(subsets.length)],subsets.map(r=>[0,r.length,...r].join(" ")))].map(r=>r.join("\n")+"\n");
 return {raw,groups:[m.plans.map(p=>p.types),subsets.map(r=>r.map(i=>ids[i]))]};
}
function check(D,P,near,binary,prefix){
 const {raw,groups}=list(D,P,near),seen=new Map();
 for(let mode=0;mode<2;mode++){
  const data=raw[mode],file=prefix+"-"+mode+".txt",expected=mode?m.support.subRows:m.support.fullRows;
  if(crypto.createHash("sha256").update(data).digest("hex")!==m.digests[mode])throw Error("frozen input digest");
  fs.writeFileSync(file,data);
  for(const geometry of ["bits","literal"]){
   const r=cp.spawnSync(path.resolve(binary),[path.resolve(file),"0",String(expected.length),"65000000",geometry],{encoding:"utf8"});
   if(r.error)throw r.error;
   if(r.status!==0)throw Error("packing replay "+r.status+" "+r.stdout+" "+r.stderr);
   const rows=r.stdout.trim().split("\n").map(s=>s.split(/\s+/).map(Number));
   if(JSON.stringify(rows)!==JSON.stringify(expected)||rows.some(r=>r[6]))throw Error("packing counts disagree");
  }
  expected.forEach((r,i)=>{if(!r[5]){const key=groups[mode][i].slice().sort((a,b)=>b-a);seen.set(String(key),key);}});
 }
 const neg=[],contains=(a,b)=>{const d=a.slice();for(const z of b){const x=d.indexOf(z);if(x<0)return false;d.splice(x,1);}return true;};
 const sort=(a,b)=>{if(a.length!==b.length)return a.length-b.length;for(let i=0;i<a.length;i++)if(a[i]!==b[i])return a[i]-b[i];return 0;};
 for(const p of [...seen.values()].sort(sort))if(!neg.some(a=>contains(p,a)))neg.push(p);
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
 console.log(JSON.stringify({tested:m.support.tested,minimal:m.support.counts,checks:m.support.checks}));
 if(mode!=="rules-only"){
  const g1=one.verifyOneLinkPacking(D,scope.P,near),g2=two.verifyTwoLinkPacking(D,scope.P,near),g3=three.verifyThreeLinkPacking(D,scope.P,near),res=one.verifyCappedSupportCensus(scope,g1,g2,g3,triples.geometry.neg,support,screen);
  if(JSON.stringify(res)!==JSON.stringify(m.census))throw Error("census replay");
  console.log(JSON.stringify(res));
 }
}
module.exports={list,check};
