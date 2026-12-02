"use strict";
const fs=require("node:fs"),path=require("node:path"),crypto=require("node:crypto");
const local=n=>fs.readFileSync(path.join(__dirname,n));
const cap=fs.readFileSync(process.argv[2]),overlay=local("defect17-sequence-cap-overlay.json");
const solver="verify-residual17-w93-w99-o2-seven-ones.js",blob=b=>crypto.createHash("sha1").update("blob "+b.length).update(Buffer.from([0])).update(b).digest("hex");
if(blob(cap)!=="7a586e78788179679737c6ffa961eb1e7fb00abb"||blob(overlay)!=="5f762859d927b38abf37bce60ad3496db5334872"||
 blob(local(solver))!=="5cc3de4e8d23e7a85087f2474828ab9b1e3d6a76")throw Error("pinned input mismatch");
const {solveW99Dual}=require("./"+solver),d=JSON.parse(local("residual17-w93-w99-o222-e111.json"));
const options={reflection:"resource",orientedSuffix:true,capSuffix:true,segmentTrim:true},quota={o2:3,e1:3};
const a=cap.toString("utf8"),b=JSON.parse(overlay),same=(x,y)=>JSON.stringify(x)===JSON.stringify(y);
const inv=solveW99Dual(a,b,quota,{...options,listShards:true});
if(!same(d.inventory,inv)||!same(d.tokens,inv.firstTokens))throw Error("incomplete inventory");
for(const literal of [false,true]){
 const x=solveW99Dual(a,b,quota,{...options,firstMarks:d.tokens,literal,limit:1800000});
 if(x.truncated||x.results.length!==2||x.results.some(y=>y.complete!==0)||!same(x,d.result))throw Error("replay mismatch");
 console.log(JSON.stringify({literal,tested:x.tested,depth:x.results.map(y=>y.depth.findLastIndex(z=>z>0))}));
}
