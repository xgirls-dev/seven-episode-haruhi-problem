"use strict";
const fs=require("node:fs"),path=require("node:path"),os=require("node:os"),assert=require("node:assert/strict");
const {spawnSync}=require("node:child_process");
const p=s=>s?[...s].flatMap((c,i)=>p(s.slice(0,i)+s.slice(i+1)).map(t=>c+t)):[""];
const C=p("234567").map(a=>"1"+a);
const bit=new Map();
C.forEach((c,i)=>{for(let j=0;j<7;j++)bit.set((c+c).slice(j,j+6),1n<<BigInt(i))});
const O=s=>s.slice(1)+s[0],A=s=>s.slice(2)+s[1]+s[0];
const rings=new Map(),rotors=new Map();
for(const s of bit.keys()){
  let t=s,a=0n;
  for(let j=0;j<6;j++){a|=bit.get(t);t=O(t)}
  if(!rings.has(a))rings.set(a,s);
  t=s;a=0n;
  for(let j=0;j<5;j++){
    for(let k=0;k<6;k++){a|=bit.get(t);if(k<5)t=O(t)}
    t=A(t)
  }
  if(t!==s)throw Error("Rotor failed to close");
  if(!rotors.has(a))rotors.set(a,s);
}
if(rings.size!==840||rotors.size!==504)throw Error("Unexpected cycle-mask count");
const items=[...rings].map(([b,s])=>[b.toString(16),s,0]).concat([...rotors].map(([b,s])=>[b.toString(16),s,1]));



const newMasks=new Map();
for(const s of bit.keys()){
 let t=s,a=0n;
 for(const n of "3555355535553555"){
   for(let j=0;j<=+n;j++){a|=bit.get(t);if(j<+n)t=O(t)}
   t=A(t)
 }
 if(t!==s||a.toString(2).replaceAll("0","").length!==88)throw Error("88-class cycle");
 newMasks.set(a,s);
}
items.push(...[...newMasks].map(([b,s])=>[b.toString(16),s,2]));

