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
const A=s=>s.slice(2,6)+s[1]+s[0]+s[6];
const zero=rows(process.argv[3]).map(r=>r.split(" ")).map(([u,m,w])=>{
 a.equal(+m,0);const p=pathFrom([[-1,w]]);a.equal(p.ids.length,p.edges.length+1);return {...p,d:+u,cache:new Map()};
});
a.equal(zero.length,3);
function place(z,t){
 if(!z.cache.has(t))z.cache.set(t,{t:rel(z.tail,t),b:mask(z.ids.map(i=>ids.get(cyc(rel(labels[i],t)))))});
 return z.cache.get(t);
}
const input=rows(process.argv[2]);a.equal(input.length,3);
const cap=16,blank=()=>Array.from({length:cap+1},()=>new Set());
let states=0;
function walk(init,root=0n){
 const buckets=Array.from({length:cap+1},()=>[]),todo=[init],seen=new Set();
 for(const v of todo){
  const key=[v.d,v.t,v.b.toString(16)].join(":");
  if(seen.has(key))continue;seen.add(key);
  buckets[v.d].push(v);states++;
  for(let k=0;k<8;k++)for(const z of zero){
   if(v.d+z.d>cap)continue;
   const n=place(z,target(v.t,k));if(!(n.b&(root|v.b)))todo.push({d:v.d+z.d,t:n.t,b:v.b|n.b});
  }
 }
 return buckets;
}
const open=blank(),cyclic=blank(),neutralOpen=blank(),neutralCyclic=blank();
function closes(t,s){for(let k=0;k<8;k++)if(target(t,k)===s)return true;return false;}
for(const line of input){
 const [d,m,x,h,s,t]=line.split(" ");a.equal(+d,8);a.equal(+x,0);a.equal(+m,6);
 const root=BigInt("0x"+h);
 const L=walk({d:0,t:rev6(s),b:0n},flip(root)),R=walk({d:0,t,b:0n},root);
 for(let d=0;d<=cap;d++)for(const l of L[d]){
  const v=flip(l.b);
  for(let e=0;e<=cap-d;e++)for(const r of R[e])if(!(v&r.b))open[d+e].add(root|v|r.b);
 }
 for(const list of walk({d:0,t,b:root}))for(const c of list)if(closes(c.t,s))cyclic[c.d].add(c.b);
}
a.equal(open[8].size,138);
for(const z of zero){
 const p=place(z,base),d=z.d;
 for(const list of walk({d,t:p.t,b:p.b}))for(const v of list){
  neutralOpen[v.d].add(v.b);if(closes(v.t,base))neutralCyclic[v.d].add(v.b);
 }
}
const size=b=>b.map(x=>x.size);
console.error(JSON.stringify({states,open:size(open),cyclic:size(cyclic),neutralOpen:size(neutralOpen),neutralCyclic:size(neutralCyclic)}));
function indic(b){
 const a=[];let off=0;
 for(;b;b>>=32n,off+=32){let w=Number(b&0xffffffffn);while(w){a.push(off+31-Math.clz32(w&-w));w=(w&(w-1))>>>0;}}
 return a;
}
function connected(path,cycle,eligible){
 const p=Int16Array.from({length:N},(_,i)=>i);
 function root(i){while(p[i]!==i){p[i]=p[p[i]];i=p[i];}return i;}
 let n=N;
 function unite(g){for(const i of g){const a=root(g[0]),b=root(i);if(a!==b){p[b]=a;n--;}}}
 unite(indic(path));unite(indic(cycle));for(const r of eligible)unite(r);
 return n===1;
}

const map=new Map(),perms=[];
function perm(p,l){if(l.length){for(const c of l)perm(p+c,l.replace(c,""));}else perms.push(p);}
perm("",base);a.equal(perms.length,5040);
function images(bank){
 const out=new Set();
 for(const b of bank){
  const g=indic(b);
  for(const p of perms){
   if(!map.has(p))map.set(p,Uint16Array.from(labels,s=>ids.get(cyc(rel(s,p)))));
   const m=map.get(p);out.add(g.reduce((v,i)=>v|bit[m[i]],0n));
  }
 }
 return out;
}
const hit=new Set();
function match(P,C,tag){
 let polys=0,raw=0,overlapOK=0,union=0,connect=0;
 for(let d=0;d<=cap;d++){
  if(!P[d].size||!C[cap-d].size)continue;
  const cycles=images(C[cap-d]);polys+=cycles.size;
  for(const p of P[d]){
   const half=ringMasks.map((m,i)=>[m,rings[i]]).filter(([m])=>count2(m&p)<=1);
   let broad=p;for(const [m] of half)broad|=m;
   for(const c of cycles){
    raw++;const n=count2(p&c);if(n>1)continue;overlapOK++;
    if((broad|c)!==all)continue;
    let cover=p|c;const eligible=[];
    for(const [m,r] of half){
     if(count2(m&(n?p|c:c))>1)continue;
     cover|=m;eligible.push(r);
    }
    if(cover!==all)continue;union++;
    if(!connected(p,c,eligible))continue;connect++;
    hit.add(tag+":"+p.toString(16)+":"+c.toString(16));
   }
  }
 }
 return {polys,raw,overlapOK,union,connect};
}
const onPath=match(open,neutralCyclic,"path"),onCycle=match(neutralOpen,cyclic,"cycle");
for(const h of hit)console.log(h);
console.error(JSON.stringify({onPath,onCycle,hits:hit.size}));
