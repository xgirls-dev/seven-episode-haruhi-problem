"use strict";
const fs=require("node:fs"),assert=require("node:assert/strict"),crypto=require("node:crypto");
const screen=require("./screen-defect17-complements.js");
const prior=require("./verify-defect17-exact-shortfall.js");
function generate(dPath,rPath){
const {D,near,scope}=prior.prepare(dPath,rPath);
const c0=screen.capRows(D).cap[0],hs=[23,24,26],options=[];
for(const h of hs){
 const r=scope.P[0][h];assert.equal(5+2*h-r,7);assert.equal(r,c0[h]);
 for(let l=0;l<=2;l++)options.push([h,r-l]);
}
const a=near.makeCatalogue(c0,options,true),b=near.makeCatalogue(c0,options,false);
const formal=t=>[t.groups,t.db.map(x=>[x.exit,x.es])];
assert.deepEqual(formal(a),formal(b));
const out=[String(a.groups.length)];
const counts=[];
for(const g of a.groups){
 const l=c0[g.h]-g.l;
 if(l===0)assert.equal(g.ids.length,{23:26,24:14,26:2}[g.h]);
 counts.push([g.h,l,g.ids.length]);out.push([g.h,l,g.ids.length].join(" "));
 for(const i of g.ids){
  const x=a.db[i];assert.equal(x.es.length,6*g.l-g.h);
  assert.equal(x.es[0],"0123456");out.push([x.es.length,...x.es].join(" "));
 }
}
const s=out.join("\n")+"\n";
return {grid:s,counts,sha:crypto.createHash("sha256").update(s).digest("hex")};
}
if(require.main===module){
 const [d,r,file]=process.argv.slice(2);assert.ok(d&&r&&file);
 const x=generate(d,r);fs.writeFileSync(file,x.grid);console.log(JSON.stringify({counts:x.counts,sha:x.sha}));
}
module.exports={generate};
