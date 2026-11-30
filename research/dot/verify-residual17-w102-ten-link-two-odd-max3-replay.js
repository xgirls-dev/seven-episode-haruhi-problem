"use strict";

const fs=require("node:fs"),path=require("node:path"),crypto=require("node:crypto"),cp=require("node:child_process");
const {whole,splits,deep}=require("./defect17-w102-ten-link-two-odd-max3-manifest.json");
const [input,binary,root,first,second]=process.argv.slice(2);
if(!input||!binary||first!==undefined&&root===undefined||second!==undefined&&first===undefined)throw Error("usage: node REPLAY.js input.txt binary [root [firstMoveStart [secondMoveStart]]]");
if(crypto.createHash("sha256").update(fs.readFileSync(input)).digest("hex")!=="dd0a8420ad405b030c1a3ce694c6f19bd0491213b5709d371e9b69142f83b533")throw Error("wrong input digest");
const ok=r=>r[0]===198&&r[2]===r[1]+1&&!r[4]&&!r[5]&&!r[17]&&r.slice(6,18).reduce((a,b)=>a+b,0)===r[3];
if(whole.length!==198||whole.some((r,i)=>r.length!==18||!ok(r)||r[1]!==i)||whole.reduce((a,r)=>a+r[3],0)!==1440238740)throw Error("incomplete roots");
function match(rows,prefix,offset,duplicate){
 const depth=Array(12).fill(0);let end=0;
 for(const r of rows){
  if(!ok(r)||r.length!==offset+3||r[1]!==prefix[1]||r[offset]!==end||r[offset+1]<=end||r[offset+2]!==rows.at(-1)[offset+1]||
     offset===21&&String(r.slice(18,21))!==String(prefix.slice(18,21)))throw Error("bad shard geometry");
  end=r[offset+1];for(let j=0;j<12;j++)depth[j]+=r[j+6];
 }
 for(const j of duplicate)depth[j]-=rows.length-1;
 if(String(depth)!==String(prefix.slice(6,18)))throw Error("duplicated-root accounting");
}
for(const [i,rows]of Object.entries(splits))match(rows,whole[+i],18,[1]);
for(const [key,rows]of Object.entries(deep)){
 const [i,j]=key.split("/").map(Number),prefix=splits[i]?.find(r=>r[18]===j&&r[19]===j+1);
 if(!prefix)throw Error("missing first branch");match(rows,prefix,21,[1,2]);
}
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
