"use strict";
const fs=require("node:fs"),assert=require("node:assert/strict");
const {pathFrom,labels,corridorCatalogue}=require("./verify-u22-ring.js");
const rows=fs.readFileSync(process.argv[2],"utf8").trim().split("\n");
assert.equal(rows.length,74905);
const idx=new Map(labels.map((s,i)=>[s,i])), cls=s=>{const j=s.indexOf("1");return idx.get(s.slice(j)+s.slice(0,j));};
const bit=Array.from({length:720},(_,i)=>1n<<BigInt(i));
const bins=Array.from({length:25},()=>Array.from({length:10},()=>[])),shapes=[];
const T=corridorCatalogue().to;
function apply(s,k){const q=T[k].map(j=>s[j]).join("");return q+[..."1234567"].find(v=>!q.includes(v));}
for(const row of rows){
 const [ds,ms,w]=row.split(" "),d=+ds,m=+ms;
 const {ids,tail}=pathFrom([[-1,w]]);
 assert.equal(ids.length,30+11*d-6*m);
 const mask=ids.reduce((a,i)=>a|bit[i],0n);
 const x={d,m,w,ids,tail,mask};bins[d][m].push(x);shapes.push(x);
}
const by={},witness=[];
for(const [k,rebate] of [[1788,4],[1789,5]]){
 let trials=0;const good=Array(10).fill(0);
 for(const x of shapes){
  if(x.m>4+rebate)continue;
  const next=apply(x.tail,k), inv=[..."1234567"].map(v=>String(1+next.indexOf(v)));
  const map=c=>cls(Array.from(labels[c],v=>inv[Number(v)-1]).join(""));
  const exit=cls(x.tail);let left=0n;
  for(const c of x.ids)if(k!==1788||c!==exit)left|=bit[map(c)];
  for(let m=0;x.m+m<=4+rebate;m++)for(const y of bins[24-x.d][m]){
   trials++;if(left&y.mask)continue;
   const delta=x.m+m-rebate;good[delta+5]++;
   const r=pathFrom([[-1,x.w],[k,y.w]]);
   assert.equal(r.ids.length,x.ids.length+y.ids.length-(k===1788?1:0));
   witness.push({k,delta,x:x.w,y:y.w});
  }
 }
 by[k]={trials,good};
}
assert.deepEqual(Object.values(by).map(o=>o.trials),[52211,203329]);
assert.equal(witness.length,0);
const counts=[];
function pop(v){let n=0;for(;v;v&=v-1n)n++;return n;}
for(const k of [1788,1789]){
 let trials=0;const minima=Array(4).fill(Infinity);
 for(const x of shapes){
  if(x.m>3)continue;
  const next=apply(x.tail,k),inv=[..."1234567"].map(v=>String(1+next.indexOf(v)));
  const map=c=>cls(Array.from(labels[c],v=>inv[Number(v)-1]).join(""));
  const exit=cls(x.tail);let left=0n;
  for(const c of x.ids)if(k!==1788||c!==exit)left|=bit[map(c)];
  for(let d=0;d+x.d<=24;d++)for(let m=0;x.m+m<=3;m++)for(const y of bins[d][m]){
    trials++;const z=x.m+m;minima[z]=Math.min(minima[z],pop(left&y.mask));
  }
 }
 counts.push({trials,minima});
}
assert.deepEqual(counts,[{trials:2772,minima:[27,21,10,8]},{trials:2772,minima:[27,22,11,9]}]);
console.log(JSON.stringify({by,repeatCuts:counts}));
