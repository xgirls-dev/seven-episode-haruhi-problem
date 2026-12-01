"use strict";
const assert=require("node:assert/strict");
function typed(D,K){
 let states=new Map([["0:0:0",1n]]);
 for(const p of [0,1])for(let d=1+p;d<=D;d++){
  const q=new Map();
  for(const [k,n]of states){
   const [a,m,o]=k.split(":").map(Number);
   for(let j=0;a+d*j<=D&&m+j<=K;j++){
    const next=[a+d*j,m+j,o+p*j].join(":");
    q.set(next,(q.get(next)??0n)+n);
   }
  }
  states=q;
 }
 let sum=0n;const odd=new Map();
 for(const [k,n]of states){
  const [a,_,o]=k.split(":").map(Number);
  if(a!==D||o%2)continue;
  sum+=n;odd.set(o,(odd.get(o)??0n)+n);
 }
 return {total:String(sum),odd:Object.fromEntries([...odd.entries()].map(([o,n])=>[o,String(n)]))};
}
const table=[];
for(let s=0;s<=17;s++){
 const H=102-6*s,R=35+H+5*s,K=s+1,D=5*K+2*H-R;
 assert.equal(R,137-s);assert.equal(D,72-6*s);
 assert.equal(6*R-H,720);
 table.push({links:s,chains:K,holes:H,rows:R,shortfall:D,...(s>=9&&D>=0?typed(D,K):{})});
}
assert.deepEqual(table.slice(9,13).map(r=>r.total),["1767","211","16","1"]);
assert.deepEqual(table[9].odd,{"0":"340","2":"971","4":"389","6":"62","8":"5"});
assert.ok(table.slice(13).every(r=>r.shortfall<0));
console.log(JSON.stringify(table));
