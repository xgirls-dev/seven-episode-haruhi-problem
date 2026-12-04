const fs=require('node:fs'),assert=require('node:assert/strict'),crypto=require('node:crypto'),path=require('node:path');
const read=(p,w)=>{const b=fs.readFileSync(p);assert.equal(crypto.createHash('sha1').update('blob '+b.length+'\0').update(b).digest('hex'),w);return b.toString();};
const base=path.join(__dirname,'verify-residual17-w93-w99-o2-seven-ones.js');
read(base,'5cc3de4e8d23e7a85087f2474828ab9b1e3d6a76');
const d=read(process.argv[2],'7a586e78788179679737c6ffa961eb1e7fb00abb');
const o=JSON.parse(read(path.join(__dirname,'defect17-sequence-cap-overlay.json'),'5f762859d927b38abf37bce60ad3496db5334872'));
const solve=require(base).solveW99Dual,q={e1:6,o3:1},opt={reflection:'resource',orientedSuffix:true,capSuffix:true,segmentTrim:true};
const pkg=JSON.parse(fs.readFileSync(process.argv[4]??path.join(__dirname,'residual17-w93-w99-e111111-o3.json'),'utf8')),inventory=solve(d,o,q,{...opt,listShards:true});
assert.deepEqual(inventory,pkg.inventory);
const catalogue=pkg.direct[0].result.groups;
const domains=inventory.keyOrder.map((t,i)=>[...new Set(catalogue.filter(([h,l])=>`${h%2?'o':'e'}${5+2*h-l}`===t).map(([h])=>64*i+h))].sort((a,b)=>a-b));
assert.deepEqual(domains,[[0,2,4,6,8,10],[67,69,71,73,75]]);
const firsts=new Map(),pairs=new Set(),triples=new Set(),w=[];
function words(ne,no,H){
 if(H>39)return;
 if(ne===6&&no){
  if((39-H)%2||39-H>4*(11-7))return;
  let m=0;while(m<7&&w[m]===w[6-m])m++;
  if(m<7&&w[m]>w[6-m])return;
  firsts.set(w[0],(firsts.get(w[0])??0)+1);
  pairs.add(w.slice(0,2).join(','));
  triples.add(w.slice(0,3).join(','));
  return;
 }
 if(ne<6)for(const t of domains[0]){w.push(t);words(ne+1,no,H+t);w.pop();}
 if(!no)for(const t of domains[1]){w.push(t);words(ne,1,H+t%64);w.pop();}
}
words(0,0,0);
const count=[...firsts.values()].reduce((s,n)=>s+n,0);
assert.deepEqual([count,firsts.size,pairs.size,triples.size],[478552,6,61,532]);
const A=new Set();
for(const {tokens,coveredWords,result:z} of pkg.direct){
 assert.ok(tokens.length);
 for(const t of tokens){assert.ok(firsts.has(t)&&!A.has(t));A.add(t);}
 assert.equal(coveredWords,tokens.reduce((s,t)=>s+firsts.get(t),0));
 assert.deepEqual(z.quota,q);assert.equal(z.H,39);assert.equal(z.rawCatalogueCount,70);assert.equal(z.normalized,40);
 assert.deepEqual(z.groups,catalogue);assert.equal(z.truncated,false);
 assert.deepEqual(z.results.map(r=>[r.retainedWeight,r.rows,r.complete]),[[93,119,0],[99,124,0]]);
}
assert.deepEqual([...A].sort((a,b)=>a-b),inventory.firstTokens);
console.log(JSON.stringify({coverageVerified:true,heads:A.size,words:count,pairs:pairs.size,triples:triples.size}));
const mode=process.argv[3]??'inventory';
if(mode!=='inventory')for(const i of mode==='all'?pkg.direct.map((_,j)=>j):[Number(mode)]){
 assert.ok(Number.isInteger(i)&&i>=0&&i<pkg.direct.length);
 const {tokens,result}=pkg.direct[i];
 for(const literal of [false,true])assert.deepEqual(solve(d,o,q,{...opt,firstMarks:tokens,literal,limit:3200000}),result);
 console.log(JSON.stringify({verifiedJob:i,tokens,testedPerMode:result.tested}));
}
