"use strict";
const assert=require("node:assert/strict"),fs=require("node:fs"),crypto=require("node:crypto");
const prev=require("./verify-defect17-exact-shortfall.js"),gen=require("./verify-defect17-shortfall-max5-input.js"),m=require("./defect17-shortfall-budget34.json");
const sha=s=>crypto.createHash("sha256").update(s).digest("hex");
const baseDigest="e5983b4cf9975e04378f7c02ff0a5ddff5a51586d05462586ea67ca1dcba2db4";
const digest="e024205c6b0946b0420afad03295db4b40cac180b3e715102512aa9d40c4b2a2";
function prepare(D,P,near){
 const raw=gen.generate(D,P,near);assert.equal(sha(raw),baseDigest);
 const rows=raw.split("\n");
 for(const [s,h,was,now] of m.overlay["4"].drops)if(s<=10&&h<=42){
  const a=rows[s].split(" ").map(Number);assert.equal(a[h],was);
  a[h]=now;rows[s]=a.join(" ");
 }
 const out=rows.join("\n");assert.equal(sha(out),digest);return out;
}
if(require.main===module){
 const [d,r,f]=process.argv.slice(2);if(!d||!r||!f)throw Error("usage: node VERIFY.js capD.txt capD_r.txt geometry.txt");
 const {D,scope,near}=prev.prepare(d,r),out=prepare(D,scope.P,near);
 fs.writeFileSync(f,out);
 console.log(digest);
}
module.exports={prepare,digest};
