"use strict";
const fs=require("node:fs"), path=require("node:path"), crypto=require("node:crypto");
const {solveW98Dual}=require("./verify-residual17-w98-segment-dual.js");
const cap=fs.readFileSync(process.argv[2]);
const overlayBytes=fs.readFileSync(path.join(__dirname,"defect17-sequence-cap-overlay.json"));
const solverBytes=fs.readFileSync(path.join(__dirname,"verify-residual17-w98-segment-dual.js"));
const gitBlob=b=>crypto.createHash("sha1").update("blob "+b.length).update(Buffer.from([0])).update(b).digest("hex");
if(gitBlob(cap)!=="7a586e78788179679737c6ffa961eb1e7fb00abb"||
   gitBlob(overlayBytes)!=="5f762859d927b38abf37bce60ad3496db5334872"||
   gitBlob(solverBytes)!=="3006226fa55db3dfac13bee48c0605bd671cd53a")throw Error("Pinned input mismatch");
const text=cap.toString("utf8"), overlay=JSON.parse(overlayBytes.toString("utf8"));
const data=JSON.parse(fs.readFileSync(path.join(__dirname,"residual17-w98-e111-e2-e3.json"),"utf8"));
const quota={e1:3,e2:1,e3:1}, opts={reflection:"resource",orientedSuffix:true,capSuffix:true,segmentTrim:true};
const inventory=solveW98Dual(text,overlay,quota,{...opts,listShards:true});
if(JSON.stringify(inventory)!==JSON.stringify(data.inventory))throw Error("Shard inventory mismatch");
const flatten=data.shards.flatMap(s=>s.tokens).sort((a,b)=>a-b);
if(JSON.stringify(flatten)!==JSON.stringify(inventory.firstTokens))throw Error("Shard partition is incomplete or overlaps");
const pending=new Set(process.argv.slice(3).map(s=>s.split(",").map(Number).sort((a,b)=>a-b).join(",")));
const partial=pending.size!==0;
for(const {tokens,result} of data.shards){
 const key=tokens.slice().sort((a,b)=>a-b).join(",");
 if(partial&&!pending.delete(key))continue;
 const shard=tokens.length===1?{firstMark:tokens[0]}:{firstMarks:tokens};
 for(const literal of [false,true]){
  const q=solveW98Dual(text,overlay,quota,{...opts,...shard,limit:4000000,literal});
  if(q.truncated||q.results.length!==2||q.results.some(x=>x.complete!==0)||JSON.stringify(q)!==JSON.stringify(result))throw Error("Replay mismatch in "+key+" / literal="+literal);
 }
 console.log(JSON.stringify({tokens,visits:result.tested}));
}
if(pending.size)throw Error("Unknown shard group: "+[...pending].join("; "));
if(!partial)console.log("All first-resource groups replayed in both modes.");
