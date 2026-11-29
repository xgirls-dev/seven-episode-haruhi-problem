"use strict";
const {labels,pathFrom}=require("./verify-u22-ring.js"), fs=require("node:fs"), a=require("node:assert/strict");
const base="1234567", rev=s=>[...s].reverse().join(""), rev6=s=>rev(s.slice(0,6))+s[6];
const cyc=s=>{const p=s.indexOf("1");return s.slice(p)+s.slice(0,p)};
const map=new Map(labels.map((s,i)=>[s,i])), flip=labels.map(s=>map.get(cyc(rev(s))));
const bit=labels.map((_,i)=>1n<<BigInt(i)), mask=ids=>ids.reduce((b,i)=>b|bit[i],0n);
const trace=s=>s.split(";").filter(Boolean).map(row=>{const [k,w]=row.split(","); return [+k,w]});
const get=file=>fs.readFileSync(file,"utf8").split("\n").filter(Boolean);
function cost(t){
 let d=0,e=0;
 for(const [k,w] of t){const u=[...w].reduce((x,c)=>x+5-Number(c),0); d+=u;e+=5+2*u-w.length-(k===1788?4:k===1789?5:0)}
 return [d,e];
}
let thin=0,heavy=0;const goal=+(process.argv[4]||24);
const all=new Set(),count=new Map();
function save(d,e,b,s,t){
 a.equal(d,goal);a(e>=(goal===22?6:goal===14||goal===12||goal===10||goal===9||goal===8||goal===6||goal===4||goal===2?3:goal===7||goal===5||goal===3?4:5)&&e<=9);
 let key=[d,9-e,0,b.toString(16),s,t].join(" ");
 if(!all.has(key))count.set(e,(count.get(e)||0)+1);
 all.add(key);
}
for(const row of get(process.argv[2])){
 thin++;
 const [u,delta,h,r]=row.split(":"),t=trace(r),p=pathFrom(t),de=cost(t);a.equal(+u,de[0]);a.equal(+delta,de[1]);
 a.equal(mask(p.ids),BigInt("0x"+h));a.equal(p.ids.length,1+p.edges.length-t.filter(x=>x[0]===1788).length);
 save(+u,+delta,mask(p.ids),base,p.tail);
}
for(const row of get(process.argv[3])){
 heavy++;
 const [u,delta,cs,ls,rs]=row.split(":"),C=[[-1,cs]],L=trace(ls),R=trace(rs),c=pathFrom(C),l=pathFrom(L,rev6(base)),r=pathFrom(R,c.tail);
 const h=mask(c.ids),m=mask(l.ids.map(i=>flip[i])),n=mask(r.ids), b=h|m|n;
 a.equal(h&m,bit[map.get(cyc(base))]);a.equal(h&n,bit[map.get(cyc(c.tail))]);a.equal((m&n)&~h,0n);
 const cc=cost([...C,...L,...R]);a.equal(+u,cc[0]);a.equal(+delta,cc[1]);
 for(const [t,p] of [[C,c],[L,l],[R,r]])a.equal(p.ids.length,1+p.edges.length-t.filter(x=>x[0]===1788).length);
 save(+u,+delta,b,rev6(l.tail),r.tail);
}
for(const key of all)console.log(key);
console.error(JSON.stringify({thin,heavy,distinct:all.size,by:Object.fromEntries(count)}));
