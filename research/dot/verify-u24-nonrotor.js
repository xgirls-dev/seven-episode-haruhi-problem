"use strict";
const fs=require("node:fs"),assert=require("node:assert/strict");
const os=require("node:os"),path=require("node:path");
const {spawnSync}=require("node:child_process");
const {rings,rotors,labels,pathFrom}=require("./verify-u22-ring.js");
const rows=s=>s.trim().split("\n").filter(Boolean);
const bit=i=>1n<<BigInt(i);
const mask=g=>g.reduce((m,i)=>m|bit(i),0n).toString(16);
const start="1234567";
const O=s=>s.slice(1,6)+s[0]+s[6], A=s=>s.slice(2,6)+s[1]+s[0]+s[6];
const inv=s=>[...start].map(c=>start[s.indexOf(c)]).join("");
function closedPhase(w){
 let q=start;
 for(const k of w){for(let j=0;j<Number(k);j++)q=O(q);q=A(q);}
 return q;
}
function checkHigh(input){
 const idx=new Map(), halves=[];
 for(const line of rows(input)){
  const [u,m,w]=line.split(" "),d=+u,l=+m;
  assert(d>=0&&d<=14&&l>=0&&l<=13);
  if(d<6)continue;
  const a=closedPhase(w),key=[d,l,a].join(":");
  halves.push([d,l,w,inv(a)]);
  if(!idx.has(key))idx.set(key,[]);
  idx.get(key).push(w);
 }
 let candidates=0;
 for(const [d,l,w,i] of halves)
  for(let e=Math.max(6,20-d);e<=14&&d+e<=24;e++){
   if((d+e)%2)continue;
   for(let m=Math.max(0,5-l);m+l<=13;m++)
    for(const v of idx.get([e,m,i].join(":"))||[]){
     candidates++;
     const {ids,tail,edges}=pathFrom([[-1,w+v]]);
     assert.equal(A(tail),start);
     assert(ids.length<edges.length+1);
    }
  }
 assert.equal(halves.length,351298);assert.equal(candidates,72035);
 console.log(JSON.stringify({halfCount:halves.length,candidates,closes:0}));
}
function connectivity(hashes){
 const parent=Int16Array.from({length:720},(_,i)=>i);
 let parts=720;
 function find(i){while(parent[i]!==i){parent[i]=parent[parent[i]];i=parent[i];}return i;}
 function add(g){for(const i of g){const a=find(g[0]),b=find(i);if(a!==b){parent[b]=a;parts--;}}}
 const simple=g=>g.length===new Set(g.map(find)).size;
 for(const h of hashes){
  const m=BigInt("0x"+h),g=labels.map((_,i)=>i).filter(i=>m&bit(i));
  assert(simple(g));add(g);
 }
 // Eligibility uses the two fixed pieces only. Keep this entire
 // relaxed ring graph before testing whether it connects the classes.
 const keep=rings.filter(simple);
 for(const g of keep)add(g);
 return parts;
}
const tmp=fs.mkdtempSync(path.join(os.tmpdir(),"haruhi-u24-nonrotor-"));
const p=x=>path.join(tmp,x);
function run(exe,args,out){
 const fd=out?fs.openSync(out,"w"):null;
 try{
  const r=spawnSync(exe,args.map(String),{stdio:["ignore",fd===null?"inherit":fd,"pipe"],encoding:"utf8",maxBuffer:8*1024*1024});
  process.stderr.write(r.stderr||"");
  if(r.status!==0)throw Error(r.error||r.signal||String(r.status));
  return r.stderr;
 }finally{if(fd!==null)fs.closeSync(fd);}
}
try{
 const jobs=Number(process.env.HARUHI_JOBS||4);
 assert(Number.isInteger(jobs)&&jobs>=1&&jobs<=12);
 run(process.execPath,[path.join(__dirname,"verify-u24-t4-bounded.js"),"--bank",p("full")]);
 for(const [exe,src] of [["shapes","verify-u22-shapes.cpp"],["ticket","verify-u23-ticket.cpp"],["cover","verify-u24-mixed-cover.cpp"]])
   run(process.env.CXX||"g++",["-O3","-std=c++17",path.join(__dirname,src),"-o",p(exe)]);
 run(p("shapes"),[14,13],p("halves"));
 checkHigh(fs.readFileSync(p("halves"),"utf8"));
 run(p("shapes"),[18,8],p("low"));
 const counts={}, cycles=[];
 for(const row of rows(fs.readFileSync(p("low"),"utf8"))){
  const [u,m,w,c]=row.split(" ");
  if(c!=="1")continue;
  const key=u+":"+m;counts[key]=(counts[key]||0)+1;
  const {ids,tail,edges}=pathFrom([[-1,w]]);
  assert.equal(A(tail),start);assert.equal(ids.length,edges.length+1);
  if(w!=="55555")cycles.push([0,u,m,mask(ids)].join(":"));
 }
 assert.deepEqual(counts,{"0:0":1,"2:7":1,"6:7":15,"8:5":4,"18:8":11});
 fs.writeFileSync(p("cycles"),cycles.join("\n")+"\n");
 const bank=rows(fs.readFileSync(p("full"),"utf8")).map(x=>x.split(" "));
 assert(bank.every(([u,m])=>+m>=2*(+u%2)));
 fs.writeFileSync(p("bank"),bank.filter(([u,m])=>+u%2===0&&+m<=3).map(x=>x.join(" ")).join("\n")+"\n");
 fs.writeFileSync(p("masks"),[...rings.map(g=>"0 "+mask(g)),...rotors.map(g=>"1 "+mask(g))].join("\n")+"\n");
 const pre=p("shard");
 run(p("ticket"),[p("bank"),24,3,89,3,0,2,0,jobs,pre,3]);
 run("sort",["-u",...Array.from({length:jobs},(_,i)=>pre+"."+i)],p("paths"));
 assert.equal(rows(fs.readFileSync(p("paths"),"utf8")).length,491342);
 const summary=run(p("cover"),[p("paths"),p("cycles"),p("masks"),24,8,89],p("hits"));
 assert.match(summary,/buckets 28968 pairs 36809640 after-optimistic-and-overlap 329 coverage 12/);
 const hits=rows(fs.readFileSync(p("hits"),"utf8"));
 assert.equal(hits.length,12);
 const result={};
 for(const hit of hits){
  const [k,d,...h]=hit.split(":");
  assert.equal(+k,0);assert.equal(h.length,2);
  assert(connectivity(h)>1);
  result[d]=(result[d]||0)+1;
 }
 assert.deepEqual(result,{0:6,1:4,4:2});
 console.log("Excluded all unmarked nonrotor A-only cycles at deficit 24.");
}finally{fs.rmSync(tmp,{recursive:true,force:true});}
