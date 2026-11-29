"use strict";
const {labels,pathFrom,corridorCatalogue,rings}=require("./verify-u22-ring.js"),a=require("node:assert/strict"),fs=require("node:fs");
const {to}=corridorCatalogue(),base="1234567",N=labels.length;
const rows=f=>fs.readFileSync(f,"utf8").split("\n").filter(Boolean);
const rev=s=>[...s].reverse().join(""),rev6=s=>rev(s.slice(0,6))+s[6];
const cyc=s=>{const p=s.indexOf("1");return s.slice(p)+s.slice(0,p)};
const ids=new Map(labels.map((s,i)=>[s,i])),inv=labels.map(s=>ids.get(cyc(rev(s))));
const bit=labels.map((_,i)=>1n<<BigInt(i)),mask=v=>v.reduce((b,i)=>b|bit[i],0n),all=(1n<<BigInt(N))-1n;
const flip=b=>{let r=0n,off=0;for(;b;b>>=32n,off+=32){let w=Number(b&0xffffffffn);while(w){r|=bit[inv[off+31-Math.clz32(w&-w)]];w=(w&(w-1))>>>0;}}return r;};
const rel=(s,p)=>[...s].map(c=>p[+c-1]).join("");
const target=(s,k)=>{const q=to[k].map(i=>s[i]).join("");return q+[...s].find(c=>!q.includes(c));};
const count2=b=>!b?0:b&(b-1n)?2:1;
const ringMasks=rings.map(mask);
function covered(b,r){
 let cover=b;const extra=[];
 for(const q of ringMasks){
  const ov=b&q;
  if(count2(ov)<=1)cover|=q;
  else if(!r&&count2(ov&(ov-1n))===1)extra.push(q);
 }
 const missing=all^cover;
 return !missing||(!r&&extra.some(q=>(q&missing)===missing));
}
const zero=rows(process.argv[3]).map(r=>r.split(" ")).map(([u,m,w])=>{
 a.equal(+m,0);const p=pathFrom([[-1,w]]);a.equal(p.ids.length,p.edges.length+1);return {...p,d:+u,cache:new Map()};
});
a.equal(zero.length,3);
function place(z,t){
 if(!z.cache.has(t))z.cache.set(t,{t:rel(z.tail,t),b:mask(z.ids.map(i=>ids.get(cyc(rel(labels[i],t)))))});
 return z.cache.get(t);
}
const rowsIn=rows(process.argv[2]);a.equal(rowsIn.length,12);
const limit=Number(process.argv[4]??1);a(limit===0||limit===1);
const profiles=[new Set(),new Set()],pairs=[0,0],tested=[0,0],states=[0,0],support=[0,0];
for(const line of rowsIn){
 const [d,m,x,h,s,t]=line.split(" ");a.equal(+d,6);a.equal(+x,0);a.equal(+m,6);
 const root=BigInt("0x"+h),cap=18;
 function wing(p,b){
  const buckets=Array.from({length:cap+1},()=>[]),todo=[{d:0,t:p,b:0n,r:0}],seen=new Set();
  for(const v of todo){
   const key=[v.d,v.t,v.b.toString(16),v.r].join(":");
   if(seen.has(key))continue;seen.add(key);
   states[v.r]++;buckets[v.d].push(v);
   for(let k=0;k<8;k++)for(const z of zero){
    if(v.d+z.d>cap)continue;
    const next=place(z,target(v.t,k)),r=v.r+count2((b|v.b)&next.b);
    if(r<=limit)todo.push({d:v.d+z.d,t:next.t,b:v.b|next.b,r});
   }
  }
  return buckets;
 }
 const L=wing(rev6(s),flip(root)),R=wing(t,root);
 for(let d=0;d<=cap;d++){
  const left=L[d].map(p=>({...p,b:flip(p.b)}));
  for(const l of left)for(const r of R[cap-d]){
   if(l.r+r.r>limit)continue;
   tested[l.r+r.r]++;
   const rep=l.r+r.r+count2(l.b&r.b);
   if(rep>limit)continue;pairs[rep]++;
   const b=root|l.b|r.b,h=b.toString(16);
   profiles[rep].add(h);
  }
 }
}
for(let r=0;r<=limit;r++)for(const h of profiles[r]){
 const b=BigInt("0x"+h);
 if(covered(b,limit===0?1:r)){support[r]++;console.log(r+":"+h);}
}
console.error(JSON.stringify({zero:zero.length,states,tested,pairs,distinct:profiles.map(s=>s.size),support}));

