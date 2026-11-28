"use strict";
const {labels,pathFrom,corridorCatalogue,solve,solveTwo,verify,makePath}=require("./verify-u20-ring.js");
const fs=require("node:fs"),assert=require("node:assert/strict");
const lines=fs.readFileSync(process.argv[2],"utf8").trim().split("\n");
assert(lines.every(l=>Number(l.split(" ")[1])>=0));
const z=lines.map(s=>s.split(" ")).filter(([u,m])=>+u<=21&&+m<=3).map(([u,m,w])=>[+u,+m,w]);
const {to}=corridorCatalogue();
const bit=Array.from({length:720},(_,i)=>1n<<BigInt(i));
const bin=x=>x.reduce((b,i)=>b|bit[i],0n);
const read=b=>labels.flatMap((_,i)=>(b&bit[i])?[i]:[]);
const rev=s=>[...s].reverse().join("");
const rev6=s=>rev(s.slice(0,6))+s[6];
function canon(s){let i=s.indexOf("1");return s.slice(i)+s.slice(0,i);}
const labelid=new Map(labels.map((x,i)=>[x,i]));
const ri=labels.map(x=>labelid.get(canon(rev(x))));
assert(ri.every((x,i)=>ri[x]===i));
const rm=b=>bin(read(b).map(i=>ri[i]));
const cat=z.map(()=>new Map());
function item(j,start){
 const c=cat[j];if(c.has(start))return c.get(start);
 const [u,m,w]=z[j],p=pathFrom([[-1,w]],start),a={b:bin(p.ids),end:p.tail};
 assert.equal(p.ids.length,30+11*u-6*m);
 c.set(start,a);return a;
}
function append(end,k,j){
 const a=to[k].map(i=>end[i]).join("");
 const s=a+[...end].find(x=>!a.includes(x));
 return item(j,s);
}
function wings(start,occupied,U,E){
 let layer=[{u:0,m:0,b:0n,end:start,p:[]}];
 const all=[];
 while(layer.length){
  all.push(...layer);
  const next=new Map();
  for(const {u,m,b,end,p} of layer){
   for(let j=0;j<z.length;j++){
    const [du,dm,w]=z[j],a=u+du,d=m+dm;
    if(a>U||d>E||2*((U-a)%2)>E-d)continue;
    if((du%2)&&U%2===0&&E<4)continue;
    for(let k=0;k<8;k++){
     const q=append(end,k,j);
     if(q.b&(b|occupied))continue;
     const v=q.b|b,key=[a,d,q.end,v.toString(16)].join(":");
     if(!next.has(key))next.set(key,{u:a,m:d,end:q.end,b:v,p:[...p,[k,w]]});
    }
   }
  }
  layer=[...next.values()];
 }
 return all;
}

