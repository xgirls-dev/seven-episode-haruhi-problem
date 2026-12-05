"use strict";
const a=require("node:assert/strict"),fs=require("node:fs");
const r=JSON.parse(fs.readFileSync(process.argv[2]??"reach.json"));
const pairs=JSON.parse(fs.readFileSync(process.argv[3]??"envelope-members.json"));
a.deepEqual(r.pair,[2,34]);
const byMask=new Map(),byKey=new Map(),all=(1n<<720n)-1n;
const sum=rs=>rs.reduce((n,x)=>n+x.count,0);
function pop(x){let n=0;while(x){x&=x-1n;n++;}return n;}
for(const x of r.open){
 a.equal(x.R,58);a.equal(x.key,x.mask+":"+x.suffix);
 a.ok(Number.isSafeInteger(x.count)&&x.count>0&&!byKey.has(x.key));
 a.match(x.suffix,/^[0-6]{3}$/);a.equal(new Set(x.suffix).size,3);
 a.match(x.mask,/^[0-9a-f]+$/);
 const m=BigInt("0x"+x.mask);a.ok(m<=all);a.equal(pop(all^m),314);
 byKey.set(x.key,{...x,m});
 if(!byMask.has(x.mask))byMask.set(x.mask,[]);
 byMask.get(x.mask).push(x);
}
a.equal(r.open.length,21213);a.equal(sum(r.open),579176);
const groups=[],single=[];
for(const g of byMask.values()){
 if(g.length===1){single.push(g[0]);continue;}
 const {mask,R}=g[0],suffixes=g.map(x=>x.suffix).sort();
 a.equal(new Set(suffixes).size,g.length);
 const ids=k=>[...new Set(g.flatMap(x=>x[k]))].sort((p,q)=>p-q);
 groups.push({key:mask+":"+suffixes.join(","),mask,R,suffixes,count:sum(g),roots:ids("roots"),terminals:ids("terminals"),members:g.map(x=>x.key).sort()});
}
a.equal(groups.length,2608);a.equal(sum(groups),335000);a.equal(single.length,9689);a.equal(sum(single),244176);
const eligible=new Set(single.map(x=>x.key)),used=new Set(),envelopes=[],envelopeKeys=new Set();
for(const p of pairs){
 a.ok(Array.isArray(p)&&p.length>=2&&p.length<=4&&new Set(p).size===p.length);
 for(const k of p){a.ok(eligible.has(k)&&!used.has(k),"overlapping envelope membership");used.add(k);}
 const xs=p.map(k=>byKey.get(k)),suffixes=[...new Set(xs.map(x=>x.suffix))].sort();
 const mask=xs.reduce((m,x)=>m&x.m,all).toString(16),needed=all^xs.reduce((m,x)=>m|x.m,0n),need=needed.toString(16),lost=314-pop(needed);
 a.ok(lost>=1&&lost<=16);
 const key=mask+":"+suffixes.join(",")+":"+need;
 a.ok(!envelopeKeys.has(key));envelopeKeys.add(key);
 envelopes.push({key,mask,need,suffixes,count:sum(xs),R:58,members:p,lost});
}
const remainder=single.filter(x=>!used.has(x.key));
a.equal(sum(remainder)+sum(envelopes)+sum(groups),579176);
a.equal(single.length,remainder.length+envelopes.reduce((n,x)=>n+x.members.length,0));
for(const [name,rows] of [["group",groups],["single",remainder],["envelope",envelopes]])fs.writeFileSync(name+"-input.json",JSON.stringify(rows));
console.log(JSON.stringify({groups:groups.length,singles:remainder.length,envelopes:envelopes.length,
  groupPlacements:sum(groups),singlePlacements:sum(remainder),envelopePlacements:sum(envelopes)}));
