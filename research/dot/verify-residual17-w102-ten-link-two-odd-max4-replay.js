"use strict";
const assert=require("node:assert/strict"),fs=require("node:fs"),path=require("node:path"),cp=require("node:child_process"),crypto=require("node:crypto");
const inputModule=require("./verify-residual17-w102-ten-link-two-odd-max4-input.js"),m=require("./defect17-w102-ten-link-two-odd-max4-manifest.json");
const [input,binary,mode]=process.argv.slice(2);
if(!input||!binary||mode!==undefined&&!["coverage-only","smoke"].includes(mode))throw Error("usage: node REPLAY.js geometry.txt binary [coverage-only|smoke]");
assert.equal(crypto.createHash("sha256").update(fs.readFileSync(input)).digest("hex"),inputModule.digest);
const R=new Set(),F=new Map(),S=new Map(),T=new Map();
function group(map,key,n){
 assert.ok(Number.isSafeInteger(n)&&n>=0);
 if(map.has(key))assert.equal(map.get(key).n,n);
 else map.set(key,{n,set:new Set()});
 return map.get(key);
}
function interval(set,lo,hi,n){assert.ok(0<=lo&&lo<hi&&hi<=n);for(let x=lo;x<hi;x++)set.add(x);}
for(const [r,depth]of Object.entries({whole:0,first:1,second:2,third:3})){
 for(const row of m[r]){
  assert.equal(row.length,18+3*depth);assert.equal(row[0],652);
  const [i,j,vis,cap,found]=row.slice(1,6);
  assert.ok(Number.isSafeInteger(i)&&Number.isSafeInteger(j)&&i>=0&&i<j&&j<=652);
  assert.equal(cap,0);assert.equal(found,0);assert.equal(row[17],0);assert.equal(vis,row.slice(6,18).reduce((a,b)=>a+b,0));
  if(!depth){interval(R,i,j,652);continue;}
  assert.equal(j,i+1);
  const [a,b,n,c,d,k,e,f,l]=row.slice(18);
  if(depth===1){interval(group(F,i,n).set,a,b,n);continue;}
  assert.equal(b,a+1);assert.ok(a>=0&&a<n);group(F,i,n);
  const s=group(S,i+"/"+a,k);
  if(depth===2){interval(s.set,c,d,k);continue;}
  assert.equal(d,c+1);assert.ok(c>=0&&c<k);
  interval(group(T,i+"/"+a+"/"+c,l).set,e,f,l);
 }
}
function expand(s,aliases){
 assert.equal(s.n,aliases.length);
 const c=new Set([...s.set].map(i=>aliases[i]));
 for(const [i,a] of aliases.entries()){
  assert.ok(Number.isSafeInteger(a)&&0<=a&&a<=i&&aliases[a]===a);
  if(c.has(a))s.set.add(i);
 }
}
for(const [key,s]of T)if(s.set.size===s.n){
 const [i,f,z]=key.split("/");S.get(i+"/"+f).set.add(+z);
}
for(const [key,s]of S){
 const [i,f]=key.split("/").map(Number);
 if(i===0&&m.secondAliases[f])expand(s,m.secondAliases[f]);
 if(s.set.size===s.n)F.get(i).set.add(f);
}
assert.equal(m.firstAliases.length,1208);assert.equal(m.secondAliases[0].length,920);assert.equal(m.secondAliases[42].length,567);
expand(F.get(0),m.firstAliases);
for(const [i,s]of F)if(s.set.size===s.n)R.add(i);
const missing=Array.from({length:652},(_,i)=>i).filter(i=>!R.has(i));
assert.deepEqual(missing,m.missing);assert.equal(m.complete,missing.length===0);
console.log(JSON.stringify({covered:R.size,missing}));
if(mode==="coverage-only")process.exit(0);
if(mode!=="smoke")assert.equal(R.size,652);
function run(extra){const q=cp.spawnSync(path.resolve(binary),[path.resolve(input),...extra.map(String)],{encoding:"utf8",maxBuffer:2**21});if(q.error)throw q.error;assert.equal(q.status,0,q.stderr);return q.stdout.trim();}
for(const ownership of ["bits","literal"]){
 function alias(cmd,expected,extra=[]){
  const out=run([0,1,100000,cmd+"-"+ownership,...extra]).split("\n");
  assert.equal(out.length,expected.length+1);
  assert.deepEqual(out.slice(0,-1),expected.map((a,i)=>"ALIAS 0 "+i+" "+a));
  const rows=out.at(-1).split(" ").map(Number);assert.equal(rows[4],0);assert.equal(rows[5],0);
 }
 alias("alias-first",m.firstAliases);
 for(const [f,a]of Object.entries(m.secondAliases))alias("alias-second",a,[+f,+f+1]);
 const sets=[m.whole,m.first,m.second,m.third];
 for(const group of sets){
  const todo=mode==="smoke"?group.slice().sort((a,b)=>a[3]-b[3]).slice(0,1):group;
  for(const r of todo){
   const [i,j,vis]=r.slice(1,4),s=[];
   for(let k=18;k<r.length;k+=3)s.push(r[k],r[k+1]);
   assert.equal(run([i,j,vis+5,ownership,...s]),r.join(" "));
  }
 }
}
console.log("dual replay passed");
