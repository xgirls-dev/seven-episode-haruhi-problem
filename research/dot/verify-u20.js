"use strict";
// Catalogue-independent finite check for U=20, q=B=0.
const search=function search(z,targetDef,targetLoss,maxD) {
const alpha="1234567",p=s=>s?[...s].flatMap((x,i)=>p(s.slice(0,i)+s.slice(i+1)).map(y=>x+y)):[""];
const classes=p("234567").map(t=>"1"+t),classBits=new Map;
classes.forEach((c,i)=>{for(let j=0;j<7;j++)classBits.set((c+c).slice(j,j+6),1n<<BigInt(i))});
const K=["231","237","312","317","321","327","371","372"],O=s=>s.slice(1)+s[0],A=s=>s.slice(2)+s[1]+s[0],start="123456";
const cache=z.map(()=>new Map);
function link(s,t){const a=s+[...alpha].find(x=>!s.includes(x));return (s+[...t].map(v=>a[+v-1]).join("")).slice(-6)}
function group(s,i){
 let r=cache[i].get(s);if(r)return r;
 let t=s,m=classBits.get(s);
 z[i].steps.forEach((d,j)=>{for(let k=0;k<d;k++){t=O(t);m|=classBits.get(t)}if(j+1<z[i].steps.length){t=A(t);m|=classBits.get(t)}});
 r={m,t,next:K.map(k=>link(t,k))};cache[i].set(s,r);return r
}
const compatibility=z.map((_,i)=>z.map((_,j)=>group(start,i).next.map((s,k)=>((group(start,i).m&group(s,j).m)===0n)?k:-1).filter(k=>k>=0)));
const eligible=Array.from({length:targetDef+1},(_,d)=>Array.from({length:targetLoss+1},(_,l)=>z.map((v,j)=>v.deficit<=d&&v.loss<=l?j:-1).filter(j=>j>=0)));const paths=new Map,byD={},cur=[];let calls=0,tries=0;
function visit(s,id,u,l,D,mask){
 if(((targetDef-u)&1)&&targetLoss-l<2)return;
 calls++;const g=group(s,id);mask|=g.m;
 if(u===targetDef&&120-targetDef-6*D-7*(targetLoss-l)>=0){byD[D]=(byD[D]||0)+1;const q=(targetLoss-l)+":"+D+":"+mask.toString(16);if(!paths.has(q))paths.set(q,{D,K:targetLoss-l,mask:mask.toString(16),trace:cur.slice()});}
 if(D===maxD)return;
 for(const j of eligible[targetDef-u][targetLoss-l]){const uu=u+z[j].deficit,ll=l+z[j].loss;
 for(const k of compatibility[id][j]){const v=g.next[k];tries++;if(mask&group(v,j).m)continue;
 cur.push([j,k]);visit(v,j,uu,ll,D+1,mask);cur.pop();}
 }
}
for(let i=0;i<z.length;i++){cur.push([i,-1]);visit(start,i,z[i].deficit,z[i].loss,0,0n);cur.pop()}
return {calls,tries,profiles:[...paths.values()],byD};
},fill=function fill(U,items,cands){
const all=(1n<<720n)-1n;
const bitids=new Map(Array.from({length:720},(_,i)=>[1n<<BigInt(i),i]));
function* bits(x){while(x){const q=x&-x;yield q;x^=q}}
function pop(n){let c=0;while(n){n&=n-1n;c++}return c}
const stats={}, survivors=[], cap=250000;
const parsed=items.map(([hex,v,type])=>[BigInt('0x'+hex),v,type]);
for(const p of cands){
 const {D,K}=p,C=p.C??(120-U-6*D-7*K), P=BigInt("0x"+p.mask), missing=all^P;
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

const searchZero=function search(z,targetDef,targetLoss,maxD,needFour) {
const alpha="1234567",p=s=>s?[...s].flatMap((x,i)=>p(s.slice(0,i)+s.slice(i+1)).map(y=>x+y)):[""];
const classes=p("234567").map(t=>"1"+t),classBits=new Map;
classes.forEach((c,i)=>{for(let j=0;j<7;j++)classBits.set((c+c).slice(j,j+6),1n<<BigInt(i))});
const K=["231","237","312","317","321","327","371","372",...(["2341","2347","2413","2417","2431","2437","2471","2473","3142","3147","3241","3247","3412","3417","3421","3427","3471","3472","3741","3742","4123","4127","4132","4137","4172","4173","4213","4217","4231","4237","4271","4273","4312","4317","4321","4327","4371","4372","4712","4713","4721","4723","4731","4732"]).slice(0,needFour?44:0)],O=s=>s.slice(1)+s[0],A=s=>s.slice(2)+s[1]+s[0],start="123456";
const cache=z.map(()=>new Map);
function link(s,t){const a=s+[...alpha].find(x=>!s.includes(x));return (s+[...t].map(v=>a[+v-1]).join("")).slice(-6)}
function group(s,i){
 let r=cache[i].get(s);if(r)return r;
 let t=s,m=classBits.get(s);
 z[i].steps.forEach((d,j)=>{for(let k=0;k<d;k++){t=O(t);m|=classBits.get(t)}if(j+1<z[i].steps.length){t=A(t);m|=classBits.get(t)}});
 r={m,t,next:K.map(k=>link(t,k))};cache[i].set(s,r);return r
}
const compatibility=z.map((_,i)=>z.map((_,j)=>group(start,i).next.map((s,k)=>((group(start,i).m&group(s,j).m)===0n)?k:-1).filter(k=>k>=0)));
const eligible=Array.from({length:targetDef+1},(_,d)=>Array.from({length:targetLoss+1},(_,l)=>z.map((v,j)=>v.deficit<=d&&v.loss<=l?j:-1).filter(j=>j>=0)));const paths=new Map,byD={},cur=[];let calls=0,tries=0;
function visit(s,id,u,l,D,mask,usedFour){
 calls++;const g=group(s,id);mask|=g.m;
 if(u===targetDef&&usedFour===needFour&&94-6*D>=0){byD[D]=(byD[D]||0)+1;const q=(targetLoss-l)+":"+D+":"+mask.toString(16);if(!paths.has(q))paths.set(q,{D,K:0,C:94-6*D,mask:mask.toString(16),trace:cur.slice()});}
 if(D===maxD)return;
 for(const j of eligible[targetDef-u][targetLoss-l]){const uu=u+z[j].deficit,ll=l+z[j].loss;
 for(const k of compatibility[id][j]){const f=usedFour+(k>=8?1:0);if(f>needFour)continue;const v=g.next[k];tries++;if(mask&group(v,j).m)continue;
 cur.push([j,k]);visit(v,j,uu,ll,D+1,mask,f);cur.pop();}
 }
}
for(let i=0;i<z.length;i++){cur.push([i,-1]);visit(start,i,z[i].deficit,z[i].loss,0,0n,0);cur.pop()}
return {calls,tries,profiles:[...paths.values()],byD};
};
const shapeTable=function run(nmax,lossmax){
const P=s=>s?[...s].flatMap((a,i)=>P(s.slice(0,i)+s.slice(i+1)).map(x=>a+x)):[""],W=P("123456"),ix=new Map(W.map((x,i)=>[x,i])),O=W.map(x=>ix.get(x.slice(1)+x[0])),A=W.map(x=>ix.get(x.slice(2)+x[1]+x[0]));
const vs=new Uint8Array(720),steps=[],keep=[];let best=Array(nmax+1).fill(-1),calls=0;vs[0]=1;
function f(x,u,len){calls++;let v=x;const rem=[];for(let l=0;l<=5;l++){if(l&&vs[v])break;if(l){vs[v]=1;rem.push(v)}
const d=u+5-l;if(d<=nmax){best[d]=Math.max(best[d],len);const loss=4+2*d-len;if(loss<=lossmax)keep.push({deficit:d,n:len,loss,steps:[...steps,l],start:W[0],end:W[v],closes:A[v]===0});if(!vs[A[v]]){vs[A[v]]=1;steps.push(l);f(A[v],d,len+1);steps.pop();vs[A[v]]=0}}v=O[v]}for(const v of rem)vs[v]=0}
f(0,0,0);return {calls,best,keep};};
const r=shapeTable(20,5);
if(r.best.join()!=="4,4,8,8,12,12,15,15,19,19,23,23,26,26,30,30,33,33,35,37,39")throw Error("Unexpected chain table");
if(r.keep.some(x=>x.loss<0||(x.deficit%2&&x.loss<2)))throw Error("Unexpected loss or parity");
const cl=r.keep.filter(x=>x.closes&&x.loss<=4);
if(cl.length!==1||cl[0].steps.join("")!=="55555")throw Error("Unexpected A-only closure");
const flat=r.keep.filter(x=>x.loss===0);
if(flat.length!==3)throw Error("Unexpected loss-zero shape count");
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


for(let four=0;four<2;four++){
  const x=searchZero(flat,20,0,15,four),f=fill(20,items,x.profiles);
  if(x.profiles.length!==(four?16:0)||f.survivors.length||Object.values(f.stats).some(y=>y.capped))
    throw Error("Unexpected zero-loss branch result: "+JSON.stringify(f));
  console.log(JSON.stringify({four,calls:x.calls,tries:x.tries,profiles:x.profiles.length,stats:f.stats}));
}
if(!process.argv.includes("--quick")){
  const fs=require("node:fs"), os=require("node:os"), path=require("node:path");
  const {spawnSync}=require("node:child_process");
  const temp=fs.mkdtempSync(path.join(os.tmpdir(),"haruhi-u20-"));
  const opt={encoding:"utf8",maxBuffer:64*1024*1024};
  try{
    const binary=path.join(temp,"paths"), input=path.join(temp,"shapes.txt");
    const source=path.join(__dirname,"verify-u20-paths.cpp");
    const shapes=r.keep.filter(x=>!(x.deficit&1)||x.loss<=3);
    if(shapes.length!==889)throw Error("Unexpected retained chain count");
    fs.writeFileSync(input,shapes.map(x=>[x.deficit,x.loss,x.steps.join("")].join(" ")).join("\n")+"\n");
    const build=spawnSync(process.env.CXX||"g++",["-O3","-std=c++20",source,"-o",binary],opt);
    if(build.error||build.status!==0)throw Error(build.error||build.stderr);
    const enumeration=spawnSync(binary,[input],opt);
    if(enumeration.error||enumeration.status!==0)throw Error(enumeration.error||enumeration.stderr);
    console.log(enumeration.stderr.trim());
    const profiles=enumeration.stdout.trim().split("\n").map(line=>{const [K,D,mask]=line.split(":");return {K:+K,D:+D,mask}});
    const c=[0,0,0,0,0,0];for(const p of profiles)c[p.K]++;
    if(c.join()!=="82177,13158,1603,98,12,0")throw Error("Unexpected profile counts");
    const f=fill(20,items,profiles);
    if(f.survivors.length||Object.values(f.stats).some(y=>y.capped))throw Error(JSON.stringify(f));
    if(f.stats[0].searches!==181||f.stats[1].searches!==30||[2,3,4].some(k=>f.stats[k].searches))
      throw Error("Unexpected cover counts");
    console.log(JSON.stringify({profiles:profiles.length,stats:f.stats}));
  }finally{fs.rmSync(temp,{recursive:true,force:true})}
}
