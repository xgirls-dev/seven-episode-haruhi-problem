"use strict";
const fs=require("node:fs"),assert=require("node:assert/strict"),pack=require("./verify-defect17-one-link-packing.js"),screen=require("./screen-defect17-complements.js");
const joint=require("./verify-defect17-joint-proven-support.js");
const old=require("./defect17-ordinary-triple-repairs.json"),oldClaims=require("./verify-defect17-ordinary-triple-repairs.js").claims(old);
const prev=require("./defect17-ordinary-triple-deeper.json"),deep=require("./verify-defect17-ordinary-triple-deeper.js").validate(prev);
const [d,r]=process.argv.slice(2);assert.ok(d&&r);
const proof=require("./defect17-native-full-load-pairs.json");
const packed=proof.pairs.map((ids,i)=>{
 const t=proof.chosen[i],role=ids.map(id=>t.role.find(x=>x.id===id));
 assert.ok(role.every(Boolean));return {ids,role};
});
const q=joint.prepare(d,r);
const {scope,overlay,joint:J,g1,g2,g3}=q;
for(const p of old.plans)for(const {id,cap}of p.groups[0].role){
 if(id in J.caps)assert.equal(J.caps[id],cap);else J.caps[id]=cap;
}
J.neg.push(...oldClaims.fresh);
J.demands=[...(J.demands??[]),...oldClaims.repairs,...deep[2]];
J.demands3=[...J.demands3,...deep[3]];
const screenIt=X=>pack.mixedShortfallOnly(scope,g1,g2,g3,joint.triples,X,overlay,screen);
assert.deepEqual(proof.census.before,prev.after);
const extra={...J,caps:{...J.caps},neg:J.neg.slice()};
const key=a=>a.slice().sort((x,y)=>x-y).join(",");
const have=new Set(J.neg.map(key));
for(const p of packed){
 assert.ok(!have.has(key(p.ids)));have.add(key(p.ids));
 for(const {id,cap}of p.role){
  if(id in extra.caps)assert.equal(cap,extra.caps[id]);else extra.caps[id]=cap;
  assert.equal(cap,scope.P[id>>6][id&63]);
 }
 extra.neg.push(p.ids);
}

const repair=require("./defect17-native-pair-repairs.json");
const proved2=repair.neg;
assert.ok(proved2.every(ids=>proof.pairs.some(p=>key(ids)===key(p))));
const fresh=require("./defect17-ranked-new-pairs.json");
const final={...extra,demands:[...extra.demands,...proved2],neg:extra.neg.slice(),caps:{...extra.caps}};
for(const p of fresh.chosen){
 if(!fresh.neg.some(ids=>key(ids)===key(p.ids)))continue;
 const k=key(p.ids);assert.ok(!have.has(k));have.add(k);
 final.neg.push(p.ids);
 for(const {id,cap} of p.role){
  assert.equal(cap,scope.P[id>>6][id&63]);
  if(id in final.caps)assert.equal(final.caps[id],cap);else final.caps[id]=cap;
 }
}

const more=require("./defect17-ranked-pair-repairs.json");
const oldNeg=new Set(final.neg.map(key)),oldD2=new Set([...final.demands,...final.demands3,...final.demands4].map(key));
assert.ok(more.neg.every(ids=>oldNeg.has(key(ids))&&!oldD2.has(key(ids))));
for(const p of more.chosen)for(const g of p.groups)for(const {id,cap} of g.role){
 assert.equal(cap,scope.P[id>>6][id&63]);
 if(id in final.caps)assert.equal(final.caps[id],cap);else final.caps[id]=cap;
}
const afterRepair={...final,demands:[...final.demands,...more.neg]};

const bundle=require("./defect17-ranked-pair-two-loss.json");
const oldRepairs=new Set(more.neg.map(key));
assert.ok(bundle.demand3.every(p=>oldRepairs.has(key(p))));
assert.ok(bundle.lossBoxes.every(([a,b,u,v])=>oldRepairs.has(key([a,b]))&&u+v===2));
const one={...afterRepair,demands3:[...afterRepair.demands3,...bundle.demand3]};
const expanded={...one,lossBoxes:bundle.lossBoxes};
assert.deepEqual(certPrior(),bundle.census.after);
function certPrior(){return require("./defect17-cached-pair-closure.json").census.before;}
const cert=require("./defect17-cached-pair-closure.json");
const p0={...expanded,neg:expanded.neg.slice(),caps:{...expanded.caps}};
const exists=new Set(expanded.neg.map(key));
for(const p of cert.chosen){
 const k=key(p.ids);if(!cert.neg.some(ids=>key(ids)===k))continue;
 assert.ok(!exists.has(k));exists.add(k);p0.neg.push(p.ids);
 for(const {id,cap}of p.role){
  if(id in p0.caps)assert.equal(p0.caps[id],cap);else p0.caps[id]=cap;
  assert.equal(cap,scope.P[id>>6][id&63]);
 }
}

