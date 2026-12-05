"use strict";
const fs=require("fs"),a=require("node:assert/strict"),r=JSON.parse(fs.readFileSync("reach.json"));
a.deepEqual(r.pair,[2,32]);a.equal(r.raw,20797);a.equal(r.orbits,11438);
const sum=xs=>xs.reduce((z,x)=>z+x.count,0);
const keys=new Set();
for(const x of [...r.closed,...r.open]){a.ok(!keys.has(x.key));keys.add(x.key);a.equal(x.R,54);a.ok(Number.isSafeInteger(x.count)&&x.count>0);}
a.equal(keys.size,r.orbits);
a.equal(r.closed.length,5029);a.equal(sum(r.closed),53844);
a.ok(r.closed.every(x=>Number.isInteger(x.missing)&&x.missing>=0&&x.missing<720));
a.equal(r.open.length,6409);a.equal(sum(r.open),95472);
const m=new Map();
for(const x of r.open){a.equal(x.key,x.mask+":"+x.suffix);if(!m.has(x.mask))m.set(x.mask,[]);m.get(x.mask).push(x);}
const single=[],groups=[];
for(const g of m.values()){
 if(g.length===1){single.push(g[0]);continue;}
 const {mask,R}=g[0],suffixes=g.map(x=>x.suffix).sort();
 const ids=k=>[...new Set(g.flatMap(x=>x[k]))].sort((p,q)=>p-q);
 groups.push({key:mask+":"+suffixes.join(","),mask,R,suffixes,count:sum(g),
   roots:ids("roots"),terminals:ids("terminals"),members:g.map(x=>x.key).sort()});
}
a.equal(groups.length,568);a.equal(groups.reduce((n,x)=>n+x.members.length,0),2492);a.equal(sum(groups),37032);
a.equal(single.length,3917);a.equal(sum(single),58440);a.equal(sum(single)+sum(groups)+sum(r.closed),149316);
fs.writeFileSync("group-input.json",JSON.stringify(groups));
fs.writeFileSync("single-input.json",JSON.stringify(single));
