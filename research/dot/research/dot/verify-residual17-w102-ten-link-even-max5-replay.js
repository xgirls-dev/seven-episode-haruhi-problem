"use strict";
const assert=require("node:assert/strict"),fs=require("node:fs"),os=require("node:os"),path=require("node:path"),cp=require("node:child_process"),crypto=require("node:crypto");
const m=require("./defect17-w102-ten-link-even-max5-manifest.json");
const N=1069;
const verifiedHash="e024205c6b0946b0420afad03295db4b40cac180b3e715102512aa9d40c4b2a2";
const steps={0:1936,1:2326,5:1269};
function validate(r,len){
 assert.equal(r.length,len);assert.ok(r.every(x=>Number.isSafeInteger(x)&&x>=0));
 assert.equal(r[0],N);assert.ok(0<=r[1]&&r[1]<r[2]&&r[2]<=N);
 assert.deepEqual(r.slice(4,6),[0,0]);assert.equal(r[17],0);
 assert.equal(r[3],r.slice(6,18).reduce((a,b)=>a+b,0));
}
function aliases(a,n){
 assert.equal(a.length,n);
 a.forEach((v,i)=>assert.ok(Number.isSafeInteger(v)&&v>=0&&v<=i&&a[v]===v));
 return a.map((v,i)=>+(v===i));
}
function mark(a,b,n,dst,flags){
 assert.ok(Number.isSafeInteger(a)&&Number.isSafeInteger(b)&&0<=a&&a<b&&b<=n);
 let count=0;
 for(let x=a;x<b;x++)if(!flags||flags[x]){dst.add(x);++count;}
 return count;
}
function missing(n,items,flags){
 return Array.from({length:n},(_,i)=>i).filter(i=>(!flags||flags[i])&&!items.has(i));
}
function certificate(){
 const roots=new Set();
 for(const r of m.direct){validate(r,18);assert.equal(mark(r[1],r[2],N,roots),r[7]);}
 const splitExpected=[0,1,5].filter(r=>!roots.has(r));
 assert.deepEqual(Object.keys(m.first).map(Number),splitExpected);
 for(const [tag,z] of Object.entries(m.first)){
  const root=Number(tag),n=steps[root],done=new Set();
  assert.equal(n,z.n);
  for(const r of z.first_full){
   validate(r,21);assert.deepEqual([r[1],r[2],r[20]],[root,root+1,n]);
   assert.equal(mark(r[18],r[19],n,done),r[8]);
  }
  if(root===0){
   const a=z.first_alias,flags=aliases(a,n),doneRep=new Set([...done].map(i=>a[i]));
   for(const r of z.first_reps){
    validate(r,21);assert.deepEqual([r[1],r[2],r[20]],[0,1,n]);
    assert.equal(mark(r[18],r[19],n,doneRep,flags),r[8]);
   }
   for(const [tag2,x] of Object.entries(z.second)){
    const first=Number(tag2),q=x.alias.length;
    assert.ok(Number.isSafeInteger(first)&&first>=0&&first<n&&flags[first]===1&&q>0);
    const sf=aliases(x.alias,q),done2=new Set();
    for(const r of x.rows){
     validate(r,24);assert.deepEqual([r[1],r[2],...r.slice(18,21),r[23]],[0,1,first,first+1,n,q]);
     assert.equal(mark(r[21],r[22],q,done2,sf),r[9]);
    }
    const miss=missing(q,done2,sf);assert.deepEqual(x.missing_reps,miss);
    if(miss.length===0)doneRep.add(first);
   }
   assert.deepEqual(z.missing_reps,missing(n,doneRep,flags));
   a.forEach((v,i)=>{if(doneRep.has(v))done.add(i);});
  }
  const miss=missing(n,done);
  assert.deepEqual(z.missing_first,miss);assert.equal(z.missing_count,miss.length);
  if(miss.length===0)roots.add(root);
 }
 const miss=missing(N,roots);
 assert.deepEqual(m.missing_roots,miss);assert.equal(m.complete,miss.length===0);
 console.log(JSON.stringify({complete:m.complete,roots:roots.size,missing:miss}));
}
function run(bin,args,env){
 const q=cp.spawnSync(bin,args.map(String),{encoding:"utf8",env});
 if(q.error)throw q.error;
 assert.equal(q.status,0,q.stdout+"\n"+q.stderr);
 return q.stdout.trim();
}
function checkAlias(raw,alias,prefix,second){
 const rows=raw.split("\n");
 const finish=rows.pop().split(" ").map(Number);
 validate(finish,second===undefined?18:21);
 assert.deepEqual(finish.slice(1,3),[0,1]);
 assert.equal(rows.length,alias.length);
 if(second===undefined)assert.equal(finish[8],alias.length);
 else{
  assert.equal(finish[9],alias.length);
  assert.deepEqual(finish.slice(18),[second,second+1,steps[0]]);
 }
 alias.forEach((v,i)=>assert.equal(rows[i],prefix+" "+i+" "+v));
}
function main(){
 const [geometry,binary,mode]=process.argv.slice(2);
 if(!geometry||!binary||mode!==undefined&&!["coverage-only","smoke"].includes(mode))
  throw Error("usage: node REPLAY.js geometry.txt binary [coverage-only|smoke]");
 const input=path.resolve(geometry),bin=path.resolve(binary);
 assert.equal(crypto.createHash("sha256").update(fs.readFileSync(input)).digest("hex"),verifiedHash);
 certificate();
 if(mode==="coverage-only")return;
 if(mode!=="smoke")assert.ok(m.complete);
 const tmp=fs.mkdtempSync(path.join(os.tmpdir(),"haruhi-max5-replay-"));
 try{
  const env=Object.fromEntries(Object.entries(process.env).filter(([k])=>!k.startsWith("HARUHI_MAX5_")));
  env.HARUHI_MAX5_POSE=path.join(tmp,"pose.cache");
  const budget="18446744073709551615";
  run(bin,[input,0,0,budget,"bits"],{...env,HARUHI_MAX5_MAKE_POSE:"1"});
  const rowsMode=(rows)=>mode==="smoke"?rows.slice(0,1):rows;
  for(const own of ["bits","literal"]){
   const replay=(r,more={})=>{
    const args=[input,r[1],r[2],budget,own];
    for(let i=18;i<r.length;i+=3)args.push(r[i],r[i+1]);
    assert.equal(run(bin,args,{...env,...more}),r.join(" "));
   };
   for(const r of rowsMode(m.direct))replay(r);
   for(const [root,z] of Object.entries(m.first)){
    for(const r of rowsMode(z.first_full))replay(r);
    if(root!=="0")continue;
    const file=path.join(tmp,"first.txt");
    checkAlias(run(bin,[input,0,1,budget,"alias-first-"+own],env),z.first_alias,"ALIAS 0");
    fs.writeFileSync(file,z.first_alias.map((v,i)=>+(v===i)).join(" ")+"\n");
    for(const r of rowsMode(z.first_reps))replay(r,{HARUHI_MAX5_REPS:file});
    for(const [tag,x] of Object.entries(z.second)){
     const f=Number(tag),file2=path.join(tmp,"second.txt");
     checkAlias(run(bin,[input,0,1,budget,"alias-second-"+own,f,f+1],env),x.alias,"ALIAS 0",f);
     fs.writeFileSync(file2,x.alias.map((v,i)=>+(v===i)).join(" ")+"\n");
     for(const r of rowsMode(x.rows))replay(r,{HARUHI_MAX5_SECOND_REPS:file2});
    }
   }
  }
  console.log("dual replay passed");
 }finally{fs.rmSync(tmp,{recursive:true,force:true});}
}
main();
