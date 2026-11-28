"use strict";
const {labels,rings,rotors,pathFrom,corridorCatalogue,solve,solveTwo,solveMany,verify,makePath}=require("./verify-u22-ring.js");
const fs=require("node:fs"),assert=require("node:assert/strict");
const lines=fs.readFileSync(process.argv[2],"utf8").trim().split("\n");
assert(lines.every(l=>Number(l.split(" ")[1])>=0));
const z=lines.map(s=>s.split(" ")).filter(([u,m])=>+u<=23&&+m<=5).map(([u,m,w])=>[+u,+m,w]);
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
function wings(start,occupied,U,E,ok=()=>true,save=null,total=E){
 let layer=[{u:0,m:0,b:0n,end:start,p:[]}];
 const all=[];
 while(layer.length){
  for(const p of layer)if(save)save(p);else all.push(p);
  const next=new Map();
  for(const {u,m,b,end,p} of layer){
   for(let j=0;j<z.length;j++){
    const [du,dm,w]=z[j],a=u+du,d=m+dm;
    if(a>U||d>E||2*((U-a)%2)>total-d||!ok(a,d))continue;
    if((du%2)&&U%2===0&&total<4)continue;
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
const bitRings=rings.map(bin),bitRotors=rotors.map(bin),universe=(1n<<720n)-1n;
function simpleSupport(M,K){
 let joined=M;
 for(const R of bitRings){const overlap=R&M;if((overlap&(overlap-1n))===0n)joined|=R;}
 if(joined===universe)return true;
 if(K)for(const R of bitRotors){const overlap=R&M;if((overlap&(overlap-1n))===0n)joined|=R;}
 return joined===universe;
}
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
  if(7-X-q-e>=2*((23-u)%2))tryCycle(body);
  return;
 }
 if(process.env.HARUHI_ONLY_X&&X!==+process.env.HARUHI_ONLY_X)return;
 const max=8-X-q-e;if(max<0||max<2*((23-u)%2))return;
 const L=wings(rev6(start),rm(mask),23-u,Math.floor(max/2),()=>true,null,max);
 const groups=new Map();
 for(const l of L){
  l.rev=rm(l.b);
  if(!groups.has(l.u))groups.set(l.u,[]);groups.get(l.u).push(l);
 }
 const h=23-u;
 const target=Array.from({length:h+1},()=>[]);
 for(const [lu,ls] of groups){
  let m=99;for(const l of ls)m=Math.min(m,l.m);
  target[h-lu].push([m,max-m]);
 }
 const reachable=Array.from({length:h+1},()=>Array(max+1).fill(false));
 for(let d=0;d<=h;d++)for(let m=0;m<=max;m++){
  for(let u=d;u<=h;u++)if(target[u].some(([lo,hi])=>m+2*((u-d)%2)<=hi)){reachable[d][m]=true;break;}
 }
 wings(tail,mask,h,max,(a,d)=>reachable[a][d],r=>{
  if(!target[r.u].some(([lo,hi])=>r.m>=lo&&r.m<=hi))return;
  for(const l of groups.get(h-r.u)||[]){
   const K=max-l.m-r.m;
   if(K<0||l.m>r.m)continue;
   tally(table,X+":raw");
   const b=l.rev;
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
   const result=!simpleSupport(M,K)?{status:'impossible',reason:'uncovered class'}:solveMany(root,K,limit);
   const val=result.status+":"+(result.reason||"forest");
   status.set(key,val);
   raw.push({X,K,key,value:val,joins:l.p.length+r.p.length+edges.length-coreEdges.length,rootSize:root.length});
   if(result.status==="covered"){
    const word=makePath(edges,result.rings,result.rotors||result.rotor);
    assert.equal(word.length,5904);console.log("FOUND "+word);process.exit(0);
   }
  }
 });
}
if(branch==="cuts")for(const row of fs.readFileSync(process.argv[3],"utf8").split("\n").filter(x=>x.startsWith("hit "))){
 const [,q,u,m,a,b]=row.split(" "),k=1788+Number(q),d=Number(u),e=Number(m),isQ=+(k===1788);
 if(e!==7-isQ||d%2===0)continue;
 const t=pathFrom([[-1,a],[k,b]]),M=bin(t.ids);
 const key=[d,e,isQ,M,t.tail].join(":");
 if(centerKeys.has(key))continue;
 centerKeys.add(key);centerCnt++;
 check({D:e,e,u:d,mask:M,start:base,tail:t.tail,leftTrace:[],coreEdges:t.edges,rightTrace:[],X:1,q:isQ});
}
else for(const row of fs.readFileSync(process.argv[3],"utf8").trim().split("\n").filter(Boolean)){
 const [us,ds,hs,route]=row.split(":"),u=Number(us),D=Number(ds),M=BigInt("0x"+hs);
 if(branch==="mixed"&&D>7)continue;
 const trace=route.split(";").filter(Boolean).map(x=>{const [k,w]=x.split(",");return [Number(k),w]});
 const t=pathFrom(trace);assert.equal(M,bin(t.ids));assert(D>=3&&D<=8);
 const center=[u,D,M.toString(16),t.tail].join(":");
 if(centerKeys.has(center))continue;
 centerKeys.add(center);centerCnt++;
 if(centerCnt%50===0||process.env.HARUHI_PROGRESS)console.error('core batch',centerCnt,'profiles',status.size);
 const B={D,e:D,u,mask:M,start:base,tail:t.tail,leftTrace:[],coreEdges:t.edges,rightTrace:[],X:0,q:0};
 check(B);
 const modes=[1788,1789];
 if(D>7||(branch==="mixed"&&D>6))continue;
 const p=branch==="mixed"?7:8;
 const left=[...extension(rm(M),rev6(base),23-u,p-1-D,modes)];
 const right=[...extension(M,t.tail,23-u,p-1-D,modes)];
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
 if(D<=p-2){
  for(const a of left)for(const b of right){
   const q=+(a.k===1788)+(b.k===1788);
   if(D+a.m+b.m+q>p-2||u+a.u+b.u>23)continue;
   if(bitCount((M|rm(a.b))&b.b)-(b.k===1788?1:0)!==1)continue;
   check({...B,e:D+a.m+b.m,u:u+a.u+b.u,mask:M|rm(a.b)|b.b,start:rev6(a.end),tail:b.end,leftTrace:pathFrom(a.p,rev6(base)).edges,rightTrace:pathFrom(b.p,t.tail).edges,X:2,q});
  }
 }
}
const result=new Map();
for(const v of status.values())tally(result,v);
console.log(JSON.stringify({centerCnt,counts:Object.fromEntries(table),status:Object.fromEntries(result),cycleProfiles:[...cycleStats.values()].map(p=>({X:p.X,u:p.u,e:p.e,mask:p.mask.toString(16),start:p.start,tail:p.tail,edges:[...edgeReverse(p.leftTrace),...p.coreEdges,...p.rightTrace]}))}));
if(process.env.HARUHI_PROFILES)fs.writeFileSync(process.env.HARUHI_PROFILES,raw.map(x=>JSON.stringify(x)).join("\n")+"\n");
