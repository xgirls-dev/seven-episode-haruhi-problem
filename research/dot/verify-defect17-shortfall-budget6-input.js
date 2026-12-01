"use strict";
const assert=require("node:assert/strict"),fs=require("node:fs"),crypto=require("node:crypto");
const prior=require("./defect17-shortfall-budget34.json");
const base=require("./verify-defect17-exact-shortfall.js"),screen=require("./screen-defect17-complements.js");
function generate(dPath,rPath){
 const {D,near,scope}=base.prepare(dPath,rPath),c0=screen.capRows(D).cap[0];
 for(let h=0;h<=66;h++){
  assert.ok(c0[h]<=5+2*h);
  if(h>42)assert.ok(c0[h]<2*h-1);
  if(h%2)assert.ok(c0[h]<4+2*h);
 }
 const S=[];
 for(let h=0;h<=42;h++)for(let d=0;d<=6;d++){const r=5+2*h-d;if(r>0&&r<=c0[h])S.push([h,r]);}
 const a=near.makeCatalogue(c0,S,true),b=near.makeCatalogue(c0,S,false);
 const formal=c=>({groups:c.groups,entries:c.db.map(x=>[x.exit,x.es])});
 assert.deepEqual(formal(a),formal(b));
 assert.equal(a.db.length,7807);
 const caps=Array.from({length:11},(_,s)=>Array.from({length:43},(_,h)=>scope.P[s]?.[h]??-99999));
 for(const [s,h,old,r]of prior.overlay["4"].drops)if(s<=10&&h<=42){
  assert.equal(caps[s][h],old);caps[s][h]=r;
 }
 const lines=caps.map(r=>r.join(" "));lines.push(String(a.db.length));
 const by=Array(7).fill(0);
 for(const g of a.groups)for(const i of g.ids){
  const t=a.db[i],d=5+2*g.h-g.l;
  assert.ok(0<=d&&d<=6&&t.es[0]==="0123456"&&t.es.length===6*g.l-g.h);
  by[d]++;
  lines.push([g.h,d,t.exit,t.es.length,...t.es].join(" "));
 }
 assert.deepEqual(by,[3,15,47,133,454,1655,5500]);
 const out=lines.join("\n")+"\n",sha=crypto.createHash("sha256").update(out).digest("hex");
 assert.equal(sha,"e46e3a51e29d3029e85092c5b6b8915ac9f80419b72663c2fc9f88b2b6ab1a29");
 return {out,sha,by};
}
if(require.main===module){
 const [d,r,p]=process.argv.slice(2);assert.ok(d&&r&&p);
 const {out,sha,by}=generate(d,r);
 if(fs.existsSync(p))assert.equal(fs.readFileSync(p,"utf8"),out);else fs.writeFileSync(p,out);
 console.log(JSON.stringify({sha,by}));
}
module.exports={generate};
