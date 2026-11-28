"use strict";
const {labels,pathFrom,corridorCatalogue,solve,verify,makePath}=require("./verify-rooted-ring-cover.js");
const fs=require("node:fs"),assert=require("node:assert/strict");
const lines=fs.readFileSync(process.argv[2],"utf8").trim().split("\n");
assert(lines.every(l=>Number(l.split(" ")[1])>=0));
const z=lines.map(s=>s.split(" ")).filter(([u,m])=>+u<=16&&+m===0).map(([u,m,w])=>[+u,+m,w]);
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
    if(a>U||d>E)continue;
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
const seen=new Map(), records=[], stats={};
let central=0,tries=0,hits=0,minH=99,maxH=0;
const rotorCounts=[0,0],reasons={};
for(const row of fs.readFileSync(process.argv[3],"utf8").trim().split("\n").filter(Boolean)){
 const [us,ds,hs,route]=row.split(":"), U=Number(us),D=Number(ds),M=BigInt("0x"+hs);
 const trace=route.split(";").filter(Boolean).map(x=>{const [k,w]=x.split(",");return [Number(k),w]});
 const core=pathFrom(trace);assert.equal(M,bin(core.ids));assert.equal(D,4);
 assert(trace.slice(1).every(([j])=>j>=1788));
 const left=wings("6543217",rm(M),19-U,4-D),right=wings(core.tail,M,19-U,4-D);
 left.forEach(p=>p.b=rm(p.b));
 central++;
 for(const L of left)for(const R of right){
  const K=4-D-L.m-R.m;if(K<0||L.u+R.u!==19-U)continue;
  tries++;
  if(L.b & R.b)continue;
  hits++;
  const joints=trace.length-1+L.p.length+R.p.length;
  minH=Math.min(minH,joints);maxH=Math.max(maxH,joints);
  if(!stats[joints])stats[joints]=[0,0,0,0,0];
  stats[joints][0]++;
  const combined=M|L.b|R.b, key=K+":"+combined.toString(16);
  const root=read(combined);
  const C=(720-root.length-29*K)/5;
  assert(Number.isInteger(C)&&C>=0);
  const l=pathFrom(L.p,"6543217").edges.reverse().map(([a,b,d])=>[rev(b),rev(a),d]);
  const r=pathFrom(R.p,core.tail).edges;
  const edges=[...l,...core.edges,...r];
  assert.equal(edges.reduce((a,[,,d])=>a+d,0)+6*C+35*K,858);
  if(!seen.has(key)){
   const result=solve(root,K,+process.argv[4]||0);
   if(result.status==="covered"){
    verify(root,result.rings,result.rotor);
    const word=makePath(edges,result.rings,result.rotor);
    assert.equal(word.length,5904);console.log("FOUND "+word);process.exit(0);
   }
   seen.set(key,result.status);
   rotorCounts[K]++;
   const reason=result.reason||result.status;reasons[reason]=(reasons[reason]||0)+1;
  }
  records.push([joints,key,seen.get(key)]);
 }
}
const byDepth=new Set(), status={impossible:0,undecided:0,covered:0};
for(const [h,key,out] of records){
 const dk=h+":"+key;
 if(byDepth.has(dk))continue;
 byDepth.add(dk);
 stats[h][1]++;stats[h][out==="impossible"?2:out==="undecided"?3:4]++;
}
for(const out of seen.values())status[out]++;
console.log(JSON.stringify({central,tries,hits,minH,maxH,uniqueMasks:seen.size,stats,status,rotorCounts,reasons}));
