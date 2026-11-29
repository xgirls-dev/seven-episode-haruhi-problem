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
function place(x,s){return {b:mask(x.ids.map(i=>map.get(cyc(rel(labels[i],s))))),t:rel(x.tail,s)}}
const small=rows(process.argv[3]).filter(x=>/^[2468]:[34]:/.test(x)).map(row=>{
 const [ds,es,h,r]=row.split(":"),tr=r.split(";").filter(Boolean).map(s=>{const [k,w]=s.split(",");return [+k,w]});
 const p=pathFrom(tr);a.equal(mask(p.ids),BigInt("0x"+h));return {...p,d:+ds,e:+es};
});
a.equal(small.length,168);
const large=rows(process.argv[2]).map(r=>r.split(" ")).filter(([d,m,x])=>d==="16"&&+m>=3&&x==="0");
const shapes=rows(process.argv[4]).map(r=>r.split(" ")).filter(([,m])=>+m<=1).map(([d,m,w])=>({...pathFrom([[-1,w]]),d:+d,m:+m}));
const bodies=new Set(),mixed=new Set(),extra=new Set();let visits=0,tests=0,physical=0,bTests=0,bPhysical=0,smallRepeatTests=0;
function save(d,m,x,b,s,t){
 bodies.add([d,m,x,b.toString(16),s,t].join(" "));
 bodies.add([d,m,x,flip(b).toString(16),rev6(t),rev6(s)].join(" "));
}
for(const z of small){
 if(z.e!==3)continue;
 if(A(z.tail)===base||target(z.tail,1789)===base)mixed.add(z.d+":"+z.tail);
 const b=mask(z.ids),f=flip(b);
 for(const n of shapes){
  if(n.m||z.d+n.d>8)continue;
  for(const [v,c] of [[z.tail,b],[rev6(base),f]]){
   smallRepeatTests++;
   const x=place(n,target(v,1789)),ov=x.b&c;
   if(ov&&!(ov&(ov-1n)))extra.add(z.d+":"+v+":"+n.d);
  }
 }
}
for(const [,ms,x,h,s,t] of large){
 a.equal(+x,0);
 const M=+ms,b=BigInt("0x"+h);
 for(const z of small){
  const budget=M-z.e;if(budget<0)continue;
  const dmax=8-z.d;
  if(budget===1){
   bTests++;
   const n=place(z,target(t,1789)),ov=n.b&b;
   if(ov&&!(ov&(ov-1n))){bPhysical++;save(16+z.d,0,1,b|n.b,s,n.t);}
  }
  const todo=[{b,t,d:0,m:0}],seen=new Set();
  for(const p of todo){
   visits++;
   for(let k=0;k<8;k++){
    const q=target(p.t,k),n=place(z,q);tests++;
    if(!(p.b&n.b)){
     physical++;save(16+z.d+p.d,budget-p.m,0,p.b|n.b,s,n.t);
    }
    for(const sh of shapes){
     const d=p.d+sh.d,m=p.m+sh.m;
     if(d>dmax||m>budget)continue;
     const n=place(sh,q);if(p.b&n.b)continue;
     const bm=p.b|n.b,key=[d,m,bm.toString(16),n.t].join(":");
     if(!seen.has(key)){seen.add(key);todo.push({b:bm,t:n.t,d,m});}
    }
   }
  }
 }
}
console.error(JSON.stringify({large:large.length,small:small.length,shapes:shapes.length,smallRepeatTests,mixed:[...mixed],externalRepeat:[...extra],bTests,bPhysical,visits,tests,physical,bodies:bodies.size}));
for(const p of bodies)console.log(p);
