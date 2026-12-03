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
const c=JSON.parse(read(path.join(__dirname,"residual17-w93-w99-e112-o5.json")));
const q={e1:2,e2:1,o5:1},opt={reflection:"resource",orientedSuffix:true,capSuffix:true,segmentTrim:true};
assert.deepEqual(q,c.quota);
const baseSolve=require(base).solveW99Dual;
const patched=path.resolve(process.argv[3]);
read(patched,"af00130ec1cb833421d3d9fe92b51d396f57b78d");
const core=require(patched).solveW99Dual;
const f=baseSolve(a,b,q,{...opt,listShards:true});
assert.deepEqual(f.firstTokens,c.firstTokens);
assert.deepEqual(f.keyOrder,["e1","e2","o5"]);
const inv=core(a,b,q,{...opt,listTwoMarks:true}),counts=new Map(inv.counts),seenFirst=new Set(),seenPairs=new Set();
const triCorePath=path.resolve(process.argv[4]);
read(triCorePath,"70cb301b375b5abc898c7d498f795c9a9852dc77");
const triCore=require(triCorePath).solveW99Dual;
const tri=triCore(a,b,q,{...opt,prefixDepth:3,listTwoMarks:true});
const triCounts=new Map(tri.counts),triSeen=new Set(),groupCounts=new Map();
assert.equal(triCounts.size,tri.counts.length);
assert.equal(tri.admittedWords,inv.admittedWords);
assert.equal([...triCounts.values()].reduce((s,n)=>s+n,0),inv.admittedWords);
for(const [k,n] of triCounts){
 const parent=k.split(",").slice(0,2).join(",");
 assert.ok(counts.has(parent)&&Number.isInteger(n)&&n>0);
 groupCounts.set(parent,(groupCounts.get(parent)??0)+n);
}
for(const [k,n] of counts)assert.equal(groupCounts.get(k),n);
assert.equal(counts.size,c.prefixCount);
assert.equal(counts.size,inv.counts.length);
assert.equal(inv.admittedWords,c.wordCount);
assert.equal(c.wordCount,14094);
assert.equal(c.prefixCount,186);
const split=new Set([0,2,4,6,8,10]);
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
const triParents=new Map();
for(const r of c.triples){
 let words=0;
 for(const k of r.keys){
  const [first,second]=k.split(",");
  const parent=first+","+second;
  assert.ok(split.has(Number(first))&&!seenPairs.has(parent)&&!triSeen.has(k)&&triCounts.has(k));
  triSeen.add(k);
  const n=triCounts.get(k);
  triParents.set(parent,(triParents.get(parent)??0)+n);
  words+=n;
 }
 assert.equal(words,r.coveredWords);
}
for(const [p,n] of triParents)assert.equal(n,counts.get(p),"incomplete triple split: "+p);
assert.ok([...seenPairs].every(k=>split.has(Number(k.split(',')[0]))));
assert.equal(seenPairs.size+triParents.size,138);
for(const k of counts.keys())assert.ok(seenFirst.has(Number(k.split(",")[0]))||seenPairs.has(k)||triParents.has(k));
console.log(JSON.stringify({coverageVerified:true,firstCount:f.firstTokens.length,pairCount:seenPairs.size,splitIntoTriples:triParents.size,tripleCount:triSeen.size,wordCount:sum}));
const index=process.argv[5];
const jobs=[...c.direct.map(r=>[r,baseSolve,{firstMarks:r.tokens}]),...c.pairs.map(r=>[r,core,{twoMarks:r.keys}]),...c.triples.map(r=>[r,triCore,{prefixDepth:3,twoMarks:r.keys}])];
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
