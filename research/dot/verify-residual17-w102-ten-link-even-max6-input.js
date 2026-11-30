"use strict";
const assert=require("node:assert/strict"),fs=require("node:fs"),crypto=require("node:crypto");
const prev=require("./verify-defect17-exact-shortfall.js"),gen=require("./verify-defect17-shortfall-max6-even-input.js"),m=require("./defect17-shortfall-budget34.json");
const sha=s=>crypto.createHash("sha256").update(s).digest("hex");
const [d,r,out]=process.argv.slice(2);
if(!d||!r||!out)throw Error("usage: node INPUT.js capD.txt capD_r.txt output.txt");
const {D,scope,near}=prev.prepare(d,r);
const data=gen.generate(D,scope.P,near).split("\n");
const counts={};
for(const x of data.slice(12,-1)){
 const [h,delta]=x.split(" ").map(Number);
 assert.equal(h%2,0);
 counts[delta]=(counts[delta]||0)+1;
}
assert.equal(Object.values(counts).reduce((a,b)=>a+b,0),Number(data[11]));
for(const [s,h,was,now] of m.overlay["4"].drops)if(s<=10&&h<=42){
 const row=data[s].split(" ").map(Number);assert.equal(row[h],was);
 row[h]=now;data[s]=row.join(" ");
}
const body=data.join("\n");fs.writeFileSync(out,body);console.log(JSON.stringify({sha:sha(body),counts,total:Number(data[11])}));