const base="1234567";
function target(s,k){
 const a=to[k].map(i=>s[i]).join("");
 return a+[...s].find(x=>!a.includes(x));
}
const bitCount=b=>{let n=0;for(;b;b&=b-1n)n++;return n;};
const table=new Map(), status=new Map(), cycleStats=new Map(), raw=[];
function tally(M,key){M.set(key,(M.get(key)||0)+1);}
let centerCnt=0;const centerKeys=new Set();
const branch=process.argv[4]||"open";
const limit=+process.argv[5]||0;
function edgeReverse(edges){return edges.slice().reverse().map(([a,b,d])=>[rev(b),rev(a),d]);}
// Attach one A chain at a special cut, possibly on the reversed
// left orientation. Only its one nontrivial repeated slot is allowed.
function* extension(M,start,maxU,maxM,kind){
 for(let j=0;j<z.length;j++){
  const [u,m,w]=z[j];if(u>maxU||m>maxM)continue;
  for(const k of kind){
   const a=item(j,target(start,k));
   if(bitCount(M&a.b)-(k===1788?1:0)!==1)continue;
   yield {u,m,k,b:a.b,end:a.end,p:[[k,w]]};
  }
 }
}
function tryCycle(body){
 const a=body.tail.slice(2,6)+body.tail[1]+body.tail[0]+body.tail[6];
 if(a!==body.start&&target(body.tail,1789)!==body.start)return;
 const id=[body.X,body.u,body.e,body.mask.toString(16),body.start,body.tail].join(":");
 cycleStats.set(id,body);
}
function check(body){
 const {D,e,u,mask,start,tail,leftTrace,coreEdges,rightTrace,X,q}=body;
 if(branch==="mixed"){
  if(5-X-q-e>=2*((21-u)%2))tryCycle(body);
  return;
 }
 const max=6-X-q-e;if(max<0)return;
 const L=wings(rev6(start),rm(mask),21-u,max), R=wings(tail,mask,21-u,max);
 const groups=new Map();
 for(const r of R){if(!groups.has(r.u))groups.set(r.u,[]);groups.get(r.u).push(r);}
 for(const l of L){
  const b=rm(l.b);
  for(const r of groups.get(21-u-l.u)||[]){
   const K=max-l.m-r.m;
   if(K<0)continue;
   tally(table,X+":raw");
   if(b&r.b)continue;
   tally(table,X+":physical");
   const M=mask|b|r.b,key=K+":"+M.toString(16);
   tally(table,X+":"+K+":codes");
   if(status.has(key))continue;
   const root=read(M), C=(720-root.length-29*K)/5;
   assert(Number.isInteger(C));
   if(C<0){status.set(key,"impossible:cardinality");continue;}
   const lEdges=pathFrom(l.p,rev6(start)).edges, rEdges=pathFrom(r.p,tail).edges;
   const edges=[...edgeReverse(lEdges),...edgeReverse(leftTrace),...coreEdges,...rightTrace,...rEdges];
   assert.equal(edges.reduce((a,[,,d])=>a+d,0)+6*C+35*K,858);
   const result=K===2?solveTwo(root,limit):solve(root,K,limit);
   const val=result.status+":"+(result.reason||"forest");
   status.set(key,val);
   raw.push({X,K,key,value:val,joins:l.p.length+r.p.length+edges.length-coreEdges.length,rootSize:root.length});
   if(result.status==="covered"){
    const word=makePath(edges,result.rings,result.rotors||result.rotor);
    assert.equal(word.length,5904);console.log("FOUND "+word);process.exit(0);
   }
  }
 }
}
for(const row of fs.readFileSync(process.argv[3],"utf8").trim().split("\n").filter(Boolean)){
 const [us,ds,hs,route]=row.split(":"),u=Number(us),D=Number(ds),M=BigInt("0x"+hs);
 if(branch==="mixed"&&D>5)continue;
 const trace=route.split(";").filter(Boolean).map(x=>{const [k,w]=x.split(",");return [Number(k),w]});
 const t=pathFrom(trace);assert.equal(M,bin(t.ids));assert(D>=3&&D<=6);
 const center=[u,D,M.toString(16),t.tail].join(":");
 if(centerKeys.has(center))continue;
 centerKeys.add(center);centerCnt++;
 const B={D,e:D,u,mask:M,start:base,tail:t.tail,leftTrace:[],coreEdges:t.edges,rightTrace:[],X:0,q:0};
 check(B);
 const modes=branch==="mixed"?[1789]:[1788,1789];
 if(D>5||(branch==="mixed"&&D>4))continue;
 const p=branch==="mixed"?5:6;
 const left=[...extension(rm(M),rev6(base),21-u,p-1-D,modes)];
 const right=[...extension(M,t.tail,21-u,p-1-D,modes)];
 for(const a of left){
  const q=+(a.k===1788);
  if(D+a.m+q>p-1)continue;
  check({...B,e:D+a.m,u:u+a.u,mask:M|rm(a.b),start:rev6(a.end),leftTrace:pathFrom(a.p,rev6(base)).edges,X:1,q});
 }
 for(const a of right){
  const q=+(a.k===1788);
  if(D+a.m+q>p-1)continue;
  check({...B,e:D+a.m,u:u+a.u,mask:M|a.b,tail:a.end,rightTrace:pathFrom(a.p,t.tail).edges,X:1,q});
 }
 if(branch==="open"&&D<=4){
  for(const a of left)for(const b of right){
   if(a.k!==1789||b.k!==1789||D+a.m+b.m>4||u+a.u+b.u>21)continue;
   if(bitCount((M|rm(a.b))&b.b)!==1)continue;
   check({...B,e:D+a.m+b.m,u:u+a.u+b.u,mask:M|rm(a.b)|b.b,start:rev6(a.end),tail:b.end,leftTrace:pathFrom(a.p,rev6(base)).edges,rightTrace:pathFrom(b.p,t.tail).edges,X:2});
  }
 }
}
const result=new Map();
for(const v of status.values())tally(result,v);
console.log(JSON.stringify({centerCnt,counts:Object.fromEntries(table),status:Object.fromEntries(result),cycleProfiles:[...cycleStats.values()].map(p=>({X:p.X,u:p.u,e:p.e,mask:p.mask.toString(16),start:p.start,tail:p.tail,edges:[...edgeReverse(p.leftTrace),...p.coreEdges,...p.rightTrace]}))}));
if(process.env.HARUHI_PROFILES)fs.writeFileSync(process.env.HARUHI_PROFILES,raw.map(x=>JSON.stringify(x)).join("\n")+"\n");
