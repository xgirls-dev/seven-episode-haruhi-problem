"use strict";
const assert=require("node:assert/strict"),fs=require("node:fs"),path=require("node:path"),os=require("node:os"),cp=require("node:child_process"),crypto=require("node:crypto");
const [grid,binary,mode]=process.argv.slice(2);
if(!grid||!binary||(mode!==undefined&&mode!=="coverage-only"))throw Error("usage: node VERIFY.js grid.txt binary [coverage-only]");
const body=fs.readFileSync(grid),sha=crypto.createHash("sha256").update(body).digest("hex");
assert.equal(sha,"c6d5c6ff5f6bb734cf5f38626a2d69019fe2e6917ef3afc9a8cbde47a399014e");
const low=body.toString().trim().split("\n").slice(12).flatMap((s,i)=>{
 const [h,d]=s.split(" ").slice(0,2).map(Number);
 return [0,5,7].includes(d)&&8*h+d<=32?[i]:[];
});
assert.deepEqual(low,Array.from({length:19},(_,i)=>i));
const m=require("./defect17-w102-ten-link-even-seven-five-low-roots.json"),n=m.alias.length;
assert.equal(n,15482);
m.alias.forEach((a,i)=>assert.ok(Number.isSafeInteger(a)&&a>=0&&a<=i&&m.alias[a]===a));
const flags=m.alias.map((a,i)=>+(a===i));
assert.equal(flags.reduce((a,b)=>a+b,0),6315);
function check(r,n){
 assert.equal(r.length,n);assert.ok(r.every(x=>Number.isSafeInteger(x)&&x>=0));
 assert.equal(r[0],9766);assert.deepEqual(r.slice(4,6),[0,0]);
 assert.equal(r[17],0);assert.equal(r[3],r.slice(6,18).reduce((a,b)=>a+b,0));
}
check(m.alias_row,21);assert.deepEqual(m.alias_row.slice(1,3),[0,1]);assert.deepEqual(m.alias_row.slice(18),[0,n,n]);assert.equal(m.alias_row[8],n);
assert.deepEqual(m.direct.map(r=>r.slice(1,3)),[[1,2],[2,18],[18,19]]);
for(const r of m.direct)check(r,18);
const done=new Set();
for(const r of m.first){
 check(r,21);assert.deepEqual(r.slice(1,3),[0,1]);assert.equal(r[20],n);
 assert.ok(0<=r[18]&&r[18]<r[19]&&r[19]<=n);
 let c=0;
 for(let i=r[18];i<r[19];i++)if(flags[i]){done.add(i);c++;}
 assert.equal(r[8],c);
}
assert.equal(done.size,6315);
if(mode==="coverage-only"){console.log("low-root manifest complete");process.exit(0);}
const env=Object.fromEntries(Object.entries(process.env).filter(([k])=>!k.startsWith("HARUHI_75_")&&!k.startsWith("HARUHI_MAX")));
const tmp=fs.mkdtempSync(path.join(os.tmpdir(),"haruhi-seven-five-"));
const rep=path.join(tmp,"reps.txt");fs.writeFileSync(rep,flags.join(" ")+"\n");
const run=(args,e)=>{
 const p=cp.spawnSync(path.resolve(binary),[path.resolve(grid),...args.map(String)],{env:{...env,...e},encoding:"utf8",maxBuffer:2_000_000});
 if(p.error)throw p.error;assert.equal(p.status,0,p.stdout+"\n"+p.stderr);return p.stdout.trim();
};
try{
 const cap="18446744073709551615",common={HARUHI_MAX6_MERGE:"1",HARUHI_75_INCIDENCE:"1"};
 for(const own of ["bits","literal"]){
  const a=run([0,1,cap,own,0,n],{...common,HARUHI_75_FIRST_ALIASES:"1"}).split("\n");
  assert.equal(a.length,n+1);assert.equal(a.pop(),m.alias_row.join(" "));
  m.alias.forEach((r,i)=>assert.equal(a[i],"ALIAS "+i+" "+r));
  for(const r of m.direct)
   assert.equal(run([r[1],r[2],cap,own],common),r.join(" "));
  for(const r of m.first)
   assert.equal(run([0,1,cap,own,r[18],r[19]],{...common,HARUHI_75_FIRST_REP_FILE:rep}),r.join(" "));
 }
 console.log("all nineteen low roots excluded");
}finally{fs.rmSync(tmp,{recursive:true,force:true});}
