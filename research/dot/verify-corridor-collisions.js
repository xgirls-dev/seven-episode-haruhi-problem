"use strict";
const assert=require("node:assert/strict");
const source="123456", alphabet=source+"7";
const good=s=>s.length===6&&new Set(s).size===6;
const O=s=>s.slice(1)+s[0];
const rev=s=>s.at(-1)+s.slice(0,-1);
const label=s=>{
 const t=s+[...alphabet].find(x=>!s.includes(x)), k=t.indexOf("1");
 return t.slice(k)+t.slice(0,k);
};
function* tails(n){
 if(!n){yield "";return;}
 for(const t of tails(n-1))for(const x of alphabet)yield t+x;
}
const expected=[
 [2,"1:05,14,23,32,41,50|7:55"],
 [2,"27:44"],
 [8,"237:33"],
 [44,"2347:22"],
 [296,"23457:11"]
];
for(let d=1;d<=6;d++){
 let count=0;const collisions=[];
 for(const t of tails(d)){
  const w=source+t,dest=w.slice(d);
  if(!good(dest))continue;
  let valid=true;
  for(let i=1;i<d;i++)if(good(w.slice(i,i+6))||source.slice(i)===dest.slice(0,6-i))valid=false;
  if(!valid)continue;
  count++;
  let a=source;const hits=[];
  for(let i=0;i<=5;i++,a=rev(a)){
   let b=dest;
   for(let j=0;j<=5;j++,b=O(b)){
    if(i===0&&j===0&&t==="7")continue;
    if(label(a)===label(b))hits.push(""+i+j);
   }
  }
  if(hits.length)collisions.push(t+":"+hits.join(","));
 }
 if(d<=5){
  assert.deepEqual([count,collisions.sort().join("|")],expected[d-1]);
  console.log(d,count,collisions.join(" "));
 }else{
  assert.equal(count,1440);
  assert.equal(collisions.length,40);
  assert.equal(collisions.reduce((n,s)=>n+s.split(":")[1].split(",").length,0),43);
  const multi=collisions.filter(s=>s.includes(",")).sort();
  assert.deepEqual(multi,["347612:12,23","375612:21,32","476123:11,22"]);
  for(const row of multi){
   const [a,b]=row.split(":")[1].split(",");
   assert(a[0]<=b[0]&&a[1]<=b[1]);
  }
  console.log(d,count,"40 colliding destinations, 43 witness pairs");
 }
}

const Q=s=>s.slice(1)+[...alphabet].find(x=>!s.includes(x));
let a=source,control=[];
for(let i=0;i<2;i++){
 for(let j=0;j<5;j++){control.push(a);a=O(a);}
 control.push(a);a=Q(a);
}
assert.equal(a,source);
assert.equal(new Set(control).size,12);
assert.equal(label(control[0]),label(control[11]));
assert.equal(label(control[5]),label(control[6]));
assert.notEqual(label(control[0]),label(control[5]));
