"use strict";

const fs=require("node:fs"),path=require("node:path"),crypto=require("node:crypto"),cp=require("node:child_process");
const {whole,splits,deep}=require("./defect17-w102-ten-link-even-max4-manifest.json");
const [input,binary,root,first,second]=process.argv.slice(2);
if(!input||!binary||first!==undefined&&root===undefined||second!==undefined&&first===undefined)throw Error("usage: node REPLAY.js input.txt binary [rootRangeStart [firstMoveStart [secondMoveStart]]]");
if(crypto.createHash("sha256").update(fs.readFileSync(input)).digest("hex")!=="7fb6ac16f4547025b43bf9d5b6bcbfcb475f63cedecd5418deb8d5fcd6bbaab6")throw Error("wrong input digest");
const ok=r=>r[0]===360&&r[2]>r[1]&&!r[4]&&!r[5]&&!r[17]&&r.slice(6,18).reduce((a,b)=>a+b,0)===r[3];
if(whole[0][1]!==0||whole.at(-1)[2]!==360||whole.some((r,i)=>r.length!==18||!ok(r)||i>0&&r[1]!==whole[i-1][2])||whole.reduce((a,r)=>a+r[3],0)!==1663936848)throw Error("incomplete roots");
function match(rows,prefix,offset,duplicate){
 if(!prefix||!rows.length)throw Error("missing subtree");
 const depth=Array(12).fill(0);let end=0;
 for(const r of rows){
  if(!ok(r)||r.length!==offset+3||r[1]!==prefix[1]||r[2]!==prefix[2]||r[offset]!==end||r[offset+1]<=end||r[offset+2]!==rows.at(-1)[offset+1]||
     offset===21&&String(r.slice(18,21))!==String(prefix.slice(18,21)))throw Error("bad shard geometry");
  end=r[offset+1];for(let j=0;j<12;j++)depth[j]+=r[j+6];
 }
 for(const j of duplicate)depth[j]-=rows.length-1;
 if(String(depth)!==String(prefix.slice(6,18)))throw Error("duplicated-root accounting");
}
for(const [i,rows]of Object.entries(splits))match(rows,whole.find(r=>r[1]===+i&&r[2]===+i+1),18,[1]);
for(const [key,rows]of Object.entries(deep)){
 const [i,j]=key.split("/").map(Number),prefix=splits[i]?.find(r=>r[18]===j&&r[19]===j+1);
 if(!prefix)throw Error("missing first branch");match(rows,prefix,21,[1,2]);
}
const quotas=[];
for(let e4=1;e4<=3;e4++)for(let e3=0;e3*3+e4*4<=12;e3++)for(let e2=0;e2*2+e3*3+e4*4<=12;e2++){
 const e1=12-2*e2-3*e3-4*e4,e0=11-e1-e2-e3-e4;
 if(e0>=0)quotas.push([e0,e1,e2,e3,e4]);
}
if(quotas.length!==15)throw Error("quota count");
let cases=whole.filter(r=>root===undefined||r[1]===+root)
 .flatMap(r=>splits[r[1]]??[r]).filter(r=>first===undefined||r[18]===+first)
 .flatMap(r=>deep[r[1]+"/"+r[18]]??[r]).filter(r=>second===undefined||r[21]===+second);
if(!cases.length)throw Error("unknown shard");
for(const r of cases){
 const extra=r.length===24?[r[18],r[19],r[21],r[22]]:r.length===21?r.slice(18,20):[];
 for(const mode of ["bits","literal"]){
  const q=cp.spawnSync(path.resolve(binary),[path.resolve(input),String(r[1]),String(r[2]),String(r[3]+1),mode,...extra.map(String)],{encoding:"utf8"});
  if(q.error)throw q.error;
  if(q.status!==0||q.stdout.trim()!==r.join(" "))throw Error(r[1]+"/"+(r[18]??"whole")+"/"+(r[21]??"none")+": "+q.status+" "+q.stdout+" "+q.stderr);
 }
 console.log(r.join(" "));
}
