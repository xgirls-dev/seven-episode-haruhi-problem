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
const small=rows(process.argv[2]).map(row=>{
 const [ds,es,h,r]=row.split(":"),tr=r.split(";").filter(Boolean).map(s=>{const [k,w]=s.split(",");return [+k,w]});
 const p=pathFrom(tr);a.equal(mask(p.ids),BigInt("0x"+h));return {...p,d:+ds,e:+es};
});
const shapes=rows(process.argv[3]).map(r=>r.split(" ")).filter(([d,m])=>+m<=2&&+d%2===0).map(([d,m,w])=>({...pathFrom([[-1,w]]),d:+d,m:+m}));
let ext=0,tests=0,closed=0,closedExt=0;
const cases={};
for(const z of small){
 const lim=6-z.e;if(lim<1||z.d%2)continue;
 if(A(z.tail)===base||target(z.tail,1789)===base)closed++;
 const b=mask(z.ids),f=flip(b);
 for(const n of shapes){
  if(z.d+n.d>+process.argv[4])continue;
  for(const k of [1788,1789]){
   const price=1+(k===1788)+n.m;if(price>lim)continue;
   for(const [v,c,start] of [[z.tail,b,base],[rev6(base),f,rev6(z.tail)]]){
    tests++;const x=place(n,target(v,k));
    let ov=x.b&c;if(k===1788)ov&=~bit[map.get(cyc(v))];
    if(!ov||(ov&(ov-1n)))continue;
    ext++;cases[z.e+":"+k+":"+n.m]=(cases[z.e+":"+k+":"+n.m]||0)+1;
    if(price<lim&&(A(x.t)===start||target(x.t,1789)===start))closedExt++;
   }
  }
 }
}
console.log(JSON.stringify({small:small.length,shapes:shapes.length,ext,tests,closed,closedExt,cases}));
