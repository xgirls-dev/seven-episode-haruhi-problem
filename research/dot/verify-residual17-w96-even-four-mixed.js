
"use strict";
const fs=require("node:fs"),crypto=require("node:crypto"),path=require("node:path");
const {solveW96Quota}=require("./verify-residual17-w96-even-three-equal.js");
const blob=fs.readFileSync(process.argv[2]),cap=blob.toString("utf8");
const sha=crypto.createHash("sha1").update("blob "+blob.length).update(Buffer.from([0])).update(blob).digest("hex");
if(sha!=="7a586e78788179679737c6ffa961eb1e7fb00abb")throw Error("pinned capD hash mismatch");
const expected=JSON.parse(fs.readFileSync(path.join(__dirname,"residual17-w96-even-four-mixed.json"),"utf8"));
for(const literal of [false,true]){
 const q=solveW96Quota(cap,{e3:1,e1:3},{reflection:"resource",literal,limit:12000000});
 if(q.truncated||q.complete||q.depthAfterAll[10]||JSON.stringify(q)!==JSON.stringify(expected))throw Error("certificate mismatch");
}
console.log(JSON.stringify({quota:expected.quota,tested:expected.tested}));
