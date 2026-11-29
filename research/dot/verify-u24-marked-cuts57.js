"use strict";
const {labels,pathFrom,corridorCatalogue}=require("./verify-u22-ring.js"),a=require("node:assert/strict"),fs=require("node:fs");
const {to}=corridorCatalogue();
const rev=s=>[...s].reverse().join(""), rev6=s=>rev(s.slice(0,6))+s[6];
const cyc=s=>{const p=s.indexOf("1");return s.slice(p)+s.slice(0,p)};
const map=new Map(labels.map((s,i)=>[s,i])), revId=labels.map(s=>map.get(cyc(rev(s))));
const bit=labels.map((_,i)=>1n<<BigInt(i)), mask=ids=>ids.reduce((b,i)=>b|bit[i],0n);
const A=s=>s.slice(2,6)+s[1]+s[0]+s[6];
const target=(s,k)=>{const q=to[k].map(i=>s[i]).join("");return q+[...s].find(c=>!q.includes(c));};
const flip=b=>mask(labels.flatMap((_,i)=>b&bit[i]?[revId[i]]:[]));
const body=new Set(),mixed=new Set(),count={};
const norm=fs.readFileSync(process.argv[3],"utf8").split("\n").filter(Boolean).map(r=>r.split(" "));
a.deepEqual(norm.map(([,m,w])=>[+m,w]).sort((x,y)=>x[0]-y[0]),[[0,"55555"],[1,"5555"],[2,"555"],[3,"55"],[4,"5"]]);
function save(X,m,b,s,t){
 if(m<0)return;
 const key=[24,m,X,b.toString(16),s,t].join(" ");
 if(!body.has(key))count[X+":"+m]=(count[X+":"+m]||0)+1;
 body.add(key);
 if(m&&X<=1&&(A(t)===s||target(t,1789)===s))mixed.add(key);
}
function ext(M,b,s,t,left){
 const u=left?rev6(s):t, c=left?flip(b):b, out=[];
 for(const k of [1788,1789])for(const [,ms,w] of norm){
  const price=1+(k===1788)+ +ms;if(price>M)continue;
  const p=pathFrom([[-1,w]],target(u,k)),n=mask(p.ids);
  let ov=n&c;
  if(k===1788){
   const trivial=bit[map.get(cyc(u))];a(ov&trivial);
   ov^=trivial;
  }
  if(!ov||(ov&(ov-1n)))continue;
  out.push({m:price,b:left?flip(n):n,t:left?rev6(p.tail):p.tail});
 }
 return out;
}
let rows=0;
for(const row of fs.readFileSync(process.argv[2],"utf8").split("\n").filter(Boolean)){
 rows++;
 const [d,m,x,h,s,t]=row.split(" "),M=+m;a.equal(+d,24);a.equal(+x,0);a(M>=0&&M<=2);
 const b=BigInt("0x"+h);save(0,M,b,s,t);
 if(!M)continue;
 const L=ext(M,b,s,t,true),R=ext(M,b,s,t,false);
 for(const o of L)save(1,M-o.m,b|o.b,o.t,t);
 for(const o of R)save(1,M-o.m,b|o.b,s,o.t);
 for(const l of L)for(const r of R){
  if((l.b&r.b)&~b)continue;
  save(2,M-l.m-r.m,b|l.b|r.b,l.t,r.t);
 }
}
console.error(JSON.stringify({rows,count,mixed:[...mixed],bodies:body.size}));
for(const x of body)console.log(x);
