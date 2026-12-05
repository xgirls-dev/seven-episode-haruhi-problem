"use strict";
const a=require("node:assert/strict"),fs=require("node:fs");
const r=JSON.parse(fs.readFileSync(process.argv[2]??"reach.json"));
const pairs=JSON.parse(fs.readFileSync(process.argv[3]??"envelope-members.json"));
a.deepEqual(r.pair,[0,34]);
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
a.equal(r.open.length,10939);a.equal(sum(r.open),154386);
const groups=[],single=[];
for(const g of byMask.values()){
 if(g.length===1){single.push(g[0]);continue;}
 const {mask,R}=g[0],suffixes=g.map(x=>x.suffix).sort();
 a.equal(new Set(suffixes).size,g.length);
 const ids=k=>[...new Set(g.flatMap(x=>x[k]))].sort((p,q)=>p-q);
 groups.push({key:mask+":"+suffixes.join(","),mask,R,suffixes,count:sum(g),roots:ids("roots"),terminals:ids("terminals"),members:g.map(x=>x.key).sort()});
}
a.equal(groups.length,1751);a.equal(sum(groups),82384);a.equal(single.length,5265);a.equal(sum(single),72002);
const eligible=new Set(single.map(x=>x.key)),used=new Set(),envelopes=[],envelopeKeys=new Set();
for(const p of pairs){
 a.ok(Array.isArray(p)&&p.length===2&&p[0]!==p[1]);
 for(const k of p){a.ok(eligible.has(k)&&!used.has(k),"overlapping envelope membership");used.add(k);}
 const [x,y]=p.map(k=>byKey.get(k)),suffixes=[...new Set([x.suffix,y.suffix])].sort();
 const mask=(x.m&y.m).toString(16),need=(all^(x.m|y.m)).toString(16),distance=pop(x.m^y.m);
 a.ok(distance>=2&&distance<=32&&distance%2===0);a.equal(pop(BigInt("0x"+need)),314-distance/2);
 const key=mask+":"+suffixes.join(",")+":"+need;
 a.ok(!envelopeKeys.has(key));envelopeKeys.add(key);
 envelopes.push({key,mask,need,suffixes,count:x.count+y.count,R:58,members:p,distance});
}
const remainder=single.filter(x=>!used.has(x.key));
a.equal(sum(remainder)+sum(envelopes)+sum(groups),154386);
a.equal(single.length,remainder.length+2*envelopes.length);
for(const [name,rows] of [["group",groups],["single",remainder],["envelope",envelopes]])fs.writeFileSync(name+"-input.json",JSON.stringify(rows));
console.log(JSON.stringify({groups:groups.length,singles:remainder.length,envelopes:envelopes.length,
  groupPlacements:sum(groups),singlePlacements:sum(remainder),envelopePlacements:sum(envelopes)}));
