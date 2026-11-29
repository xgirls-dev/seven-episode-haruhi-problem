"use strict";
const {labels,pathFrom,corridorCatalogue}=require("./verify-u22-ring.js"),a=require("node:assert/strict"),fs=require("node:fs");
const {to}=corridorCatalogue(),base="1234567";
const rows=name=>fs.readFileSync(name,"utf8").split("\n").filter(Boolean);
const cyc=s=>{const p=s.indexOf("1");return s.slice(p)+s.slice(0,p)};
const map=new Map(labels.map((s,i)=>[s,i]));
const bit=labels.map((_,i)=>1n<<BigInt(i)),mask=ids=>ids.reduce((b,i)=>b|bit[i],0n);
const target=(s,k)=>{const q=to[k].map(i=>s[i]).join("");return q+[...s].find(c=>!q.includes(c));};
const rel=(x,s)=>[...x].map(c=>s[+c-1]).join("");
function place(x,s){return {b:mask(x.ids.map(i=>map.get(cyc(rel(labels[i],s))))),t:rel(x.tail,s)}}
const small=rows(process.argv[3]).filter(x=>x.startsWith("2:3:")).map(row=>{
 const [,,h,r]=row.split(":"),tr=r.split(";").filter(Boolean).map(s=>{const [k,w]=s.split(",");return [+k,w]});
 const p=pathFrom(tr);a.equal(mask(p.ids),BigInt("0x"+h));return p;
});
a.equal(small.length,4);
const large=rows(process.argv[2]).map(r=>r.split(" ")).filter(([d,m,x])=>d==="22"&&m==="3"&&x==="0");
a.equal(large.length,12);
const neutral=pathFrom([[-1,"55555"]]),bodies=new Set();
let visits=0,tests=0,physical=0;
for(const [,,,h,s,t] of large){
 const root={b:BigInt("0x"+h),t},todo=[root],seen=new Set([h+":"+t]);
 for(const p of todo){
  visits++;
  for(let k=0;k<8;k++){
   const q=target(p.t,k);
   for(const sm of small){
    tests++;const n=place(sm,q);
    if(p.b&n.b)continue;
    physical++;bodies.add([24,0,0,(p.b|n.b).toString(16),s,n.t].join(" "));
   }
   const n=place(neutral,q);
   if(p.b&n.b)continue;
   const b=p.b|n.b,key=b.toString(16)+":"+n.t;
   if(!seen.has(key)){seen.add(key);todo.push({b,t:n.t})}
  }
 }
}
console.error(JSON.stringify({large:large.length,small:small.length,visits,tests,physical,bodies:bodies.size}));
for(const p of bodies)console.log(p);
