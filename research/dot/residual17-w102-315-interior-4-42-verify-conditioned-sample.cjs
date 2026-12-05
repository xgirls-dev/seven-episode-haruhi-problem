"use strict";
const a=require("node:assert/strict"),f=require("node:fs"),p=require("node:path"),os=require("node:os"),cp=require("node:child_process");
const head=p.join(__dirname,"residual17-w102-315-interior-4-42");
const read=x=>JSON.parse(f.readFileSync(x,"utf8"));
const reach=read(process.argv[2]??"reach.json"),sample=read(process.argv[3]??head+"-conditioned-sample.json");
a.deepEqual(reach.pair,[4,42]);a.equal(reach.orbits,5750);
const parent=reach.open.find(x=>x.key===sample.parent);
a.ok(parent,"archived parent is absent from the regenerated geometry");a.equal(parent.count,128);
const work=f.mkdtempSync(p.join(os.tmpdir(),"haruhi-conditioned-"));
const save=(n,x)=>f.writeFileSync(p.join(work,n),JSON.stringify(x)),load=n=>read(p.join(work,n));
const run=(program,...argv)=>cp.execFileSync(process.execPath,[program,...argv],{cwd:work,timeout:120000,stdio:"pipe"});
const root=head+"-conditioned.cjs",pair=head+"-pair.cjs",restore=p.join(__dirname,"residual17-w102-315-interior-6-40-restore.cjs");
try{
 let state=parent;
 for(let j=0;j<2;j++){
  save("parent.json",[state]);
  run(root,"prefix","parent.json");
  const a0=load("parents.json"),c=load("children.json");
  a.equal(a0.length,1);a.equal(a0[0].key,state.key);
  const branches=a0[0].cases;const live=branches.filter(x=>x.child);
  a.ok(!a0[0].defer);a.equal(live.length,1);a.equal(live[0].path.length,1);
  a.equal(c.length,1);a.equal(c[0].key,live[0].child);state=c[0];
 }
 a.equal(state.R,72);save("state.json",[state]);run(root,"pickroot","state.json");
 const part=load("root-partition.json");a.equal(part.out.length,1);a.equal(part.out[0].key,state.key);
 const ids=part.out[0].branches.flatMap(x=>x.key?[x.key]:[]);
 const supplied=[...sample.single,...sample.paired].map(x=>x.key);
 a.equal(new Set(supplied).size,supplied.length);
 a.deepEqual(new Set(ids),new Set(supplied),"missing or extraneous required root proof");
 for(const [list,program,flow,replay] of [[sample.single,root,"flow","replay"],[sample.paired,pair,"pairflow","pairreplay"]]){
  if(!list.length)continue;
  const keys=new Set(list.map(x=>x.key)),scope=part.states.filter(x=>keys.has(x.key));
  a.equal(scope.length,keys.size);save("input.json",scope);save("compact.json",list);
  run(program,flow,"input.json");run(restore,"flow.json","compact.json","restored.json");
  run(program,replay,"input.json","restored.json","checked.json");
  const z=load("checked.json");
  a.equal(z.weak.length,0);a.equal(z.todo.length,0);a.equal(z.c.length,list.length);
  a.deepEqual(new Set(z.c.map(x=>x.key)),keys);
 }
 console.log(JSON.stringify({parent:sample.parent,normalizedPlacements:parent.count,single:sample.single.length,paired:sample.paired.length,rootProofs:supplied.length}));
}finally{f.rmSync(work,{recursive:true,force:true});}
