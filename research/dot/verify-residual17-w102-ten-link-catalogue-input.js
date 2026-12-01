"use strict";
const assert=require("node:assert/strict"),fs=require("node:fs"),crypto=require("node:crypto");
const prev=require("./verify-defect17-exact-shortfall.js"),over=require("./defect17-shortfall-budget34.json");
const [d,r,out]=process.argv.slice(2);
const {D,scope,near}=prev.prepare(d,r);
const c0=D.trim().split(/\r?\n/).find(s=>s.startsWith("0:")).split(":")[1].trim().split(/\s+/).map(Number);
const options=[];
for(let h=0;h<=42;h+=2)for(const delta of [0,1,2,3,4,5,6,7]){
 const rows=5+2*h-delta;
 if(rows>0&&rows<=c0[h])options.push([h,rows]);
}
const a=near.makeCatalogue(c0,options,true),b=near.makeCatalogue(c0,options,false);
const formal=c=>({groups:c.groups,entries:c.db.map(t=>[t.exit,t.es])});
assert.deepEqual(formal(a),formal(b));
const lines=Array.from({length:11},(_,k)=>Array.from({length:43},(_,h)=>scope.P[k]?.[h]??-99999));
for(const [s,h,was,now] of over.overlay["4"].drops)if(s<=10&&h<=42){assert.equal(lines[s][h],was);lines[s][h]=now;}
const data=lines.map(r=>r.join(" "));data.push(String(a.db.length));
const count={},lower=[];
for(const g of a.groups)for(const i of g.ids){
 const t=a.db[i],d=5+2*g.h-g.l;
 assert.ok(t.es[0]==="0123456"&&t.es.length===6*g.l-g.h&&[0,1,2,3,4,5,6,7].includes(d));
 if(g.h<4||g.h===4&&!d)lower.push(data.length-12);
 count[d]=(count[d]||0)+1;
 data.push([g.h,d,t.exit,t.es.length,...t.es].join(" "));
}
const s=data.join("\n")+"\n";fs.writeFileSync(out,s);console.log(JSON.stringify({count,lowRoots:lower,sha:crypto.createHash("sha256").update(s).digest("hex")}));
