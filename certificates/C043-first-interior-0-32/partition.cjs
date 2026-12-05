"use strict";
const fs=require("fs"),a=require("node:assert/strict"),r=JSON.parse(fs.readFileSync("reach.json"));
a.deepEqual(r.pair,[0,32]);a.equal(r.raw,7908);a.equal(r.orbits,5098);
const sum=xs=>xs.reduce((z,x)=>z+x.count,0);
const keys=new Set();
for(const x of [...r.closed,...r.open]){a.ok(!keys.has(x.key));keys.add(x.key);a.equal(x.R,54);a.ok(Number.isSafeInteger(x.count)&&x.count>0);}
a.equal(keys.size,r.orbits);
a.equal(r.closed.length,1845);a.equal(sum(r.closed),15722);
a.ok(r.closed.every(x=>Number.isInteger(x.missing)&&x.missing>=0&&x.missing<720));
a.equal(r.open.length,3253);a.equal(sum(r.open),43070);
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
a.equal(groups.length,505);a.equal(groups.reduce((n,x)=>n+x.members.length,0),1394);a.equal(sum(groups),20792);
a.equal(single.length,1859);a.equal(sum(single),22278);a.equal(sum(single)+sum(groups)+sum(r.closed),58792);
fs.writeFileSync("group-input.json",JSON.stringify(groups));
fs.writeFileSync("single-input.json",JSON.stringify(single));
