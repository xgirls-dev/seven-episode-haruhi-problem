const fs=require("node:fs"),crypto=require("node:crypto"),assert=require("node:assert/strict"),path=require("node:path");
const read=(p,want)=>{
 const b=fs.readFileSync(p);
 if(want)assert.equal(crypto.createHash("sha1").update("blob "+b.length+"\0").update(b).digest("hex"),want,p);
 return b.toString("utf8");
};
const base=path.join(__dirname,"verify-residual17-w93-w99-o2-seven-ones.js");
read(base,"5cc3de4e8d23e7a85087f2474828ab9b1e3d6a76");
const a=read(process.argv[2],"7a586e78788179679737c6ffa961eb1e7fb00abb");
const b=JSON.parse(read(path.join(__dirname,"defect17-sequence-cap-overlay.json"),"5f762859d927b38abf37bce60ad3496db5334872"));
const c=JSON.parse(read(path.join(__dirname,"residual17-w93-w99-e23-o4.json")));
const q={e2:1,e3:1,o4:1},opt={reflection:"resource",orientedSuffix:true,capSuffix:true,segmentTrim:true};
assert.deepEqual(q,c.quota);
const baseSolve=require(base).solveW99Dual;
const patched=path.resolve(process.argv[3]);
read(patched,"af00130ec1cb833421d3d9fe92b51d396f57b78d");
const core=require(patched).solveW99Dual;
const f=baseSolve(a,b,q,{...opt,listShards:true});
assert.deepEqual(f.firstTokens,c.firstTokens);
assert.deepEqual(f.keyOrder,["e2","e3","o4"]);
const inv=core(a,b,q,{...opt,listTwoMarks:true}),counts=new Map(inv.counts),seenFirst=new Set(),seenPairs=new Set();
assert.equal(counts.size,c.prefixCount);
assert.equal(counts.size,inv.counts.length);
assert.equal(inv.admittedWords,c.wordCount);
assert.equal(c.wordCount,1470);
assert.equal(c.prefixCount,200);
const split=new Set(c.splitHeads);
assert.equal(split.size,c.splitHeads.length);
assert.ok(c.splitHeads.every(t=>f.firstTokens.includes(t)));
assert.deepEqual(c.splitCounts,inv.counts.filter(([k])=>split.has(Number(k.split(',')[0]))));
let sum=0;
for(const [k,n] of counts){
 assert.ok(Number.isInteger(n)&&n>0);
 assert.ok(c.firstTokens.includes(Number(k.split(",")[0])));
 sum+=n;
}
assert.equal(sum,c.wordCount);
for(const r of c.direct){
 for(const t of r.tokens){
  assert.ok(f.firstTokens.includes(t)&&!split.has(t)&&!seenFirst.has(t));
  seenFirst.add(t);
 }
}
for(const r of c.pairs){
 let words=0;
 for(const k of r.keys){
  assert.ok(counts.has(k)&&!seenPairs.has(k));
  assert.ok(!seenFirst.has(Number(k.split(",")[0])));
  seenPairs.add(k);words+=counts.get(k);
 }
 assert.equal(words,r.coveredWords);
}
assert.deepEqual([...seenFirst].sort((a,b)=>a-b),c.firstTokens.filter(t=>!split.has(t)));
assert.equal(seenPairs.size,inv.counts.filter(([k])=>split.has(Number(k.split(',')[0]))).length);
assert.ok([...seenPairs].every(k=>split.has(Number(k.split(',')[0]))));
for(const k of counts.keys())assert.ok(seenFirst.has(Number(k.split(",")[0]))||seenPairs.has(k));
for(const {result:z} of [...c.direct,...c.pairs]){
 assert.deepEqual(z.quota,q); assert.equal(z.H,39);
 assert.equal(z.rawCatalogueCount,353); assert.equal(z.normalized,259); assert.equal(z.truncated,false);
 assert.deepEqual(z.results.map(r=>[r.retainedWeight,r.rows,r.complete]),[[93,119,0],[99,124,0]]);
}
const domains=f.keyOrder.map((type,i)=>c.direct[0].result.groups
 .filter(([h,l])=>`${h%2?"o":"e"}${5+2*h-l}`===type).map(([h])=>64*i+h));
const productCounts=new Map();
for(const a of domains[0])for(const b of domains[1])for(const e of domains[2]){
 const z=[a,b,e],left=39-z.reduce((s,t)=>s+t%64,0);
 if(left<0||left>32||left%2)continue;
 for(const [i,j,k] of [[0,1,2],[0,2,1],[1,0,2],[1,2,0],[2,0,1],[2,1,0]]){
  if(z[i]>z[k])continue;
  const key=z[i]+","+z[j]; productCounts.set(key,1+(productCounts.get(key)??0));
 }
}
assert.deepEqual([...productCounts].sort(([a],[b])=>a<b?-1:a>b?1:0),inv.counts);
console.log(JSON.stringify({coverageVerified:true,firstCount:f.firstTokens.length,pairCount:seenPairs.size,wordCount:sum}));
const index=process.argv[4];
const jobs=[...c.direct.map(r=>[r,baseSolve,{firstMarks:r.tokens}]),...c.pairs.map(r=>[r,core,{twoMarks:r.keys}])];
if(index!=="inventory"){
 const chosen=index===undefined?jobs.map((_,i)=>i):[Number(index)];
 for(const i of chosen){
  assert.ok(Number.isInteger(i)&&i>=0&&i<jobs.length);
  const [r,solve,shard]=jobs[i];
  for(const literal of [false,true]){
   const z=solve(a,b,q,{...opt,...shard,literal,limit:3200000});
   assert.equal(z.truncated,false);
   assert.equal(z.results.length,2);
   assert.ok(z.results.every(x=>x.complete===0));
   assert.deepEqual(z,r.result);
  }
  console.log(JSON.stringify({verifiedJob:i,...shard,testedPerMode:r.result.tested}));
 }
}
