"use strict";
const fs=require("node:fs"),path=require("node:path"),cp=require("node:child_process"),crypto=require("node:crypto"),assert=require("node:assert/strict");
const exact=require("./verify-defect17-exact-shortfall.js"),pack2=require("./verify-defect17-two-link-packing.js"),pack1=require("./verify-defect17-one-link-packing.js"),screen=require("./screen-defect17-complements.js");
const all=require("./verify-defect17-joint-proven-support.js"),base=require("./verify-defect17-ordinary-triple-repairs.js");
const prior=require("./defect17-ordinary-triple-repairs.json"),oldCaps=require("./defect17-capped-support-expanded.json").support.caps;
const ways={
 1:[[1,0,0],[0,1,0],[0,0,1]],
 2:[[2,0,0],[0,2,0],[0,0,2],[1,1,0],[1,0,1],[0,1,1]]
};
const key=u=>u.slice().sort((a,b)=>a-b).join(",");
function validate(m){
 const {fresh,repairs}=base.claims(prior),proved=[null,new Set(fresh.map(key)),new Set(repairs.map(key))];
 const seen=new Set(),cases=[];
 for(const p of m.plans){
  assert.ok(Number.isSafeInteger(p.i)&&!seen.has(p.i)&&proved[p.lower]?.has(key(p.ids)));seen.add(p.i);
  assert.deepEqual(p.groups.map(g=>g.loss),ways[p.lower]);
  assert.deepEqual(p.groups.map(g=>g.repair),ways[p.lower].map((z,i)=>i));
  for(const g of p.groups)cases.push([p.i,g.repair]);
 }
 assert.equal(cases.length,m.results.length);
 const negatives={2:[],3:[]};
 let j=0;
 for(const p of m.plans){
  let found=false;
  for(const g of p.groups){
   const [tag,...d]=m.results[j].split(" ");const x=d.map(Number);
   assert.equal(tag,"CASE");assert.ok(x.length===13&&x.every(Number.isSafeInteger));
   assert.deepEqual(x.slice(0,2),cases[j]);assert.deepEqual(x.slice(2,5).sort(),[0,1,2]);
   assert.ok(x[5]>=x[6]&&x[6]>=0&&x[7]>=0);
   if(x[8]<0)assert.ok(x.slice(8).every(v=>v===-1));else{assert.ok(x.slice(8).every(v=>v>=0));found=true;}
   j++;
  }
  if(!found)negatives[p.lower+1].push(p.ids);
 }
 return negatives;
}
function grid(d,r,m){
 const {D,scope,near}=exact.prepare(d,r);
 const scene=pack2.twoLinkCatalogues(D,scope.P,near),lit=pack2.twoLinkCatalogues(D,scope.P,{...near,makeCatalogue:(cap,opts)=>near.makeCatalogue(cap,opts,false)});
 const C=new Map();near.permutations("0","123456",w=>C.set(w,C.size));assert.equal(C.size,720);
 const memo=new Map();
 function get(id,lost){
  const k=id+"/"+lost;if(memo.has(k))return memo.get(k);
  const s=id>>6,h=id&63,cap=scene.capAt(s,h);assert.ok(s>=0&&s<=2&&Number.isInteger(cap)&&cap===(oldCaps[id]??scope.P[s]?.[h]));
  const rows=cap-lost,classes=6*rows-h;assert.ok(rows>=1&&classes>=1&&classes<=720);
  const a=scene.at(s,h,rows),b=lit.at(s,h,rows);
  const code=x=>x.rows.map(q=>q.map(w=>{assert.ok(C.has(w));return C.get(w);}).sort((u,v)=>u-v).join(" ")).sort();
  const u=code(a),v=code(b);assert.deepEqual(u,v);assert.equal(a.raw,b.raw);assert.equal(a.R,rows);
  assert.ok(u.every(s=>s.split(" ").length===classes));
  const z={id,lost,cap,rows,classes,n:u.length,raw:a.raw,text:u};memo.set(k,z);return z;
 }
 const body=[];
 for(const p of m.plans)for(const g of p.groups){
  const q=p.ids.map((id,j)=>get(id,g.loss[j]));
  assert.deepEqual(q.map(({text,...x})=>x),g.role);
  body.push([p.i+" "+g.repair,...q.flatMap(z=>[z.classes+" "+z.n,...z.text])].join("\n"));
 }
 const raw=body.length+"\n"+body.join("\n")+"\n";
 assert.equal(crypto.createHash("sha256").update(raw).digest("hex"),m.sha);
 return raw;
}
function count(d,r,m,n){
 const {scope,overlay,joint,g1,g2,g3}=all.prepare(d,r),old=base.claims(prior);
 for(const p of prior.plans)for(const {id,cap}of p.groups[0].role){
  if(id in joint.caps)assert.equal(joint.caps[id],cap);else joint.caps[id]=cap;
 }
 joint.neg.push(...old.fresh);
 joint.demands=[...(joint.demands??[]),...old.repairs];
 const run=x=>pack1.mixedShortfallOnly(scope,g1,g2,g3,all.triples,x,overlay,screen);
 const before=run(joint);assert.deepEqual(before,prior.after);
 const next={...joint,demands:[...joint.demands,...n[2]],demands3:[...joint.demands3,...n[3]]};
 const after=run(next);
 assert.ok(after.profiles.every((v,i)=>v<=before.profiles[i]));
 assert.deepEqual(after,m.after);
 return {before,after};
}
if(require.main===module){
 const [d,r,bin,out,mode]=process.argv.slice(2);
 assert.ok(d&&r&&bin&&out&&(!mode||mode==="packing-only"||mode==="census-only"));
 const m=require("./defect17-ordinary-triple-deeper.json"),n=validate(m);
 if(mode!=="census-only"){
  const raw=grid(d,r,m);fs.writeFileSync(out,raw);
  for(const method of ["bits","literal"]){
   const x=cp.spawnSync(path.resolve(bin),[path.resolve(out),method],{encoding:"utf8",maxBuffer:4<<20});
   if(x.error)throw x.error;assert.equal(x.status,0,x.stderr);
   assert.deepEqual(x.stdout.trimEnd().split("\n"),m.results);
  }
  console.log(JSON.stringify({packing:{demand2:n[2].length,demand3:n[3].length}}));
 }
 if(mode!=="packing-only")console.log(JSON.stringify(count(d,r,m,n)));
}
module.exports={validate,grid,count};