assert.equal(newMasks.size,1260);
const temp=fs.mkdtempSync(path.join(os.tmpdir(),"haruhi-u23-"));
const dest=n=>path.join(temp,n);
function run(exe,args=[],file){
 const fd=file===undefined?null:fs.openSync(file,"w");
 try{
  let r;
  for(let i=0;i<=6;i++){
   r=spawnSync(exe,args.map(String),{stdio:["ignore",fd===null?"inherit":fd,"pipe"],encoding:"utf8"});
   if(r.error?.code!=="ETXTBSY"||i===6)break;
   Atomics.wait(new Int32Array(new SharedArrayBuffer(4)),0,0,50*(i+1));
  }
  if(r.error||r.status!==0)throw Error(r.error||r.stderr||("failed "+exe+", status "+r.status+", signal "+r.signal));
  process.stderr.write(r.stderr);
  return r.stderr;
 }finally{if(fd!==null)fs.closeSync(fd)}
}
function list(file){return fs.readFileSync(file,"utf8").trim().split("\n").filter(Boolean)}
function write(file,lines){fs.writeFileSync(file,lines.join("\n")+"\n");return file}
function compile(out,name){
 const flags=(process.env.HARUHI_CXX_FLAGS||"").trim().split(/\s+/).filter(Boolean);
 run(process.env.CXX||"g++",["-O3","-std=c++20",...flags,path.join(__dirname,name+".cpp"),"-o",dest(out)]);
}
function collect(input,base,extra,key){
 const out=dest(key+".cover");
 const stats=run(dest("cover"),[masks,input,base,extra],out).trim();
 return {out,stats};
}
function readShapes(file){return list(file).map(s=>{const [u,l,w,c]=s.split(" ");return {u:+u,l:+l,w,c:+c}})}
function emitShapes(f,shapes,test){return write(dest(f),shapes.filter(test).map(x=>[x.u,x.l,x.w].join(" ")))}
const masks=write(dest("masks"),items.map(([h,_,t])=>t+" "+h));
const jobs=Number(process.env.HARUHI_JOBS||2);
assert(Number.isInteger(jobs)&&jobs>=1&&jobs<=12);
function shardList(input,u,l,c,k,tag){
 const pre=dest("shards-"+tag);
 run(dest("ticket"),[input,u,l,c,k,0,0,0,jobs,pre,3]);
 const out=dest("merged-"+tag);
 run("sort",["-u",...Array.from({length:jobs},(_,i)=>pre+"."+i)],out);
 return out;
}
try{
 compile("shapes","verify-u22-shapes");
 compile("path","verify-u22-paths");
 compile("ticket","verify-u23-ticket");
 if(process.argv.includes("--benchmark")){
  run(dest("shapes"),[19,4],dest("bshapes"));
  const shape=emitShapes("binput",readShapes(dest("bshapes")),s=>s.u%2||s.l<=2);
  run(dest("path"),[shape,19,4,101,2,0,0],dest("bpath"));
  run("sort",["-u",dest("bpath")],dest("bref"));
  const shards=shardList(shape,19,4,101,2,"b");
  assert.equal(list(dest("bref")).length,12821);
  assert(fs.readFileSync(shards).equals(fs.readFileSync(dest("bref"))));
  console.log("Ticket partition and sequential U=19 profiles match.");
 }else{
  compile("cover","verify-u22-cover");
  compile("fill","verify-u22-fill");
  compile("mix","verify-u23-mix-cover");
  const shapeStats=run(dest("shapes"),[23,8],dest("shapes"));
  assert.match(shapeStats,/maxima 4 4 8 8 12 12 15 15 19 19 23 23 26 26 30 30 33 33 35 37 39 40 42 43/);
  const shapes=readShapes(dest("shapes"));
  assert.equal(shapes.length,28958);
  assert(shapes.every(s=>s.l>=0&&(s.u%2===0||s.l>=2)));
  assert.deepEqual(shapes.filter(s=>s.c&&s.l<=5).map(s=>[s.u,s.l,s.w]),[
   [8,5,"3555355535553555"],[8,5,"5355535553555355"],[8,5,"5535553555355535"],[8,5,"5553555355535553"],[0,0,"55555"]]);
  const cheap=emitShapes("cheap",shapes,s=>s.l<=3&&(s.u%2||s.l<=1));
  run(dest("path"),[cheap,23,3,91,1,1,0],dest("cheap-paths"));
  assert.equal(collect(dest("cheap-paths"),91,0,"cheap").stats,"0 0 31 0\n1 0 321 0\n1 1 24 0");
  const nonrotor=emitShapes("nonrotor",shapes,s=>s.u<=15&&s.l<=2&&(s.u%2||s.l===0));
  run(dest("path"),[nonrotor,15,2,90,0,0,0],dest("nonrotor-paths"));
  assert.equal(collect(dest("nonrotor-paths"),90,1,"nonrotor").stats,"0 0 732 0");
  const excess=emitShapes("excess",shapes,s=>s.l<=2&&(s.u%2||s.l===0));
  run(dest("path"),[excess,23,2,90,0,0,1],dest("repeat"));
  assert.equal(list(dest("repeat")).length,0);
  run(dest("path"),[excess,23,2,90,0,0,2],dest("partial"));
  run(dest("path"),[excess,23,2,90,0,0,3],dest("mixed"));
  assert.equal(list(dest("partial")).length,15228);
  assert.equal(list(dest("mixed")).length,66);
  const mixed=run(dest("mix"),[dest("partial"),dest("mixed"),masks,23,90],dest("mixed-cover"));
  assert.match(mixed,/buckets 11544 pairs 25999680 eligible 18 coverage 0/);
  assert.equal(list(dest("mixed-cover")).length,0);
  const zeroOnly=process.argv.includes("--zero-rotor");
  const minimum=process.argv.includes("--rotors")||zeroOnly?0:1;
  for(let k=zeroOnly?0:6;k>=minimum;k--){
   // Shift the budget by the fixed rotor count; the enumeration must
   // spend all remaining loss on the open path.
   const loss=8-k;
   const ss=emitShapes("rshapes",shapes,s=>s.l<=loss&&(s.u%2||s.l<=loss-2));
   const rr=shardList(ss,23,loss,97-7*k,0,"r"+k);
   if(k)run("sed",["-e","s/^0:0:/0:"+k+":/",rr],dest("r-normal"));else fs.copyFileSync(rr,dest("r-normal"));
   const cov=collect(dest("r-normal"),97,0,"r"+k);
   {
    const expect={0:"0 0 2098719 1674",1:"0 1 335131 209",2:"0 2 45917 8",3:"0 3 5332 0",4:"0 4 491 0",5:"0 5 31 0",6:""}[k];
    assert.equal(cov.stats,expect);
   }
   run(dest("fill"),[masks,cov.out,97,0],dest("exact-r"+k));
   if(k===0)assert.deepEqual(list(dest("exact-r0")),["0 1674 149872 60524"]);
   if(k===1)assert.deepEqual(list(dest("exact-r1")),["1 209 1682 196"]);
   if(k===2)assert.deepEqual(list(dest("exact-r2")),["2 8 61 31"]);
   for(const line of list(dest("exact-r"+k)))console.log(line);
  }
  console.log("Verified deficit-23 branches; minimum rotor count in rotor-only branch:",minimum);
 }
}finally{fs.rmSync(temp,{recursive:true,force:true})}
