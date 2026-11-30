"use strict";
const expected={
 "o2+e3": {
  "labels": [
   "o2",
   "e3"
  ],
  "chains": 93,
  "depth": [
   1,
   93,
   2706,
   17754,
   74378,
   205341,
   283115,
   152160,
   51776,
   18536,
   1216,
   0,
   0
  ]
 },
 "o3+e2": {
  "labels": [
   "o3",
   "e2"
  ],
  "chains": 93,
  "depth": [
   1,
   93,
   4002,
   29701,
   128768,
   367152,
   539725,
   322319,
   135922,
   41216,
   5504,
   0,
   0
  ]
 },
 "o5": {
  "labels": [
   "o5"
  ],
  "chains": 949,
  "depth": [
   1,
   949,
   6450,
   25099,
   75492,
   167001,
   204085,
   100484,
   14248,
   2912,
   960,
   0,
   0
  ]
 },
 "o4+e1": {
  "labels": [
   "o4",
   "e1"
  ],
  "chains": 249,
  "depth": [
   1,
   249,
   7208,
   41127,
   154130,
   408575,
   612573,
   414658,
   128054,
   21608,
   2464,
   0,
   0
  ]
 },
 "o2+e1+e1+e1": {
  "labels": [
   "o2",
   "e1",
   "e1",
   "e1"
  ],
  "chains": 27,
  "depth": [
   1,
   27,
   684,
   8200,
   49570,
   202313,
   553551,
   816864,
   699206,
   298176,
   27656,
   0,
   0
  ]
 }
};

function checkW101(text,label,tool,quota){
 const e=expected[label];if(!e)throw Error("unknown verified W101 slice");
 const cap=text.trim().split(/\r?\n/).find(s=>s.startsWith("0:")).split(":")[1].trim().split(/\s+/).map(Number);
 if(cap.length<36||cap.some(x=>!Number.isSafeInteger(x)))throw Error("invalid cap table");
 const want={H:35,L:125,N:12,capSum:128,shapes:53},d=(h,l)=>5+2*h-l;
 const options=tool.shapeOptions(cap,want),gaps=options.map(([h,l])=>[(h%2?"o":"e")+d(h,l),d(h,l)]);
 if(gaps.some(([key,v])=>v<0||key[0]==="o"&&v<2))throw Error("parity envelope");
 const index=new Map([...new Set(e.labels)].map((x,i)=>[x,i+1])),init=e.labels.map(x=>index.get(x));
 const key=(h,l)=>(h%2?"o":"e")+d(h,l);
 const subset=options.filter(([h,l])=>key(h,l)==="e0"||index.has(key(h,l)));
 const a=tool.makeCatalogue(cap,subset,true),b=tool.makeCatalogue(cap,subset,false);
 if(a.db.length!==e.chains||JSON.stringify(a.db.map(x=>x.es))!==JSON.stringify(b.db.map(x=>x.es)))throw Error("literal catalogue mismatch");
 for(const c of [a,b])c.groups=c.groups.map(g=>({...g,d:index.get(key(g.h,g.l))??0}));
 const left=quota.spliceQuota(a,true,want,init),right=quota.spliceQuota(b,false,want,init);
 if(left.limited||right.limited||left.full||right.full||String(left.depth)!==String(e.depth)||String(right.depth)!==String(e.depth))throw Error("literal proof mismatch");
 return {label,chains:a.db.length,prefixes:left.nodes,depth:left.depth};
}
if(typeof require!=="undefined"&&require.main===module){
 const fs=require("node:fs"),crypto=require("node:crypto"),tool=require("./verify-residual17-near-max-kernel.js"),quota=require("./verify-residual17-w100-quota.js"),raw=fs.readFileSync(process.argv[2]);
 const id=crypto.createHash("sha1").update("blob "+raw.length+"\0").update(raw).digest("hex");
 if(id!=="7a586e78788179679737c6ffa961eb1e7fb00abb")throw Error("unexpected source table");
 for(const label of process.argv[3]?[process.argv[3]]:Object.keys(expected))console.log(JSON.stringify(checkW101(raw.toString("utf8"),label,tool,quota)));
}
if(typeof module!=="undefined")module.exports={checkW101};
