"use strict";
const fs=require("node:fs"),os=require("node:os"),path=require("node:path");
const assert=require("node:assert/strict");
const {spawnSync}=require("node:child_process");
function hasRepeat(blocks){
 let s="123456";const seen=new Set([s]);
 const keep=t=>{s=t;if(seen.has(s))return false;seen.add(s);return true};
 for(const b of blocks){
  for(let i=0;i<+b;i++)if(!keep(s.slice(1)+s[0]))return true;
  if(!keep(s.slice(2)+s[1]+s[0]))return true;
 }
 return false;
}
for(const w of ["54","44","55555"])assert(hasRepeat(w));
const shapes=(function run(nmax,lossmax){
const P=s=>s?[...s].flatMap((a,i)=>P(s.slice(0,i)+s.slice(i+1)).map(x=>a+x)):[""],W=P("123456"),ix=new Map(W.map((x,i)=>[x,i])),O=W.map(x=>ix.get(x.slice(1)+x[0])),A=W.map(x=>ix.get(x.slice(2)+x[1]+x[0]));
const vs=new Uint8Array(720),steps=[],keep=[];let best=Array(nmax+1).fill(-1),calls=0;vs[0]=1;
function f(x,u,len){calls++;let v=x;const rem=[];for(let l=0;l<=5;l++){if(l&&vs[v])break;if(l){vs[v]=1;rem.push(v)}
const d=u+5-l;if(d<=nmax){best[d]=Math.max(best[d],len);const loss=4+2*d-len;if(loss<=lossmax)keep.push({deficit:d,n:len,loss,steps:[...steps,l],start:W[0],end:W[v],closes:A[v]===0});if(!vs[A[v]]){vs[A[v]]=1;steps.push(l);f(A[v],d,len+1);steps.pop();vs[A[v]]=0}}v=O[v]}for(const v of rem)vs[v]=0}
f(0,0,0);return {calls,best,keep};})(12,30);
const weight=x=>x===0?0:x===1?4:5;
const best=Array(13).fill(-Infinity);
const rows=[];
const closures=[];
for(const s of shapes.keep){
 const u=s.deficit,m=s.loss,x=5-s.steps[0],y=5-s.steps.at(-1);
 const e=2*u+m-weight(x)-weight(y);
 assert(e>=0);
 best[u]=Math.max(best[u],3*u-e);
 if(e<=21)rows.push([u,m,s.steps.join("")].join(" "));
 if(s.closes&&2*u+m<=20)closures.push([u,m,s.steps.join("")]);
}
assert.equal(shapes.keep.length,403051);
assert.deepEqual(best,[0,3,6,6,8,8,10,10,11,11,13,13,15]);
assert.deepEqual([...new Set(closures.map(([u,m])=>u+":"+m))].sort(),["0:0","2:7","6:7"]);
assert.deepEqual(closures.filter(s=>s[0]===0),[[0,0,"55555"]]);
assert.deepEqual(closures.filter(s=>s[0]===2),[[2,7,"44"]]);
assert.equal(closures.filter(s=>s[0]===6).length,15);
assert.equal(rows.length,6594);
const tmp=fs.mkdtempSync(path.join(os.tmpdir(),"har-endpoint-"));
function run(exe,args){
 let r;
 for(let t=0;t<=6;t++){
  r=spawnSync(exe,args.map(String),{encoding:"utf8",maxBuffer:8*1024*1024});
  if(r.error?.code!=="ETXTBSY"||t===6)break;
  Atomics.wait(new Int32Array(new SharedArrayBuffer(4)),0,0,50*(t+1));
 }
 if(r.error||r.status!==0)throw Error(r.error||r.stderr||("failed "+exe+", status "+r.status+", signal "+r.signal));
 return r;
}
try{
 const input=path.join(tmp,"chains"),exe=path.join(tmp,"paths");
 fs.writeFileSync(input,rows.join("\n")+"\n");
 run(process.env.CXX||"g++",["-O3","-std=c++20",path.join(__dirname,"verify-endpoint-paths.cpp"),"-o",exe]);
 const cases=[[5,858,30],[6,858,2607],[7,857,88],[7,858,303180],[8,857,14739],[8,858,24053838],[9,856,694],[9,857,1462211],[10,855,30],[10,856,73437],[11,855,2607]];
 for(const [u,r,calls] of cases){
  const res=run(exe,[input,u,r]);
  assert.equal(res.stdout.trim(),"");
  assert.match(res.stderr,new RegExp("prefixes "+calls+" bridges [0-9]+ profiles 0"));
  process.stdout.write(res.stderr);
 }
 const pos=path.join(tmp,"positive");
 run(process.env.CXX||"g++",["-O3","-std=c++20",path.join(__dirname,"verify-endpoint-overlap-paths.cpp"),"-o",pos]);
 for(const [u,r,max,expected] of [[6,858,3,1772],[7,857,1,60],[8,857,4,7858],[9,856,2,266]]){
  let seen=0;
  for(let s=1;s<=max;s++)for(let k=0;k<=s;k++){
   const res=run(pos,[input,u,r,s,k]);
   assert.equal(res.stdout.trim(),"");
   const m=res.stderr.match(/prefixes ([0-9]+) bridges [0-9]+ profiles 0/);
   assert(m);
   seen+=+m[1];
   process.stdout.write(res.stderr);
  }
  assert.equal(seen,expected);
 }
 for(const [u,r,max] of [[7,858,6],[8,858,9],[10,856,5],[11,855,3]]){
  for(let s=1;s<=max;s++)for(let k=0;k<=s;k++){
   const res=run(pos,[input,u,r,s,k]);
   assert.equal(res.stdout.trim(),"");
   assert.match(res.stderr,/profiles 0/);
   process.stdout.write(res.stderr);
  }
 }
 const mixed=path.join(tmp,"mixed");
 run(process.env.CXX||"g++",["-O3","-std=c++20",path.join(__dirname,"verify-endpoint-mixed-equality.cpp"),"-o",mixed]);
 const p=run(mixed,[0]).stdout.trim().split("\n");
 const c=run(mixed,[1]).stdout.trim().split("\n");
 assert.equal(p.length,4);
 assert.equal(c.length,1);
 assert([...p,...c].every(x=>x.startsWith("0:")));
 const more=path.join(tmp,"mixed-eight");
 run(process.env.CXX||"g++",["-O3","-std=c++20",path.join(__dirname,"verify-endpoint-mixed-eight.cpp"),"-o",more]);
 for(let s=1;s<=4;s++)for(let x=0;x<s;x++){
  for(const branch of [0,1]){
   const out=run(more,[input,4-s,x,branch,8]);
   assert(out.stdout.trim());
   assert(out.stdout.trim().split("\n").every(line=>line.startsWith("0:")));
   process.stdout.write(out.stderr);
  }
 }

 const relax=path.join(tmp,"relax");
 run(process.env.CXX||"g++",["-O3","-std=c++20",path.join(__dirname,"verify-endpoint-relax.cpp"),"-o",relax]);

 for(const u of [9,10,11,12]){
  const H=3*u-15;
  for(let x=0;x<=H;x++){
   const out=run(relax,[input,u,858,x,0]).stdout.trim().split(/\s+/).map(Number);
   assert.deepEqual(out,[u,858,x,0,H-x,9999]);
  }
  for(let x=0;x<=H-12;x++){
   const out=run(relax,[input,u,858,x+1,1,2,11]).stdout.trim().split(/\s+/).map(Number);
   assert.deepEqual(out,[u-2,858,x+1,1,H-12-x,9999]);
  }
  for(let x=0;x<=H-20;x++){
   const out=run(relax,[input,u,858,x+1,1,6,19]).stdout.trim().split(/\s+/).map(Number);
   assert.deepEqual(out,[u-6,858,x+1,1,H-20-x,9999]);
  }
 }
 const convolution=path.join(tmp,"convolution");
 run(process.env.CXX||"g++",["-O3","-std=c++20",path.join(__dirname,"verify-endpoint-mixed-relax.cpp"),"-o",convolution]);
 for(const u of [9,10,11,12]){
  const H=3*u-15;

  for(let n=1;n<=Math.floor(H/6);n++)for(let s=n;s<=H-5*n;s++){
   const E=H-s-5*n;
   const arr=[0,1].map(b=>run(convolution,[input,u,E,s-n,b]).stdout.trim().split(/\s+/).map(Number));
   assert(arr.every(a=>a.length===u+1&&a.every(Number.isInteger)));
   assert.equal(arr[1][0],0);
   let combined=arr[0];
   for(let t=0;t<n;t++){
    combined=combined.map((_,i)=>Math.min(...Array.from({length:i+1},(_,j)=>combined[j]+arr[1][i-j])));
   }
   assert(combined[u]>E);
   console.log("Mixed bound",u,n,s,E,combined[u]);
  }
 }
 // The one short A-only cycle accompanying one mixed piece leaves
 // at most three slack and at most S-2 repeated slots at deficit 12.
 for(let s=2;s<=5;s++)for(const branch of [0,1]){
  const ls=run(more,[input,5-s,s-2,branch,12]).stdout.trim().split("\n");
  assert(ls[0]&&ls.every(z=>z.startsWith("0:")));
 }
  function windingCensus(maxSlack){
 const src="1234567", O=s=>s.slice(1,6)+s[0]+s[6], Q=s=>s.slice(1)+s[0], B=s=>s.slice(2,6)+s[1]+s[6]+s[0];
 const cls=s=>{const i=s.indexOf("1");return s.slice(i)+s.slice(0,i)};
 let trials=0,closed=0,simple=0,winding=0;
 for(let n=1;n<=2*Math.floor(maxSlack/4);n++)for(let x=0;x<(1<<(2*n));x++){
  const len=Array.from({length:n},(_,i)=>4+(x>>i&1));
  const seam=Array.from({length:n},(_,i)=>x>>(i+n)&1);
  if(!seam.some(Boolean))continue;
  const e=len.reduce((a,l,i)=>a+(l===5?4:8)-(!seam[i]&&(l===4||len[(i+1)%n]===4)?4:0),0);
  if(e>maxSlack)continue;
  trials++;
  let state=src;const visits=[],cent=[];
  for(let i=0;i<n;i++){
   for(let j=0;j<len[i];j++){visits.push(state);state=O(state);}
   cent.push(visits.length);visits.push(state);state=(seam[i]?B:Q)(state);
  }
  if(state!==src)continue;
  closed++;
  const count=visits.length;
  if(new Set(visits).size!==count)continue;
  simple++;
  const ds=Array.from({length:count},(_,i)=>i),find=i=>ds[i]===i?i:find(ds[i]);
  for(let i=0;i<n;i++)if(!seam[i])ds[find(cent[i])]=find((cent[i]+1)%count);
  const edges=new Map();
  for(let i=0;i<n;i++)if(seam[i]||(len[i]===5&&len[(i+1)%n]===5)){
   const r=seam[i]?4:5,a=find((cent[i]-r+count)%count),b=find((cent[i]+1+r)%count);
   if(cls(visits[a])!==cls(visits[b])||edges.has(a))throw Error("invalid witness graph");
   edges.set(a,b);
  }
  let found=false;
  for(const k of edges.keys()){
   const seen=new Set();let z=k;
   while(edges.has(z)&&!seen.has(z)){seen.add(z);z=edges.get(z);}
   if(seen.has(z))found=true;
  }
  if(found)winding++;
 }
 return [trials,closed,simple,winding];
}
 assert.deepEqual(windingCensus(11),[12,0,0,0]);
 assert.deepEqual(windingCensus(14),[73,0,0,0]);
 assert.deepEqual(windingCensus(17),[369,8,8,0]);
 assert.deepEqual(windingCensus(20),[1713,32,8,0]);
 console.log("Unrestricted deficit bound: >=13 through length 5904.");


}finally{fs.rmSync(tmp,{recursive:true,force:true})}
