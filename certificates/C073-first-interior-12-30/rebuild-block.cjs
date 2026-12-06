"use strict";
const a=require("node:assert/strict"),fs=require("node:fs");
const r=JSON.parse(fs.readFileSync(process.argv[2]));
const M=JSON.parse(fs.readFileSync(process.argv[3]));
a.deepEqual(r.pair,[12,30]);
const byMask=new Map(),byKey=new Map(),used=new Set(),all=(1n<<720n)-1n;
const sum=rs=>rs.reduce((n,x)=>n+x.count,0);
function pop(x){let n=0;while(x){x&=x-1n;n++;}return n;}
function mark(rs){for(const x of rs){a.ok(!used.has(x.key),"orbit assigned twice");used.add(x.key);}}
function put(map,k,x){if(!map.has(k))map.set(k,[]);map.get(k).push(x);}
for(const x of r.open){
 a.equal(x.R,50); a.equal(x.key,x.mask+":"+x.suffix);
 a.ok(Number.isSafeInteger(x.count)&&x.count>0&&!byKey.has(x.key));
 a.match(x.suffix,/^[0-6]{3}$/);a.equal(new Set(x.suffix).size,3);
 a.match(x.mask,/^[0-9a-f]+$/);const m=BigInt("0x"+x.mask);a.ok(m<=all);
 a.equal(pop(all^m),270);
 byKey.set(x.key,x);put(byMask,x.mask,x);
}
a.deepEqual(Object.keys(M).sort(),["envelopeMembers","groupKeys"]);
const group=[],envelope=[];
const groupByKey=new Map();
for(const [mask,xs] of byMask){
 if(xs.length<=1)continue;
 const suffixes=xs.map(x=>x.suffix).sort(), key=mask+":"+suffixes.join(",");
 a.equal(new Set(suffixes).size,suffixes.length);groupByKey.set(key,[xs,suffixes]);
}
for(const key of M.groupKeys){
 a.ok(groupByKey.has(key),"unknown group");
 const [xs,suffixes]=groupByKey.get(key);mark(xs);
 const {mask,R}=xs[0], ids=k=>[...new Set(xs.flatMap(x=>x[k]))].sort((i,j)=>i-j);
 group.push({key,mask,R,suffixes,count:sum(xs),roots:ids("roots"),terminals:ids("terminals"),members:xs.map(x=>x.key).sort()});
}
const ek=new Set();
for(const p of M.envelopeMembers){
 a.ok(Array.isArray(p)&&p.length>=2&&p.length<=16&&new Set(p).size===p.length);
 const xs=p.map(k=>{a.ok(byKey.has(k),"unknown envelope member");return byKey.get(k);});
 const units=new Map();
 for(const x of xs)put(units,x.mask,x);
 a.equal(units.size,2);
 for(const [mask,ys] of units)a.equal(byMask.get(mask).length,ys.length,"partial same-mask unit");
 mark(xs);
 const suffixes=[...new Set(xs.map(x=>x.suffix))].sort();a.ok(suffixes.length<=10);
 let inter=all,union=0n;
 for(const mask of units.keys()){const m=BigInt("0x"+mask);inter&=m;union|=m;}
 const needed=all^union,mask=inter.toString(16),need=needed.toString(16),lost=270-pop(needed);
 a.ok(lost>=1&&lost<=16);
 const key=mask+":"+suffixes.join(",")+":"+need;
 a.ok(!ek.has(key));ek.add(key);
 envelope.push({key,mask,need,suffixes,lost,R:50,count:sum(xs),members:p.slice().sort()});
}
const single=r.open.filter(x=>!used.has(x.key));
a.equal(used.size+single.length,r.open.length);
a.equal(sum(group)+sum(envelope)+sum(single),sum(r.open));
for(const [name,rs] of [["group",group],["envelope",envelope],["single",single]])
 fs.writeFileSync(name+"-input.json",JSON.stringify(rs));
console.log(JSON.stringify({group:group.length,envelope:envelope.length,single:single.length,
 groupPlacements:sum(group),envelopePlacements:sum(envelope),singlePlacements:sum(single)}));
