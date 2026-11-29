"use strict";
const {labels,pathFrom,corridorCatalogue}=require("./verify-u22-ring.js");
const fs=require("node:fs"),assert=require("node:assert/strict");
const cap=+process.argv[3],maxD=+(process.argv[4]||13);assert(Number.isInteger(cap)&&cap>=0&&cap<=10);
const z=fs.readFileSync(process.argv[2],"utf8").trim().split("\n").map(s=>s.split(" ")).map(([u,m,w])=>{
 const f=5-Number(w[0]),l=5-Number(w.at(-1));
 return {u:+u,e:2*+u+ +m-W(f)-W(l),w,f,l};
});
function W(d){return d===0?0:d===1?4:5;}
assert(z.every(p=>p.e>=0&&p.e<=cap));
const to=corridorCatalogue().to,base="1234567",start=1n<<BigInt(labels.indexOf(base));
const bin=x=>x.reduce((b,i)=>b|(1n<<BigInt(i)),0n);
const stash=z.map(()=>new Map());
const after=(s,k)=>{let a=to[k].map(i=>s[i]).join("");return a+[...s].find(x=>!a.includes(x));};
function item(i,s){
 const c=stash[i];if(c.has(s))return c.get(s);
 const raw=pathFrom([[-1,z[i].w]],s),p={b:bin(raw.ids),end:raw.tail};
 c.set(s,p);return p;
}
function canon(s){const i=s.indexOf("1");return s.slice(i)+s.slice(0,i);}
const ids=new Map(labels.map((s,i)=>[s,i]));
const table=[];
for(let f=0;f<3;f++){
 const out=new Map();
 const dfs=(s,l,u,c,M,t)=>{
  if(c+W(l)<=cap){
   const p=[f,u,c+W(l),M^start,s,t];
   out.set(p.slice(1,5).join(":"),p);
  }
  for(let j=0;j<z.length;j++){
   const p=z[j];if(u+p.u>maxD)continue;
   for(let k=0;k<2;k++){
    if(Math.max(l,p.f)<k+1)continue;
    const d=c+p.e+W(l)+W(p.f)-(4+k);
    if(d>cap)continue;
    const a=item(j,after(s,1788+k));
    const b=k===0?a.b&~(1n<<BigInt(ids.get(canon(s)))):a.b;
    if(M&b)continue;
    dfs(a.end,p.l,u+p.u,d,M|b,[...t,[1788+k,p.w]]);
   }
  }
 };
 dfs(base,f,0,0,start,[]);
 table.push(...out.values());
 console.error(f,out.size);
}
for(const [f,u,c,b,s,t] of table){
 console.log(f,u,c,b.toString(16),s,t.map(x=>x.join(",")).join(";")||"-");
}
