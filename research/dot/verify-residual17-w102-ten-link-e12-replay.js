"use strict";

const rows=[
 [1,0,4408,12520,63100800,677440,254167740,15269,33],
 [2,0,3172,55240,278409600,516368,176380792,9963,35],
 [3,0,1146,79326,399803040,487784,251297616,15081,36],
 [3,1146,2292,81278,409641120,219360,86479040,15081,36],
 [4,0,647,152640,769305600,1042336,282317334,12698,34],
 [4,647,1293,155616,784304640,216128,63468674,12162,30],
 [5,0,307,175807,886067280,653104,231837848,13527,34],
 [5,307,613,176410,889106400,178944,70426336,11301,30]
];
const end=[0,4408,3172,2292,1293,613],seen=Array(6).fill(0);
for(const [split,from,to,pairs,tests] of rows){
 if(split<1||split>5||from!==seen[split]||to<=from||tests!==5040*pairs)throw Error("invalid coverage manifest");
 seen[split]=to;
}
if(JSON.stringify(end)!==JSON.stringify(seen))throw Error("incomplete split coverage");

const fs=require("node:fs"),path=require("node:path"),crypto=require("node:crypto"),cp=require("node:child_process");
const [input,binary,s,f]=process.argv.slice(2);
if(!input||!binary||((s===undefined)!==(f===undefined)))throw Error("usage: node verify-residual17-w102-ten-link-e12-replay.js input.bin binary [split from]");
const data=fs.readFileSync(input),sha=crypto.createHash("sha256").update(data).digest("hex");
if(sha!=="cc117a45ac535f4f5ae1c615cd81bb1a75f77261fa09d6bea441a1a76e905a77")throw Error("unexpected input digest");
const selected=s===undefined?rows:rows.filter(([i,j])=>i===+s&&j===+f);if(!selected.length)throw Error("unknown shard");
for(const row of selected){
 for(const literal of [false,true]){
  const result=cp.spawnSync(path.resolve(binary),[path.resolve(input),...row.slice(0,3).map(String),...(literal?["literal"]:[])],{encoding:"utf8"});
  if(result.error)throw result.error;
  if(result.status!==0||result.stdout.trim()!==row.join(" "))throw Error("mismatch "+row.slice(0,3).join("/")+" "+result.status+" "+result.stdout+" "+result.stderr);
 }
 console.log(row.join(" "));
}
