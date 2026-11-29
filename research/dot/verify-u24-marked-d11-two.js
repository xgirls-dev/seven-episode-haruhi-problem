"use strict";
const {labels,pathFrom,corridorCatalogue}=require("./verify-u22-ring.js"),a=require("node:assert/strict"),fs=require("node:fs");
const {to}=corridorCatalogue();
const rows=name=>fs.readFileSync(name,"utf8").split("\n").filter(Boolean);
const cyc=s=>{const p=s.indexOf("1");return s.slice(p)+s.slice(0,p)};
const map=new Map(labels.map((s,i)=>[s,i]));
const bit=labels.map((_,i)=>1n<<BigInt(i)),mask=ids=>ids.reduce((b,i)=>b|bit[i],0n);
const target=(s,k)=>{const q=to[k].map(i=>s[i]).join("");return q+[...s].find(c=>!q.includes(c));};
const rel=(x,s)=>[...x].map(c=>s[+c-1]).join("");
function place(x,s){
 if(!x.cache.has(s))x.cache.set(s,{b:mask(x.ids.map(i=>map.get(cyc(rel(labels[i],s))))),t:rel(x.tail,s)});
 return x.cache.get(s);
}
const small=rows(process.argv[3]).map(row=>{
 const [ds,es,h,r]=row.split(":"),d=+ds,tr=r.split(";").filter(Boolean).map(s=>{const [k,w]=s.split(",");return [+k,w]});
 a(d>=1&&d<=11&&d%2===1&&+es===4);
 const p=pathFrom(tr);a.equal(mask(p.ids),BigInt("0x"+h));return {...p,d,cache:new Map()};
});
const large=rows(process.argv[2]).map(r=>r.split(" ")).filter(([d,m,x])=>d==="11"&&m==="4"&&x==="0");
const neutral=rows(process.argv[4]).map(r=>r.split(" ")).filter(([,m])=>+m===0)
 .map(([d,,w])=>({...pathFrom([[-1,w]]),d:+d,cache:new Map()}));
const bodies=new Set();let visits=0,tests=0,physical=0;
for(const [,,,h,s,t] of large)for(const z of small){
 const root={b:BigInt("0x"+h),t,d:0},todo=[root],seen=new Set();
 const cap=13-z.d;
 for(const p of todo){
  visits++;
  for(let k=0;k<8;k++){
   const q=target(p.t,k),n=place(z,q);tests++;
   if(!(p.b&n.b)){
    physical++;bodies.add([11+z.d+p.d,0,0,(p.b|n.b).toString(16),s,n.t].join(" "));
   }
   for(const x of neutral){
    const d=p.d+x.d;if(d>cap)continue;
    const n=place(x,q);if(p.b&n.b)continue;
    const b=p.b|n.b,key=[d,b.toString(16),n.t].join(":");
    if(!seen.has(key)){seen.add(key);todo.push({b,t:n.t,d});}
   }
  }
 }
}
console.error(JSON.stringify({large:large.length,small:small.length,neutral:neutral.length,visits,tests,physical,bodies:bodies.size}));
for(const p of bodies)console.log(p);
