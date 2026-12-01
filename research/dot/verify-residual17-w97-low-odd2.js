
"use strict";
const fs=require("node:fs"),crypto=require("node:crypto"),path=require("node:path");
const {solveW97OneOdd}=require("./verify-residual17-w97-one-odd.js");
const raw=fs.readFileSync(process.argv[2]);
const sha=crypto.createHash("sha1").update("blob "+raw.length).update(Buffer.from([0])).update(raw).digest("hex");
if(sha!=="7a586e78788179679737c6ffa961eb1e7fb00abb")throw Error("pinned capD mismatch");
const cert=JSON.parse(fs.readFileSync(path.join(__dirname,"residual17-w97-low-odd2.json"),"utf8"));
const wanted=[{o2:1,e2:1,e1:3},{o2:1,e2:2,e1:1}];
const k=process.argv[3]===undefined?-1:Number(process.argv[3]);
if(!Number.isInteger(k)||k<-1||k>1||cert.length!==2)throw Error("invalid scope");
for(const [i,q] of wanted.entries()){
 if(k>=0&&k!==i)continue;
 for(const literal of [false,true]){
  const x=solveW97OneOdd(raw.toString("utf8"),q,{reflection:"resource",orientedSuffix:true,literal,limit:10000000});
  if(x.truncated||x.complete||x.depthAfterAll[10]||JSON.stringify(x)!==JSON.stringify(cert[i]))throw Error("certificate mismatch");
 }
 console.log(JSON.stringify({quota:q,visits:cert[i].tested}));
}
