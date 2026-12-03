const fs=require('fs'),assert=require('node:assert/strict'),crypto=require('node:crypto');
const read=(p,w)=>{const b=fs.readFileSync(p);assert.equal(crypto.createHash('sha1').update('blob '+b.length+'\0').update(b).digest('hex'),w);return b.toString();};
const path=require('node:path');
const name=path.join(__dirname,'verify-residual17-w93-w99-o2-seven-ones.js');
read(name,'5cc3de4e8d23e7a85087f2474828ab9b1e3d6a76');
const d=read(process.argv[2],'7a586e78788179679737c6ffa961eb1e7fb00abb');
const o=JSON.parse(read(path.join(__dirname,'defect17-sequence-cap-overlay.json'),'5f762859d927b38abf37bce60ad3496db5334872'));
const solve=require(name).solveW99Dual,q={e4:1,o5:1},opt={reflection:'resource',orientedSuffix:true,capSuffix:true,segmentTrim:true};
const inventory=solve(d,o,q,{...opt,listShards:true});
if(process.argv[3]==="--ledger"){
 const mode=process.argv[4]??"inventory",f=process.argv[5]??path.join(__dirname,"residual17-w93-w99-e4-o5.json");
 const pkg=JSON.parse(fs.readFileSync(f,"utf8"));
 assert.deepEqual(pkg.inventory,inventory);
 const heads=pkg.shards.flatMap(x=>x.tokens).sort((a,b)=>a-b);
 assert.deepEqual(heads,inventory.firstTokens);
 for(const {result:z} of pkg.shards){
  assert.deepEqual(z.quota,q);assert.equal(z.H,39);
  assert.equal(z.rawCatalogueCount,1172);assert.equal(z.normalized,859);assert.equal(z.truncated,false);
  assert.deepEqual(z.results.map(r=>[r.retainedWeight,r.rows,r.complete]),[[93,119,0],[99,124,0]]);
 }
 console.log(JSON.stringify({coverageVerified:true,firstCount:heads.length,batches:pkg.shards.length}));
 if(mode!=="inventory"){
  const is=mode==="all"?pkg.shards.map((_,i)=>i):[Number(mode)];
  for(const i of is){
   assert.ok(Number.isInteger(i)&&i>=0&&i<pkg.shards.length);
   const {tokens,result}=pkg.shards[i];
   for(const literal of [false,true])assert.deepEqual(solve(d,o,q,{...opt,firstMarks:tokens,literal,limit:3200000}),result);
   console.log(JSON.stringify({verifiedJob:i,tokens,testedPerMode:result.tested}));
  }
 }
 process.exit(0);
}
const tokens=process.argv.slice(3).map(Number);
console.log(JSON.stringify({inventory,tokens}));
let first;
for(const literal of [false,true]){
 const z=solve(d,o,q,{...opt,...(tokens.length?{firstMarks:tokens}:{}),literal,limit:3200000});
 console.log(JSON.stringify({literal,z}));
 if(z.truncated)process.exit(3);
 assert.ok(z.results.length===2&&z.results.every(r=>r.complete===0));
 if(literal)assert.deepEqual(z,first);else first=z;
}
