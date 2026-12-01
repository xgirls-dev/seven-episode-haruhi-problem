"use strict";
const fs=require("node:fs"),path=require("node:path"),assert=require("node:assert/strict");
const root=path.resolve(process.argv[2]??__dirname);
const get=(tail)=>fs.readFileSync(path.join(root,"residual17-w102-ten-link-"+tail+".md"),"utf8");
const shortfall=5*11+2*42-127;
assert.equal(shortfall,12);
function* oddParts(total,left,floor=2){
 if(!left){yield [[],total];return;}
 for(let d=floor;d*left<=total;d++)for(const [r,t]of oddParts(total-d,left-1,d))yield [[d,...r],t];
}
function* evenParts(total,left,ceiling=12){
 if(!total){yield [];return;}
 if(left)for(let d=Math.min(total,ceiling);d>=1;d--)for(const r of evenParts(total-d,left-1,d))yield [d,...r];
}
function scopes(odd){
 const out=[];
 for(const [o,t]of oddParts(shortfall,odd))for(const e of evenParts(t,11-odd))out.push({o,e,max:Math.max(...o,...e)});
 return out;
}
const parity=[0,2,4,6].map(k=>scopes(k));
assert.deepEqual(parity.map(r=>r.length),[76,114,20,1]);
const two=parity[1],total=Array(11).fill(0),closed=Array(11).fill(0);
for(const r of two)total[r.max]++;
assert.deepEqual(total.slice(2),[5,20,30,25,17,9,5,2,1]);
for(const [max,doc]of [[2,"two-odd-small"],[3,"two-odd-max3"],[4,"two-odd-max4"]]){
 assert.ok(get(doc).includes("5,901"),"missing scoped low proof "+doc);
 closed[max]=total[max];
}
const m5=get("two-odd-max5-index");const pairs=new Map();
for(const r of two.filter(r=>r.max===5)){const k=r.o.join(",");pairs.set(k,(pairs.get(k)??0)+1);}
const seen5=new Set();
for(const l of m5.split("\n")){
 const m=l.match(/^\| \((\d+,\d+)\) \| (\d+) \| (.+) \|$/);
 if(!m)continue;
 const [_,k,all,cell]=m;
 assert.ok(!seen5.has(k));seen5.add(k);
 assert.equal(Number(all),pairs.get(k)??0);
 const proved=cell==="0"?0:[...cell.matchAll(/\[[^\]]+\]\([^)]+\.md\)/g)].length;
 assert.ok(proved<=Number(all)&&(proved>0||cell==="0"));closed[5]+=proved;
}
assert.ok([...pairs.keys()].every(x=>seen5.has(x)));
assert.ok(m5.includes("| **25** | **"+closed[5]+"** |"));
const key=(g,o,e)=>g+";"+o.join(",")+";"+e.join(",");
const nums=s=>s==="none"?[]:s.split(" + ").map(Number);
for(const [tail,small,large]of [["two-odd-middle-index",6,7],["two-odd-high-index",8,10]]){
 const ix=get(tail),expected=new Map(two.filter(x=>small<=x.max&&x.max<=large).map(x=>[key(x.max,x.o,x.e),x]));
 const n=expected.size;let hits=0;
 for(const l of ix.split("\n")){
  const m=l.match(/^\| (\d+) \| (\d+(?: \+ \d+)*) \| (none|\d+(?: \+ \d+)*) \| (?:(even|odd) \| )?(.+) \|$/);
  if(!m)continue;
  const [_,g,oo,ee,p,status]=m,max=Number(g),o=nums(oo),e=nums(ee);
  const r=expected.get(key(max,o,e));
  assert.ok(r,"unexpected or duplicate row "+l);expected.delete(key(max,o,e));
  if(p)assert.equal(p,e.includes(max)?"even":"odd");
  if(status!=="Open"){assert.ok(/^\[Excluded\]\([^)]+\.md\)$/.test(status));closed[max]++;hits++;}
 }
 assert.equal(expected.size,0);
 assert.ok(ix.includes("**"+hits+" of "+n+"** profiles excluded here."));
}
assert.ok(get("even-index").includes("**76 of the 76 quotas"));
assert.ok(get("four-odd-complete").includes("There are twenty quotas."));
assert.ok(get("six-odd").includes("exhaust 16,524 prefixes"));
const n2=closed.reduce((a,b)=>a+b,0),sum=76+n2+20+1;
console.log(JSON.stringify({twoOdd:total.slice(2).map((n,i)=>({maximum:i+2,excluded:closed[i+2],total:n})),lane:{excluded:sum,total:211,open:211-sum},remainingParity:"exactly two odd chains"}));
