
"use strict";
const fs=require("node:fs"),crypto=require("node:crypto"),path=require("node:path");
const {solveW96Dual}=require("./verify-residual17-w96-e21111.js");
const raw=fs.readFileSync(process.argv[2]),cap=raw.toString("utf8");
const git=crypto.createHash("sha1").update("blob "+raw.length).update(Buffer.from([0])).update(raw).digest("hex");
if(git!=="7a586e78788179679737c6ffa961eb1e7fb00abb")throw Error("pinned capD mismatch");
const cert=JSON.parse(fs.readFileSync(path.join(__dirname,"residual17-w96-e111111.json"),"utf8"));
const same=(a,b)=>JSON.stringify(a)===JSON.stringify(b);
const q={e1:6},options={reflection:"resource",orientedSuffix:true,limit:12000000};
const inv=solveW96Dual(cap,q,{...options,listShards:true});
if(!same(inv,cert.inventory)||!same(inv.firstTokens,[0,2,4,6,8,10])||
  !same(cert.shards.flatMap(x=>x.tokens).sort((a,b)=>a-b),inv.firstTokens))throw Error("first token coverage");
const i=process.argv[3]===undefined?-1:Number(process.argv[3]);
if(!Number.isInteger(i)||i<-1||i>=cert.shards.length)throw Error("unknown shard index");
for(const [j,x] of cert.shards.entries()){
 if(i>=0&&i!==j)continue;
 for(const literal of [false,true]){
  const got=solveW96Dual(cap,q,{...options,firstMarks:x.tokens,literal});
  if(got.truncated||got.results.some(z=>z.complete)||!same(got,x.result))throw Error("certificate mismatch");
 }
 console.log(JSON.stringify({tokens:x.tokens,tested:x.result.tested}));
}
