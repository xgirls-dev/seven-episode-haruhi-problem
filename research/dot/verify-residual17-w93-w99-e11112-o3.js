const fs=require('fs'),assert=require('node:assert/strict'),crypto=require('node:crypto');
const read=(p,w)=>{const b=fs.readFileSync(p);assert.equal(crypto.createHash('sha1').update('blob '+b.length+'\0').update(b).digest('hex'),w);return b.toString();};
const path=require('node:path');
const name=path.join(__dirname,'verify-residual17-w93-w99-o2-seven-ones.js');
read(name,'5cc3de4e8d23e7a85087f2474828ab9b1e3d6a76');
const d=read(process.argv[2],'7a586e78788179679737c6ffa961eb1e7fb00abb');
const o=JSON.parse(read(path.join(__dirname,'defect17-sequence-cap-overlay.json'),'5f762859d927b38abf37bce60ad3496db5334872'));
const solve=require(name).solveW99Dual,q={e1:4,e2:1,o3:1},opt={reflection:'resource',orientedSuffix:true,capSuffix:true,segmentTrim:true};
const inventory=solve(d,o,q,{...opt,listShards:true});
const f=JSON.parse(fs.readFileSync(path.join(__dirname,"residual17-w93-w99-e11112-o3.json"),"utf8"));
assert.deepEqual(f.inventory,inventory);
const allRows=[...f.direct,...f.pairs,...f.triples];
const counts=allRows[0].result.groups;
for(const {result:z} of allRows){
 assert.deepEqual(z.quota,q);assert.equal(z.H,39);
 assert.equal(z.rawCatalogueCount,108);assert.equal(z.normalized,78);
 assert.deepEqual(z.groups,counts);assert.equal(z.truncated,false);
 assert.deepEqual(z.results.map(r=>[r.retainedWeight,r.rows,r.complete]),[[93,119,0],[99,124,0]]);
}
const domains=inventory.keyOrder.map((t,i)=>[...new Set(counts.filter(([h,l])=>`${h%2?"o":"e"}${5+2*h-l}`===t).map(([h])=>64*i+h))].sort((a,b)=>a-b));
assert.deepEqual(domains,[[0,2,4,6,8,10],[64,66,68,70,72,74,76,78],[131,133,135,137,139]]);
const words=new Set(),heads=new Set(),pairs=new Map(),triples=new Map(),w=[];
function order(ne,nf,no,H){
 if(H>39)return;
 if(ne===4&&nf&&no){
  if((39-H)%2||39-H>4*(11-6))return;
  let k=0;while(k<6&&w[k]===w[5-k])k++;
  if(k<6&&w[k]>w[5-k])return;
  const word=w.join(",");assert.ok(!words.has(word));words.add(word);heads.add(w[0]);
  for(const [n,m] of [[2,pairs],[3,triples]]){const p=w.slice(0,n).join(",");m.set(p,(m.get(p)??0)+1);}
  return;
 }
 if(ne<4)for(const t of domains[0]){w.push(t);order(ne+1,nf,no,H+t);w.pop();}
 if(!nf)for(const t of domains[1]){w.push(t);order(ne,1,no,H+t%64);w.pop();}
 if(!no)for(const t of domains[2]){w.push(t);order(ne,nf,1,H+t%64);w.pop();}
}
order(0,0,0,0);
assert.deepEqual([...heads].sort((a,b)=>a-b),inventory.firstTokens);
assert.deepEqual([words.size,pairs.size,triples.size],[558060,162,1834]);
const [pairPath,triplePath,mode="inventory"]=process.argv.slice(3);
const pinnedPair=path.resolve(pairPath);read(pinnedPair,"af00130ec1cb833421d3d9fe92b51d396f57b78d");
const solvePair=require(pinnedPair).solveW99Dual;
let solveTriple;
if(f.triples.length){
 const pinnedTriple=path.resolve(triplePath);
 read(pinnedTriple,"70cb301b375b5abc898c7d498f795c9a9852dc77");
 solveTriple=require(pinnedTriple).solveW99Dual;
}
const ordered=m=>[...m].sort(([a],[b])=>a<b?-1:a>b?1:0);
assert.deepEqual(solvePair(d,o,q,{...opt,listTwoMarks:true}),{admittedWords:words.size,counts:ordered(pairs)});
if(solveTriple)assert.deepEqual(solveTriple(d,o,q,{...opt,listTwoMarks:true,prefixDepth:3}),{admittedWords:words.size,counts:ordered(triples)});
const A=new Set(),B=new Set(),C=new Set();
for(const {tokens} of f.direct){
 assert.ok(tokens.length);
 for(const t of tokens){assert.ok(heads.has(t)&&!A.has(t)); A.add(t);}
}
for(const {keys,coveredWords} of f.pairs){
 assert.ok(keys.length);
 let sum=0;
 for(const k of keys){assert.ok(pairs.has(k)&&!B.has(k));B.add(k);sum+=pairs.get(k);}
 assert.equal(sum,coveredWords);
}
for(const {keys,coveredWords} of f.triples){
 assert.ok(keys.length);
 let sum=0;
 for(const k of keys){assert.ok(triples.has(k)&&!C.has(k));C.add(k);sum+=triples.get(k);}
 assert.equal(sum,coveredWords);
}
for(const w of words){const z=w.split(",");assert.equal(Number(A.has(+z[0]))+Number(B.has(z.slice(0,2).join(",")))+Number(C.has(z.slice(0,3).join(","))),1,w);}
console.log(JSON.stringify({coverageVerified:true,heads:heads.size,words:words.size,pairs:pairs.size,triples:triples.size}));
const jobs=[...f.direct.map(r=>[r,solve,{firstMarks:r.tokens}]),...f.pairs.map(r=>[r,solvePair,{twoMarks:r.keys}]),...f.triples.map(r=>[r,solveTriple,{twoMarks:r.keys,prefixDepth:3}])];
if(mode!=="inventory"){
 for(const i of mode==="all"?jobs.map((_,i)=>i):[Number(mode)]){
  assert.ok(Number.isInteger(i)&&i>=0&&i<jobs.length);
  const [r,code,shard]=jobs[i];
  for(const literal of [false,true])assert.deepEqual(code(d,o,q,{...opt,...shard,literal,limit:3200000}),r.result);
  console.log(JSON.stringify({verifiedJob:i,shard,testedPerMode:r.result.tested}));
 }
}
