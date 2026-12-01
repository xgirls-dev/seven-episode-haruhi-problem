"use strict";
const fs=require("node:fs"),path=require("node:path"),cp=require("node:child_process"),assert=require("node:assert/strict"),crypto=require("node:crypto");
const two=require("./verify-defect17-two-link-packing.js"),prev=require("./verify-defect17-exact-shortfall.js"),one=require("./verify-defect17-one-link-packing.js"),screen=require("./screen-defect17-complements.js");
const all=require("./verify-defect17-joint-proven-support.js");
const s9=require("./defect17-priority-shortfall9.json");
function build(d,r,manifest){
 const {D,scope,near}=prev.prepare(d,r);
 const scene=two.twoLinkCatalogues(D,scope.P,near);
 const lit=two.twoLinkCatalogues(D,scope.P,{...near,makeCatalogue:(cap,opts)=>near.makeCatalogue(cap,opts,false)});
 const classes=new Map();near.permutations("0","123456",w=>classes.set(w,classes.size));
 assert.equal(classes.size,720);
 const typed=new Map(),known=require("./defect17-capped-support-expanded.json").support.caps;
 function type(id,loss){
  const key=id+"/"+loss;if(typed.has(key))return typed.get(key);
  const g=id>>6,h=id&63,cap=scene.capAt(g,h),p=known[id]??scope.P[g]?.[h];
  assert.ok(g>=0&&g<=2&&Number.isInteger(cap)&&p===cap);
  const r=cap-loss,sz=6*r-h;assert.ok(r>=1&&sz>=1&&sz<=720);
  const a=scene.at(g,h,r),b=lit.at(g,h,r);
  const encode=x=>x.rows.map(row=>row.map(w=>{assert.ok(classes.has(w));return classes.get(w);}).sort((x,y)=>x-y).join(" ")).sort();
  const x=encode(a),y=encode(b);assert.deepEqual(x,y);assert.equal(a.raw,b.raw);
  assert.ok(a.R===r&&x.every(z=>z.split(" ").length===sz));
  const result={id,loss,cap,r,sz,n:x.length,raw:a.raw,x};typed.set(key,result);return result;
 }
 const groups=[],seen=new Set(),planIds=new Set();
 for(const p of manifest.plans){
  assert.ok(p.i>=0&&!planIds.has(p.i));planIds.add(p.i);
  assert.ok(p.kind==="fresh"||p.kind==="repair");
  assert.ok(p.ids.length===3&&p.ids.every(Number.isSafeInteger)&&p.ids[0]<=p.ids[1]&&p.ids[1]<=p.ids[2]);
  assert.ok(!seen.has(String(p.ids)));seen.add(String(p.ids));
  const expected=p.kind==="fresh"?[-1]:[0,1,2];assert.deepEqual(p.groups.map(g=>g.repair),expected);
  for(const g of p.groups){
   const q=p.ids.map((id,i)=>type(id,+(g.repair===i)));
   assert.deepEqual(q.map(({x,...m})=>m),g.role);
   groups.push([p.i+" "+g.repair,...q.flatMap(t=>[t.sz+" "+t.n,...t.x])].join("\n"));
  }
 }
 const grid=groups.length+"\n"+groups.join("\n")+"\n";
 assert.equal(crypto.createHash("sha256").update(grid).digest("hex"),manifest.sha);
 return grid;
}
function claims(manifest){
 const fresh=[],repairs=[];
 assert.equal(manifest.results.length,manifest.plans.reduce((s,p)=>s+p.groups.length,0));
 let j=0;
 for(const p of manifest.plans){
  let no=true;
  for(const g of p.groups){
   const [tag,...v]=manifest.results[j++].split(" ");const x=v.map(Number);
   assert.equal(tag,"CASE");assert.ok(x.length===13&&x.every(Number.isSafeInteger));
   assert.deepEqual(x.slice(0,2),[p.i,g.repair]);
   assert.deepEqual(x.slice(2,5).sort(),[0,1,2]);
   assert.ok(x[5]>=x[6]&&x[6]>=0&&x[7]>=0);
   const w=x.slice(8);
   if(w[0]<0)assert.ok(w.every(y=>y===-1));else{assert.ok(w.every(y=>y>=0));no=false;}
  }
  if(no)(p.kind==="fresh"?fresh:repairs).push(p.ids);
 }
 return {fresh,repairs};
}
function mixed(d,r,manifest){
 const x=all.prepare(d,r),{scope,overlay,supports,joint,g1,g2,g3}=x;
 const count=s=>one.mixedShortfallOnly(scope,g1,g2,g3,all.triples,s,overlay,screen);
 const before=count(supports);
 assert.deepEqual(before,s9.after);
 const both=count(joint);assert.deepEqual({before,both},manifest.joint);
 const {fresh,repairs}=claims(manifest);
 const key=x=>x.slice().sort((a,b)=>a-b).join(","),seen=new Set(joint.neg.map(key)),old=new Set((joint.demands??[]).map(key));
 for(const q of fresh)assert.ok(!seen.has(key(q)));
 for(const q of repairs)assert.ok(seen.has(key(q))&&!old.has(key(q)));
 const b={...joint,neg:[...joint.neg,...fresh],demands:[...(joint.demands??[]),...repairs],caps:{...joint.caps}};
 for(const p of manifest.plans)for(const z of p.groups[0].role){
  if(z.id in b.caps)assert.equal(b.caps[z.id],z.cap);else b.caps[z.id]=z.cap;
 }
 const after=count(b);
 assert.ok(after.profiles.every((c,i)=>c<=both.profiles[i]));
 assert.deepEqual(after,manifest.after);
 return {before,both,after,negative:{fresh:fresh.length,repair:repairs.length}};
}
if(require.main===module){
 const [d,r,bin,out,mode]=process.argv.slice(2);
 assert.ok(d&&r&&bin&&out&&(!mode||mode==="packing-only"||mode==="census-only"));
 const manifest=require("./defect17-ordinary-triple-repairs.json");
 if(mode!=="census-only"){
  const grid=build(d,r,manifest);fs.writeFileSync(out,grid);
  for(const method of ["bits","literal"]){
   const x=cp.spawnSync(path.resolve(bin),[path.resolve(out),method],{encoding:"utf8",maxBuffer:4<<20});
   if(x.error)throw x.error;assert.equal(x.status,0,x.stderr);
   assert.deepEqual(x.stdout.trimEnd().split("\n"),manifest.results);
  }
  const {fresh,repairs}=claims(manifest);console.log(JSON.stringify({packing:{new:fresh.length,repair:repairs.length}}));
 }
 if(mode!=="packing-only")console.log(JSON.stringify(mixed(d,r,manifest)));
}
module.exports={build,claims,mixed};
