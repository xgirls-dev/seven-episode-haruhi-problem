"use strict";
const assert=require("node:assert/strict"),fs=require("node:fs"),crypto=require("node:crypto");
const prev=require("./verify-defect17-exact-shortfall.js"),gen=require("./verify-defect17-shortfall-max4-input.js"),m=require("./defect17-shortfall-budget34.json");
const sha=s=>crypto.createHash("sha256").update(s).digest("hex");
const baseDigest="cdc5d233de9f040a747d91e3ce90390acb9cad92a2ce25f5e9270144202c4adf";
const digest="63cbdd532997990f803c0a3f2b4a9b67a5b237a44e66a27fae5aeda1fb05cd55";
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
