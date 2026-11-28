"use strict";
const fs=require("node:fs");
// Verify the q=B=0, U=22 branches described in research/dot/README.md.
const fill=function fill(c0,items,cands,X){
const all=(1n<<720n)-1n;
const bitids=new Map(Array.from({length:720},(_,i)=>[1n<<BigInt(i),i]));
function* bits(x){while(x){const q=x&-x;yield q;x^=q}}
function pop(n){let c=0;while(n){n&=n-1n;c++}return c}
const stats={}, survivors=[], cap=Number(process.env.HARUHI_NODE_CAP||250000);
const parsed=items.map(([hex,v,type])=>[BigInt("0x"+hex),v,type]);
for(const p of cands){
 const {D,K}=p,C=c0-6*D-7*K, P=BigInt("0x"+p.mask), missing=all^P;
 if(C<0||pop(missing)!==29*K+5*C+87*X)throw Error("class budget: "+JSON.stringify(p));
 const h=stats[K]??(stats[K]={profiles:0,coverageFail:0,searches:0,nodes:0,max:0,capped:0,hits:0});
 h.profiles++;
 const pool=parsed.flatMap(([R,v,type],id)=>{if(![C,K,X][type])return[];const touch=R&P;return (touch&(touch-1n))!==0n?[]:[{R,type,id}];});
 let poss=0n;for(const o of pool)poss|=o.R;
 if(missing&~poss){h.coverageFail++;continue;}
 h.searches++;
 const cols=Array(720).fill(0n), idbits=Array(items.length).fill(0n), rows=[], joins=[];
 const masks=[0n,0n,0n];let rowbit=1n;
 for(const {R,type,id} of pool){
  const full=[...bits(R)].map(q=>bitids.get(q));joins[id]=full;
  const available=R&missing;
  for(const pivot of bits(R)){const grab=R^pivot;if(grab&~available)continue;
   for(const q of bits(grab))cols[bitids.get(q)]|=rowbit;
   idbits[id]|=rowbit;masks[type]|=rowbit;
   rows.push([grab,type,id,rowbit]);rowbit<<=1n;
  }
 }
 const idx=new Map(rows.map((r,i)=>[r[3],i]));
 const blocked=rows.map(([m,_,i])=>{let b=idbits[i];for(const q of bits(m))b|=cols[bitids.get(q)];return b});
 const ds=Int16Array.from({length:720},(_,i)=>i),sizes=new Int16Array(720).fill(1),trail=[],selected=[];
 function root(x){while(ds[x]!==x)x=ds[x];return x}
 const init=[...bits(P)].map(x=>bitids.get(x));for(const i of init.slice(1)){ds[i]=init[0];sizes[init[0]]++;}
 function undo(to){while(trail.length>to){let [parent,child]=trail.pop();ds[child]=child;sizes[parent]-=sizes[child]}}
 function unite(a,b){if(sizes[a]<sizes[b])[a,b]=[b,a];ds[b]=a;sizes[a]+=sizes[b];trail.push([a,b]);return a}
 let nodes=0,hitCap=false;
 function dfs(x,a,c,k,z){
  if(++nodes>cap){hitCap=true;return false;}
  if(!x)return c===0&&k===0&&z===0&&sizes[root(init[0])]===720;
  if(!c)a&=~masks[0];if(!k)a&=~masks[1];if(!z)a&=~masks[2];
  let opts=0n,best=Infinity;
  for(const q of bits(x)){
   const u=cols[bitids.get(q)]&a;
   let n=0;for(let px=u;px&&n<best;px&=px-1n)n++;
   if(n<best){best=n;opts=u;if(!n)return false;}
  }
  for(const b of bits(opts)){
   const i=idx.get(b),[m,type,id]=rows[i],roots=joins[id].map(root);
   if(new Set(roots).size!==roots.length)continue;
   const m0=trail.length;let a0=roots[0];for(const r of roots.slice(1))a0=unite(a0,r);
   selected.push(id);
   if(dfs(x^m,a&~blocked[i],c-(type===0),k-(type===1),z-(type===2)))return true;
   selected.pop();undo(m0);
   if(hitCap)return false;
  }
  return false;
 }
 const yes=dfs(missing,rowbit-1n,C,K,X);
 if(yes){h.hits++;survivors.push({p,C,selected:selected.map(i=>items[i])})} 
 if(hitCap)h.capped++;
 h.nodes+=nodes;h.max=Math.max(h.max,nodes);
}
return {stats,survivors};
};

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
const {spawnSync}=require("node:child_process"),path=require("node:path"),os=require("node:os");
const assert=require("node:assert/strict");
assert.equal(newMasks.size,1260);
const temp=fs.mkdtempSync(path.join(os.tmpdir(),"haruhi-u22-"));
const dest=n=>path.join(temp,n);
function run(exe,args=[],file){
 const fd=file===undefined?null:fs.openSync(file,"w");
 try{
  const r=spawnSync(exe,args.map(String),{stdio:["ignore",fd===null?"inherit":fd,"pipe"],encoding:"utf8",maxBuffer:32*1024*1024});
  if(r.error||r.status!==0)throw Error(r.error||r.stderr||("failed status "+r.status+", signal "+r.signal));
  process.stderr.write(r.stderr);
  return r.stderr;
 }finally{if(fd!==null)fs.closeSync(fd)}
}
function list(file){return fs.readFileSync(file,"utf8").trim().split("\n").filter(Boolean)}
function write(file,lines){fs.writeFileSync(file,lines.join("\n")+"\n");return file}
const decode=line=>{const [f,K,D,mask]=line.split(":");return {f:+f,K:+K,D:+D,mask}};
function pack(profiles,b,x){
 const out=fill(b,items,profiles,x);
 if(out.survivors.length||Object.values(out.stats).some(h=>h.capped))throw Error(JSON.stringify(out));
 console.log(JSON.stringify(out.stats));
 return out.stats;
}
try{
 for(const s of ["shapes","paths","cover","mix-cover","fill"])
  run(process.env.CXX||"g++",["-O3","-std=c++20",path.join(__dirname,"verify-u22-"+s+".cpp"),"-o",dest(s)]);
 const p=run(dest("shapes"),[22,7],dest("shapeTable"));
 assert.match(p,/maxima 4 4 8 8 12 12 15 15 19 19 23 23 26 26 30 30 33 33 35 37 39 40 42/);
 const shapes=list(dest("shapeTable")).map(s=>{const [u,l,w,c]=s.split(" ");return {u:+u,l:+l,w,c:+c}});
 assert.equal(shapes.length,10977);
 assert(shapes.every(s=>s.l>=0&&(s.u%2===0||s.l>=2)));
 const longWord="3555355535553555";
 const closes=shapes.filter(x=>x.c&&x.l<=6);
 assert.equal(closes.length,5);
 assert.deepEqual(closes.filter(s=>s.l===0).map(s=>[s.u,s.w]),[[0,"55555"]]);
 assert.equal(closes.filter(s=>s.l===5&&s.u===8&&(longWord+longWord).includes(s.w)&&s.w.length===16).length,4);
 const files=(f,s)=>write(dest(f),shapes.filter(s).map(x=>[x.u,x.l,x.w].join(" ")));
 const cheap=files("cheap",s=>s.u%2===0&&s.l<=2);
 const newer=files("new",s=>s.u%2===0&&s.u<=14&&s.l<=1);
 const slack=files("slack",s=>s.u%2===0&&s.l<=1);
 const masks=write(dest("masks"),items.map(([h,_,t])=>t+" "+h));
 run(dest("paths"),[cheap,22,2,92,2,1,0],dest("cheap-paths"));
 assert.equal(run(dest("cover"),[masks,dest("cheap-paths"),92,0],dest("cheap-cover")).trim(),
              "0 0 14 0\n1 0 201 0\n1 1 28 0\n1 2 4 0");
 assert.equal(list(dest("cheap-cover")).length,0);
 run(dest("paths"),[newer,14,1,91,1,0,0],dest("new-paths"));
 assert.equal(run(dest("cover"),[masks,dest("new-paths"),91,1],dest("new-cover")).trim(),"0 0 792 16\n0 1 47 0");
 const s=pack(list(dest("new-cover")).map(decode),91,1);
 assert.equal(s[0].searches,16);
 run(dest("paths"),[slack,22,1,91,1,0,1],dest("one-excess"));
 assert.equal(list(dest("one-excess")).length,0);
 run(dest("paths"),[slack,22,1,91,1,0,2],dest("partial"));
 run(dest("paths"),[slack,22,1,91,1,0,3],dest("mixed"));
 const mix=run(dest("mix-cover"),[dest("partial"),dest("mixed"),masks],dest("mixed-cover"));
 assert.match(mix,/buckets 10936 pairs 23895060 eligible 34 coverage 0/);
 assert.equal(list(dest("mixed-cover")).length,0);
 if(process.argv.includes("--many-rotors")){
  const minimum=Number(process.env.HARUHI_MIN_ROTORS||2),loss=7-minimum;
  assert(Number.isInteger(minimum)&&minimum>=2&&minimum<=7);
  const rot=files("many",s=>s.l<=loss&&(s.u%2===0||s.l<=loss-2));
  run(dest("paths"),[rot,22,loss,98-7*minimum,loss,0,0],dest("shifted"));
  write(dest("many-paths"),list(dest("shifted")).map(line=>{
   const cols=line.split(":");cols[1]=String(+cols[1]+minimum);return cols.join(":");
  }));
  const many=run(dest("cover"),[masks,dest("many-paths"),98,0],dest("many-cover"));
  if(minimum===2)assert.equal(many.trim(),"0 2 17681 8\n0 3 2452 0\n0 4 248 0\n0 5 14 0");
  pack(list(dest("many-cover")).map(decode),98,0);
 }
 if(process.argv.includes("--rotors")){
  const rot=files("rotors",s=>s.u%2===0||s.l<=5);
  run(dest("paths"),[rot,22,7,98,7,0,0],dest("rotor-paths"));
  const final=run(dest("cover"),[masks,dest("rotor-paths"),98,0],dest("rotor-cover"));
  assert.equal(final.trim(),"0 0 775127 961\n0 1 120838 113\n0 2 17681 8\n0 3 2452 0\n0 4 248 0\n0 5 14 0");
  run(dest("fill"),[masks,dest("rotor-cover"),98,0],dest("rotor-exact"));
  assert.deepEqual(list(dest("rotor-exact")),["0 961 970572 264613","1 113 27047 7338","2 8 30 7"]);
  console.log(list(dest("rotor-exact")).join("\n"));
 }
 console.log("U=22 checks complete (rotor-only zero-slack branch "+(process.argv.includes("--rotors")?"included":"not run")+")");
}finally{fs.rmSync(temp,{recursive:true,force:true})}
