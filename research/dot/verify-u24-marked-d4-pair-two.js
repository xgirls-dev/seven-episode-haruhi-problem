"use strict";
const {labels,pathFrom,corridorCatalogue}=require("./verify-u22-ring.js"),a=require("node:assert/strict"),fs=require("node:fs");
const {to}=corridorCatalogue(),base="1234567";
const rows=name=>fs.readFileSync(name,"utf8").split("\n").filter(Boolean);
const cyc=s=>{const p=s.indexOf("1");return s.slice(p)+s.slice(0,p)};
const rev=s=>[...s].reverse().join(""),rev6=s=>rev(s.slice(0,6))+s[6];
const map=new Map(labels.map((s,i)=>[s,i])), revId=labels.map(s=>map.get(cyc(rev(s))));
const bit=labels.map((_,i)=>1n<<BigInt(i)),mask=ids=>ids.reduce((b,i)=>b|bit[i],0n);
const flip=b=>mask(labels.flatMap((_,i)=>b&bit[i]?[revId[i]]:[]));
const A=s=>s.slice(2,6)+s[1]+s[0]+s[6];
const target=(s,k)=>{const q=to[k].map(i=>s[i]).join("");return q+[...s].find(c=>!q.includes(c));};
const rel=(x,s)=>[...x].map(c=>s[+c-1]).join("");
function place(x,s){
 if(!x.cache.has(s))x.cache.set(s,{b:mask(x.ids.map(i=>map.get(cyc(rel(labels[i],s))))),t:rel(x.tail,s)});
 return x.cache.get(s);
}
const small=rows(process.argv[3]).map(row=>{
 const [ds,es,h,r]=row.split(":"),tr=r.split(";").filter(Boolean).map(s=>{const [k,w]=s.split(",");return [+k,w]});
 const p=pathFrom(tr);a.equal(mask(p.ids),BigInt("0x"+h));a(+ds>=1&&+ds<=4&&+es>=3&&+es<=6);return {...p,d:+ds,e:+es,cache:new Map()};
});
const large=rows(process.argv[2]).map(r=>r.split(" ")).filter(([d,m,x])=>d==="4"&&m==="6"&&x==="0");
// Reversing the entire sequence can put the primary first: the normalized
// primary bank must be closed under this reversal, including literal phases.
const primaryKeys=new Set(large.map(([, , ,h,s,t])=>[h,s,t].join(" ")));
for(const [,,,h,s,t] of large){
 const from=rev6(t),to=rev6(s),inv=Array.from(base,c=>String(from.indexOf(c)+1)).join("");
 const b=flip(BigInt("0x"+h));
 const normalized=mask(labels.flatMap((label,i)=>b&bit[i]?[map.get(cyc(rel(label,inv)))]:[]));
 a(primaryKeys.has([normalized.toString(16),rel(from,inv),rel(to,inv)].join(" ")));
}
const shapes=rows(process.argv[4]).map(r=>r.split(" ")).filter(([,m])=>+m<=3)
 .map(([d,m,w])=>({...pathFrom([[-1,w]]),d:+d,m:+m,cache:new Map()}));
const group=new Map();
for(const z of small){const k=z.d+":"+z.e;if(!group.has(k))group.set(k,[]);group.get(k).push(z);}
const bodies=new Set(),mixed=new Set();let visits=0,tests=0,physical=0,repeatTests=0,repeatOK=0;
function save(d,m,x,b,s,t){
 bodies.add([d,m,x,b.toString(16),s,t].join(" "));
 bodies.add([d,m,x,flip(b).toString(16),rev6(t),rev6(s)].join(" "));
}
for(const [,ms,x,h,s,t] of large){
 a.equal(+x,0);
 const M=+ms,b=BigInt("0x"+h);
 for(const zs of group.values()){
  const z0=zs[0];
  const budget=M-z0.e,dmax=20-z0.d;
  if(budget<2*(dmax%2))continue;
  for(const z of zs)for(const k of [1788,1789]){
   const price=1+(k===1788);if(price+2*(dmax%2)>budget)continue;
   repeatTests++;
   const n=place(z,target(t,k));let ov=n.b&b;
   if(k===1788){const trivial=bit[map.get(cyc(t))];a(ov&trivial);ov^=trivial;}
   if(!ov||(ov&(ov-1n)))continue;
   repeatOK++;save(4+z.d,budget-price,1,b|n.b,s,n.t);
   if(budget>price&&(A(n.t)===s||target(n.t,1789)===s))mixed.add([h,s,t,z.d,z.tail].join(":"));
  }
  const todo=[{b,t,d:0,m:0}],seen=new Set();
  for(const p of todo){
   visits+=zs.length;
   for(let k=0;k<8;k++){
    const q=target(p.t,k);
    for(const z of zs){const n=place(z,q);tests++;
     if(!(p.b&n.b)){physical++;save(4+z.d+p.d,budget-p.m,0,p.b|n.b,s,n.t);}
    }
    for(const sh of shapes){
     const d=p.d+sh.d,m=p.m+sh.m;
     if(d>dmax||m+2*((dmax-d)%2)>budget)continue;
     const n=place(sh,q);if(p.b&n.b)continue;
     const bm=p.b|n.b,key=[d,m,bm.toString(16),n.t].join(":");
     if(!seen.has(key)){seen.add(key);todo.push({b:bm,t:n.t,d,m});}
    }
   }
  }
 }
}
console.error(JSON.stringify({large:large.length,small:small.length,shapes:shapes.length,repeatTests,repeatOK,mixed:[...mixed],visits,tests,physical,bodies:bodies.size}));
for(const p of bodies)console.log(p);
