"use strict";
const fs=require("node:fs"),path=require("node:path"),cp=require("node:child_process"),assert=require("node:assert/strict"),crypto=require("node:crypto");
const m=require("./defect17-ranked-pair-two-loss.json"),old=require("./defect17-ranked-pair-repairs.json");
const ex=require("./verify-defect17-exact-shortfall.js");
const [d,r,chain,bin,out]=process.argv.slice(2);
assert.ok(d&&r&&chain&&bin&&out);
const {D,scope}=ex.prepare(d,r),c=scope.cap[0];
fs.mkdirSync(out,{recursive:true});
const f=x=>path.resolve(out,x);
const spec=f("spec.json"),cap=f("cap.txt"),grid=f("grid.txt");
fs.writeFileSync(spec,JSON.stringify({D,P:scope.P}));
fs.writeFileSync(cap,c.length+" "+c.join(" ")+"\n");
function run(cmd,args){
 const t=cp.spawnSync(cmd,args,{encoding:"utf8",maxBuffer:64<<20});
 if(t.error)throw t.error;assert.equal(t.status,0,t.stderr);
 return t.stdout.trimEnd();
}
const roles=new Map(),rows=[],seen=new Set();
function role(id,l){
 const k=id+"/"+l;if(roles.has(k))return roles.get(k);
 const a=JSON.parse(run(process.execPath,[path.join(__dirname,"verify-defect17-native-role-lost.js"),spec,String(id),String(l),chain,cap]));
 assert.equal(a.id,id);assert.equal(a.loss,l);assert.equal(a.cap,scope.P[id>>6][id&63]);assert.equal(a.rows,a.cap-l);
 roles.set(k,a);return a;
}
for(const p of m.chosen){
 assert.ok(!seen.has(p.i));seen.add(p.i);assert.ok(p.ids.length===2&&p.ids[0]<=p.ids[1]);
 assert.deepEqual(p.ids,old.neg[p.i]);
 assert.deepEqual(p.groups.map(x=>x.split),[0,1,2]);
 assert.deepEqual(p.groups.map(x=>x.loss),[[2,0],[1,1],[0,2]]);
 for(const g of p.groups){
  const u=p.ids.map((x,i)=>role(x,g.loss[i]));
  assert.deepEqual(u.map(({body,...v})=>v),g.role);
  rows.push([p.i+" "+g.split,...u.flatMap(a=>[a.size+" "+a.n,...a.body])].join("\n"));
 }
}
const data=rows.length+"\n"+rows.join("\n")+"\n";
assert.equal(crypto.createHash("sha256").update(data).digest("hex"),m.sha);fs.writeFileSync(grid,data);
for(const mode of ["bits","literal"])assert.deepEqual(run(path.resolve(bin),[grid,mode]).split("\n"),m.results);
const proved=[],boxes=[];let j=0,total=0,negative=0;
for(const p of m.chosen){
 const no=[];
 for(const g of p.groups){
  const t=m.results[j++].split(" ");
  assert.equal(t.slice(0,3).join(" "),"CASE "+p.i+" "+g.split);assert.equal(t.length,8);
  assert.ok(t[3]==="0"||t[3]==="1");
  if(t.slice(5).every(x=>x==="-1")){
   assert.equal(+t[4],5040*g.role[0].n*g.role[1].n);assert.ok(+t[4]>0);
   no.push(g.loss);negative++;
  }
  total+=+t[4];
 }
 if(no.length===3)proved.push(p.ids);else for(const row of no)boxes.push([...p.ids,...row]);
}
assert.equal(j,m.results.length);assert.deepEqual(proved,m.demand3);assert.deepEqual(boxes,m.lossBoxes);
console.log(JSON.stringify({demand3:proved.length,boxes:boxes.length,allocations:m.results.length,negative,tests:total}));
