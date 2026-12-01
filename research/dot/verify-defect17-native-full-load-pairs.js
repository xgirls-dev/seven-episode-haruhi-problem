"use strict";
const fs=require("node:fs"),path=require("node:path"),cp=require("node:child_process"),assert=require("node:assert/strict"),crypto=require("node:crypto");
const prev=require("./verify-defect17-exact-shortfall.js"),m=require("./defect17-native-full-load-pairs.json");
const [d,r,chain,packer,out]=process.argv.slice(2);assert.ok(d&&r&&chain&&packer&&out);
const {D,scope}=prev.prepare(d,r);
fs.mkdirSync(out,{recursive:true});
const f=x=>path.resolve(out,x);
const spec=f("spec.json"),capfile=f("zero-cap.txt"),input=f("pairs.txt");
const c=scope.cap[0];assert.ok(c.every(Number.isSafeInteger));
fs.writeFileSync(capfile,c.length+" "+c.join(" ")+"\n");
fs.writeFileSync(spec,JSON.stringify({D,P:scope.P}));
function run(cmd,args){
 const z=cp.spawnSync(cmd,args,{encoding:"utf8",maxBuffer:64<<20});
 if(z.error)throw z.error;
 assert.equal(z.status,0,z.stderr);
 return z.stdout.trimEnd();
}
const roles=new Map(),groups=[];
for(const p of m.chosen){
 const data=p.ids.map(id=>{
  if(roles.has(id))return roles.get(id);
  const z=JSON.parse(run(process.execPath,[path.join(__dirname,"verify-defect17-native-role.js"),spec,String(id),chain,capfile]));
  assert.equal(z.id,id);assert.equal(z.cap,scope.P[id>>6][id&63]);
  roles.set(id,z);return z;
 });
 assert.deepEqual(data.map(({body,...x})=>x),p.role);
 assert.equal(p.load,720);assert.equal(data.reduce((s,x)=>s+x.size,0),720);
 groups.push([p.i+" -1",...data.flatMap(x=>[x.size+" "+x.n,...x.body])].join("\n"));
}
const bytes=groups.length+"\n"+groups.join("\n")+"\n";
assert.equal(crypto.createHash("sha256").update(bytes).digest("hex"),m.sha);fs.writeFileSync(input,bytes);
for(const mode of ["bits","literal"])assert.deepEqual(run(path.resolve(packer),[input,mode]).split("\n"),m.results);
for(const [i,p]of m.chosen.entries()){
 const z=m.results[i].split(" "),a=+z[3],b=+z[4];
 assert.ok(+z[6]>0);assert.equal(+z[6],p.role[a].n*p.role[b].n*5040);
 assert.deepEqual(z.slice(7),["0","0","-1","-1","-1","-1","-1"]);
 assert.deepEqual([p.ids[a],p.ids[b]],m.pairs[i]);
}
console.log(JSON.stringify({pairs:m.pairs,complete:m.results.length}));
