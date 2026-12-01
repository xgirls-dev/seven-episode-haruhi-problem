"use strict";
const assert=require('node:assert/strict'), fs=require('node:fs');
const p=JSON.parse(fs.readFileSync(process.argv[2]??'two-odd-max5-profiles.json','utf8'));
const rows=[];
for(let a=2;a<=5;a++)for(let b=a;b<=5;b++){
 const evenTail=12-a-b;
 const feasible=[];
 for(let c=0;c<=2;c++)for(let d=0;d<=3;d++)for(let e=0;e<=4;e++)for(let f=0;f<=6;f++){
  const g=evenTail-5*c-4*d-3*e-2*f;
  if(g<0||c+d+e+f+g>9||Math.max(a,b,c?5:0)<5)continue;
  feasible.push([...Array(c).fill(5),...Array(d).fill(4),...Array(e).fill(3),...Array(f).fill(2),...Array(g).fill(1)]);
 }
 const order=(x,y)=>{
  for(let i=0;i<Math.min(x.length,y.length);i++)if(x[i]!==y[i])return y[i]-x[i];
  return x.length-y.length;
 };
 for(const evens of feasible.sort(order)){
  const deferredParity=Number(!evens.includes(5)),counts=Array(12).fill(0);
  for(const d of evens)counts[d]++;
  counts[6+a]++;counts[6+b]++;
  counts[5+6*deferredParity]--;
  assert.equal(counts.reduce((s,x,i)=>s+x*(i%6),0),7);
  assert.equal(counts.slice(6).reduce((x,y)=>x+y,0),2-deferredParity);
  rows.push({step:-100-rows.length,odd:[a,b],even:evens,deferredParity,counts});
 }
}
assert.equal(rows.length,25);
assert.deepEqual(p,rows);
assert.equal(new Set(p.map(x=>x.odd.join("+")+"|"+x.even.join("+"))).size,25);
console.log("all 25 exactly-two-odd maximum-five profiles and parity multiplicities verified");