const tail=require("./read-defect17-cached-pair-tail.js")();
const next={...p0,neg:p0.neg.slice(),caps:{...p0.caps}};
const denied=new Set(tail.neg.map(key));
for(const p of tail.chosen){
 const k=key(p.ids);if(!denied.has(k))continue;assert.ok(!exists.has(k));exists.add(k);
 next.neg.push(p.ids);
 for(const {id,cap} of p.role){
  assert.equal(cap,scope.P[id>>6][id&63]);
  if(id in next.caps)assert.equal(cap,next.caps[id]);else next.caps[id]=cap;
 }
}
assert.deepEqual(require("./defect17-cached-pair-exhaustion.json").census.before,tail.census.after);
const all=require("./read-defect17-cached-pair-exhaustion.js")(),roleBank=all.roles;
const full={...next,neg:next.neg.slice(),caps:{...next.caps}};
const known=new Set(full.neg.map(key));
const proven=new Set(all.neg.map(key)),N={geometric:0,capacity:0,alreadyKnown:0};
for(const p of all.chosen)if(known.has(key(p.ids)))assert.ok(proven.has(key(p.ids)));
for(const {id,cap} of roleBank){
 assert.equal(cap,scope.P[id>>6][id&63]);
 if(id in full.caps)assert.equal(full.caps[id],cap);else full.caps[id]=cap;
}
function insert(ids,g){
 const k=key(ids);
 if(known.has(k)){N.alreadyKnown++;return;}
 known.add(k);full.neg.push(ids);N[g]++;
}
for(const p of all.neg)insert(p,"geometric");
for(let i=0;i<roleBank.length;i++)for(let j=i;j<roleBank.length;j++)if(roleBank[i].size+roleBank[j].size>720)insert([roleBank[i].id,roleBank[j].id],"capacity");
assert.equal(N.geometric+N.capacity+N.alreadyKnown,all.negative+all.capacity);
assert.deepEqual(require("./defect17-pairwise-live-triplets.json").census.before,all.census.after);
const tri=require("./read-defect17-pairwise-live-triplets.js")();
const next3={...full,neg:full.neg.slice()},has=new Set(full.neg.map(key));
for(const a of tri.prior)assert.ok(has.has(key(a)));
let added=0,existing=0;
for(const p of tri.neg){
 const k=key(p);if(has.has(k)){existing++;continue;}
 has.add(k);next3.neg.push(p);added++;
}
assert.equal(added+existing,tri.neg.length);
assert.deepEqual(require("./defect17-triple-bank-sharp.json").census.before,tri.census.after);
const sharp=require("./read-defect17-triple-bank-sharp.js")(),next4={...next3,neg:next3.neg.slice()};
for(const p of sharp.prior)assert.ok(has.has(key(p)));
let newCount=0,priorCount=0;
for(const p of sharp.neg){
 const k=key(p);if(has.has(k)){priorCount++;continue;}
 has.add(k);next4.neg.push(p);newCount++;
}
assert.equal(newCount+priorCount,sharp.neg.length);
assert.deepEqual(require("./defect17-quadruple-bank-692.json").census.before,sharp.census.after);
const quad=require("./read-defect17-quadruple-bank-692.js")(),final4={...next4,neg:next4.neg.slice()};
let qFresh=0,qSeen=0;
for(const p of quad.neg){
 const k=key(p);if(has.has(k)){qSeen++;continue;}
 has.add(k);final4.neg.push(p);qFresh++;
}
const before=screenIt(final4);assert.deepEqual(before,quad.census.after);
const top=require("./read-defect17-quadruple-bank-683.js")(),S={...final4,neg:final4.neg.slice()};
let bFresh=0,bSeen=0;
for(const p of top.neg){const k=key(p);if(has.has(k)){bSeen++;continue;}has.add(k);S.neg.push(p);bFresh++;}
const after=screenIt(S);
assert.equal(bFresh+bSeen,top.neg.length);
assert.ok(after.profiles.every((x,i)=>x<=before.profiles[i]));
assert.deepEqual({before,after,added:bFresh,existing:bSeen},top.census);
console.log(JSON.stringify({before,after,added:bFresh,existing:bSeen}));
