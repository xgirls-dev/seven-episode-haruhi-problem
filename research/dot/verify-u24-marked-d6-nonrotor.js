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
const input=rows(process.argv[2]);a.equal(input.length,12);
const cap=10,paths=new Set();let states=0,tests=0,physical=0;
for(const line of input){
 const [d,m,x,h,s,t]=line.split(" ");a.equal(+d,6);a.equal(+x,0);a.equal(+m,6);
 const root=BigInt("0x"+h);
 function wing(t,b){
  const buckets=Array.from({length:cap+1},()=>[]),todo=[{d:0,t,b:0n}],seen=new Set();
  for(const v of todo){
   const key=[v.d,v.t,v.b.toString(16)].join(":");
   if(seen.has(key))continue;seen.add(key);
   buckets[v.d].push(v);states++;
   for(let k=0;k<8;k++)for(const z of zero){
    if(v.d+z.d>cap)continue;
    const n=place(z,target(v.t,k));if(!(n.b&(b|v.b)))todo.push({d:v.d+z.d,t:n.t,b:v.b|n.b});
   }
  }
  return buckets;
 }
 const L=wing(rev6(s),flip(root)),R=wing(t,root);
 for(let d=0;d<=cap;d++)for(const l of L[d]){
  const b=flip(l.b);
  for(const r of R[cap-d]){tests++;if(b&r.b)continue;physical++;paths.add(root|b|r.b);}
 }
}
const spellings=[];
for(const row of rows(process.argv[4])){
 const [d,m,w,c]=row.split(" ");if(+d!==8||+m!==5||c!=="1")continue;
 a.equal([...w].reduce((n,v)=>n+5-Number(v),0),8);
 a.equal(5+16-w.length,5);
 const p=pathFrom([[-1,w]]);a.equal(A(p.tail),base);a.equal(p.ids.length,p.edges.length+1);
 spellings.push(p.ids.map(i=>labels[i]));
}
a.equal(spellings.length,4);
const cycles=new Set();let permutations=0;
function perm(p,l){
 if(l.length){for(const c of l)perm(p+c,l.replace(c,""));return;}
 permutations++;
 for(const q of spellings)cycles.add(mask(q.map(s=>ids.get(cyc(rel(s,p))))));
}
perm("",base);a.equal(permutations,5040);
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
let blockPairs=0,union=0,connect=0;const hits=new Set();
for(const p of paths){
 const half=ringMasks.map((m,i)=>[m,rings[i]]).filter(([m])=>count2(m&p)<=1);
 let broad=p;
 for(const [m] of half)broad|=m;
 for(const c of cycles){
  const overlap=count2(p&c);if(overlap>1)continue;
  blockPairs++;
  if((broad|c)!==all)continue;
  let cover=p|c;const eligible=[];
  for(const [m,r] of half){
   if(count2(m&(overlap?p|c:c))>1)continue;
   cover|=m;eligible.push(r);
  }
  if(cover!==all)continue;union++;
  if(!connected(p,c,eligible))continue;connect++;
  hits.add(p.toString(16)+":"+c.toString(16));
 }
}
for(const h of hits)console.log(h);
console.error(JSON.stringify({states,tests,physical,paths:paths.size,spellings:spellings.length,cycles:cycles.size,blockPairs,union,connect,hits:hits.size}));

