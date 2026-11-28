"use strict";
const fs=require("node:fs");
// Reproduce the zero-slack Haruhi exclusion at U=21. See README.md.
const fill=function fill(U,items,cands){
const all=(1n<<720n)-1n;
const bitids=new Map(Array.from({length:720},(_,i)=>[1n<<BigInt(i),i]));
function* bits(x){while(x){const q=x&-x;yield q;x^=q}}
function pop(n){let c=0;while(n){n&=n-1n;c++}return c}
const stats={}, survivors=[], cap=250000;
const parsed=items.map(([hex,v,type])=>[BigInt("0x"+hex),v,type]);
for(const p of cands){
 const {D,K}=p,C=120- U -6*D-7*K, P=BigInt("0x"+p.mask), missing=all^P;
 if(C<0||pop(missing)!==29*K+5*C)throw Error("class budget: "+JSON.stringify(p));
 const h=stats[K]??(stats[K]={profiles:0,coverageFail:0,searches:0,nodes:0,max:0,capped:0,hits:0});
 h.profiles++;
 const pool=parsed.flatMap(([R,v,type],id)=>{if(type===1?!K:!C)return[];const touch=R&P;return (touch&(touch-1n))!==0n?[]:[{R,type,id}];});
 let poss=0n;for(const o of pool)poss|=o.R;
 if(missing&~poss){h.coverageFail++;continue;}
 h.searches++;
 const cols=Array(720).fill(0n), idbits=Array(items.length).fill(0n), rows=[], joins=[];
 const masks=[0n,0n];let rowbit=1n;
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
 function dfs(x,a,c,k){
  if(++nodes>cap){hitCap=true;return false;}
  if(!x)return c===0&&k===0&&sizes[root(init[0])]===720;
  if(!c)a&=~masks[0];if(!k)a&=~masks[1];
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
   if(dfs(x^m,a&~blocked[i],c-(1-type),k-type))return true;
   selected.pop();undo(m0);
   if(hitCap)return false;
  }
  return false;
 }
 const yes=dfs(missing,rowbit-1n,C,K);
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



const shapeTable=function run(nmax,lossmax){
const P=s=>s?[...s].flatMap((a,i)=>P(s.slice(0,i)+s.slice(i+1)).map(x=>a+x)):[""],W=P("123456"),ix=new Map(W.map((x,i)=>[x,i])),O=W.map(x=>ix.get(x.slice(1)+x[0])),A=W.map(x=>ix.get(x.slice(2)+x[1]+x[0]));
const vs=new Uint8Array(720),steps=[],keep=[];let best=Array(nmax+1).fill(-1),calls=0;vs[0]=1;
function f(x,u,len){calls++;let v=x;const rem=[];for(let l=0;l<=5;l++){if(l&&vs[v])break;if(l){vs[v]=1;rem.push(v)}
const d=u+5-l;if(d<=nmax){best[d]=Math.max(best[d],len);const loss=4+2*d-len;if(loss<=lossmax)keep.push({deficit:d,n:len,loss,steps:[...steps,l],start:W[0],end:W[v],closes:A[v]===0});if(!vs[A[v]]){vs[A[v]]=1;steps.push(l);f(A[v],d,len+1);steps.pop();vs[A[v]]=0}}v=O[v]}for(const v of rem)vs[v]=0}
f(0,0,0);return {calls,best,keep};};
const f=shapeTable(21,6);
if(f.best.join()!=="4,4,8,8,12,12,15,15,19,19,23,23,26,26,30,30,33,33,35,37,39,40")
  throw Error("Unexpected chain maxima");
if(f.keep.some(x=>x.loss<0 || ((x.deficit&1)&&x.loss<2)))throw Error("Loss test failed");
const cycles=f.keep.filter(x=>x.closes&&x.loss<=3);
if(cycles.length!==1||cycles[0].steps.join("")!=="55555")throw Error("Unexpected A-only closure");
const shapes=f.keep.filter(x=>(x.deficit&1)||x.loss<=4);
if(shapes.length!==2171)throw Error("Unexpected shape count");
if(process.argv.includes("--quick")){console.log("U=21 shape table checked");process.exit(0)}
const os=require("node:os"), path=require("node:path"),{spawnSync}=require("node:child_process");
const temp=fs.mkdtempSync(path.join(os.tmpdir(),"haruhi-u21-"));
const opt={encoding:"utf8",maxBuffer:128*1024*1024};
try{
 const bin=path.join(temp,"paths"), input=path.join(temp,"shapes.txt");
 fs.writeFileSync(input,shapes.map(x=>[x.deficit,x.loss,x.steps.join("")].join(" ")).join("\n")+"\n");
 const b=spawnSync(process.env.CXX||"g++",["-O3","-std=c++20",path.join(__dirname,"verify-u21-paths.cpp"),"-o",bin],opt);
 if(b.error||b.status!==0)throw Error(b.error||b.stderr);
 const r=spawnSync(bin,[input,"21","6"],opt);
 if(r.error||r.status!==0)throw Error(r.error||r.stderr);
 console.log(r.stderr.trim());
 const profiles=r.stdout.trim().split("\n").map(line=>{const [K,D,mask]=line.split(":");return {K:+K,D:+D,mask}});
 const counts=[0,0,0,0,0];for(const p of profiles)counts[p.K]++;
 if(counts.join()!=="241477,30900,2459,147,0")throw Error("Unexpected profile counts");
 const out=fill(21,items,profiles);
 if(out.survivors.length||Object.values(out.stats).some(x=>x.capped))throw Error(JSON.stringify(out));
 if(out.stats[0].searches!==281||out.stats[1].searches!==16||out.stats[2].searches||out.stats[3].searches)
   throw Error("Unexpected coverage test counts");
 console.log(JSON.stringify(out.stats));
}finally{fs.rmSync(temp,{recursive:true,force:true})}
