"use strict";
const fs=require("node:fs"),path=require("node:path"),crypto=require("node:crypto");
const {solveW98Dual}=require("./verify-residual17-w98-segment-dual.js");
const cap=fs.readFileSync(process.argv[2]),o=fs.readFileSync(path.join(__dirname,"defect17-sequence-cap-overlay.json"));
const id=b=>crypto.createHash("sha1").update("blob "+b.length).update(Buffer.from([0])).update(b).digest("hex");
if(id(cap)!=="7a586e78788179679737c6ffa961eb1e7fb00abb"||id(o)!=="5f762859d927b38abf37bce60ad3496db5334872")throw Error("pinned cap inputs differ");
const e=JSON.parse(fs.readFileSync(path.join(__dirname,"residual17-w98-e1-e2-o23.json"),"utf8"));
for(const literal of [false,true]){
 const q=solveW98Dual(cap.toString("utf8"),JSON.parse(o.toString("utf8")),{"e1":1,"e2":1,"o2":1,"o3":1},
    {reflection:"resource",orientedSuffix:true,capSuffix:true,segmentTrim:true,limit:12000000,literal});
 if(q.truncated||q.results.some(x=>x.complete)||JSON.stringify(q)!==JSON.stringify(e))throw Error("certificate mismatch");
}
console.log(JSON.stringify({quota:e.quota,visits:e.tested}));
