"use strict";
const {labels,solveMany}=require("./verify-u22-ring.js"),a=require("node:assert/strict"),fs=require("node:fs");
const rows=fs.readFileSync(process.argv[2],"utf8").split("\n").filter(Boolean);
let count={},status={},max={},nodes={};
for(const row of rows){
 const [k,h]=row.split(":"),b=BigInt("0x"+h),K=+k;
 const p=solveMany(labels.map((_,i)=>i).filter(i=>b&(1n<<BigInt(i))),K,Infinity);
 count[K]=(count[K]||0)+1;const key=K+":"+p.status;status[key]=(status[key]||0)+1;
 max[K]=Math.max(max[K]||0,p.nodes||0);nodes[K]=(nodes[K]||0)+(p.nodes||0);
 if(p.status!=="impossible")console.log(row,JSON.stringify(p));
}
console.error(JSON.stringify({count,status,nodes,max}));
