"use strict";

const fs=require("node:fs"),path=require("node:path"),crypto=require("node:crypto"),cp=require("node:child_process");
const {twoLinkCatalogues}=require("./verify-defect17-two-link-packing.js"),m=require("./defect17-mixed-triple-scopes.json");
function makeInput(D,P,near){
 const c=twoLinkCatalogues(D,P,near);
 const labels=[...new Set(m.scopes.flat())].sort((a,b)=>a-b),index=new Map(labels.map((x,i)=>[x,i])),scopes=new Set();
 if(labels.length!==40||m.scopes.length!==588)throw Error("frozen scope size");
 const components=new Map(),rows=[String(labels.length)];
 for(const x of labels){
  const s=x>>6,h=x&63,cat=c.at(s,h);
  if(s>3||!cat.rows.length||cat.rows.length>12)throw Error("capped catalogue scope");
  rows.push([s,h,cat.R,cat.rows.length].join(" "));
  for(const row of cat.rows){
   if(row.length!==6*cat.R-h)throw Error("component accounting");
   rows.push(row.join(" "));
  }
  components.set(x,{s,h,cat});
 }
 rows.push(String(m.scopes.length));
 for(const [a,b,c]of m.scopes){
  const p=[a,b,c];if(a<b||b<c||a<64||scopes.has(String(p)))throw Error("invalid or duplicate test");
  scopes.add(String(p));
  const types=p.map(k=>components.get(k));
  if(types.reduce((n,q)=>n+6*q.cat.R-q.h,0)>720||types.reduce((n,q)=>n*q.cat.rows.length,1)>144)throw Error("selection limits");
  rows.push(p.map(x=>index.get(x)).join(" "));
 }
 return rows.join("\n")+"\n";
}
function run(D,P,near,binary,input){
 const text=makeInput(D,P,near);
 if(crypto.createHash("sha256").update(text).digest("hex")!==m.digest)throw Error("frozen input digest");
 fs.writeFileSync(input,text);
 const r=cp.spawnSync(path.resolve(binary),[path.resolve(input)],{encoding:"utf8"});
 if(r.error)throw r.error;
 if(r.status!==0)throw Error("geometry replay: "+r.status+" "+r.stdout+" "+r.stderr);
 const result=JSON.parse(r.stdout);
 if(JSON.stringify(result)!==JSON.stringify(m.geometry))throw Error("geometry counts or exclusions disagree");
 return result;
}
if(require.main===module){
 const screen=require("./screen-defect17-complements.js"),sat=require("./verify-residual17-max-link-kernels.js"),base=require("./verify-residual17-near-max-kernel.js"),overlay=require("./verify-defect17-sequence-cap-overlay.js"),one=require("./verify-defect17-one-link-packing.js"),two=require("./verify-defect17-two-link-packing.js"),three=require("./verify-defect17-three-link-packing.js");
 const [dPath,rPath,binary,input,mode]=process.argv.slice(2);
 if(!dPath||!rPath||!binary||!input||mode!==undefined&&mode!=="rules-only")throw Error("usage: node VERIFY.js capD.txt capD_r.txt binary generated-input.txt [rules-only]");
 const D=screen.read(dPath,"7a586e78788179679737c6ffa961eb1e7fb00abb"),RX=screen.read(rPath,"11a13730ed6624e7c5708348976bcbb304bada02");
 const cls=w=>w.slice(w.indexOf("0"))+w.slice(0,w.indexOf("0"));
 const rename=(w,p)=>[...w].map(c=>p[+c]).join("");
 function permutations(p,t,cb){if(!t){cb(p);return;}for(let i=0;i<t.length;i++)permutations(p+t[i],t.slice(0,i)+t.slice(i+1),cb);}
 function successors(a,w){const out=[];permutations(a.slice(w),a.slice(0,w),p=>out.push(p));return out;}
 const near={...base,cls,rename,permutations,successors},scope=one.makeRows(D,RX,screen,near,sat,overlay);
 const g=run(D,scope.P,near,binary,input);
 console.log(JSON.stringify({tested:g.scopes,pairCompatible:g.pairEligible,negative:g.neg.length,normalized:g.combinations,secondPlacements:g.literalSecondPoses}));
 if(mode!=="rules-only"){
  const g1=one.verifyOneLinkPacking(D,scope.P,near),g2=two.verifyTwoLinkPacking(D,scope.P,near),g3=three.verifyThreeLinkPacking(D,scope.P,near);
  const census=one.verifyMixedTripleCensus(scope,g1,g2,g3,g.neg,screen);
  if(JSON.stringify(census)!==JSON.stringify(m.census))throw Error("mixed triple census mismatch");
  console.log(JSON.stringify(census));
 }
}
module.exports={makeInput,run};
