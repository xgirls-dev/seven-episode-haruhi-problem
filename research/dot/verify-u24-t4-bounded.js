"use strict";
const fs=require("node:fs"),assert=require("node:assert/strict");
const os=require("node:os"),path=require("node:path");
const {execFileSync}=require("node:child_process");
const {pathFrom,rings}=require("./verify-u22-ring.js");

function verifyHighDeficit(filename){
 const rows=fs.readFileSync(filename,"utf8").trim().split("\n").map(s=>s.split(/\s+/));
 function* perms(s,p=""){if(!s)yield p;else for(let i=0;i<s.length;i++)yield* perms(s.slice(0,i)+s.slice(i+1),p+s[i]);}
 const S=[...perms("1234567")],index=new Map(S.map((x,i)=>[x,i]));
 const O=S.map(s=>index.get(s.slice(1,6)+s[0]+s[6]));
 const A=S.map(s=>index.get(s.slice(2,6)+s[1]+s[0]+s[6]));
 const C=S.map(s=>{const i=s.indexOf("1");return index.get(s.slice(i)+s.slice(0,i));});
 function walk(s,w,seen){
  for(let j=0;j<w.length;j++){
    if(j)s=A[s];
    for(let i=0;i<=Number(w[j]);i++){
      if(i)s=O[s];
      if(seen[C[s]])return -1;
      seen[C[s]]=1;
    }
  }
  return s;
 }
 const bins=Array.from({length:15},()=>Array.from({length:10},()=>[]));
 for(const [d,l,w] of rows){assert(Number(l)>=0);bins[+d][+l].push(w);}
 let pairs=0;
 for(let d=3;d<=14;d++)for(let l=0;l<=9;l++)for(const w of bins[d][l]){
  const taken=new Uint8Array(720),s=walk(0,w,taken);
  assert(s>=0);
  for(let e=Math.max(0,17-d);e<=14&&d+e<=24;e++)for(let m=Math.max(0,5-l);m+l<=9;m++){
    for(const v of bins[e][m]){
      pairs++;
      assert.equal(walk(A[s],v,taken.slice()),-1,`new shape: ${d+e} ${l+m-5} ${w+v}`);
    }
  }
 }
 assert.equal(rows.length,36299);
 assert.equal(pairs,1505148);
 console.error({halfShapes:rows.length,highDeficitPairs:pairs});
}

function verifyTraces(filename){
 const traces=new Set(fs.readFileSync(filename,"utf8").trim().split("\n"));
 const by=Array.from({length:5},()=>({traces:0,masks:new Set()}));
 for(const line of traces){
  const [k,hex,data]=line.split(":");assert.equal(k,"0");
  const route=data.split(";").map(p=>{const [c,s]=p.split(",");return [+c,s]});
  const D=route.length-1;
  assert(D>=1&&D<=4&&route[0][0]===-1);
  assert(route.slice(1).every(([k])=>k>=0&&k<52));
  assert.equal(route.filter(([k])=>k>=8).length,1);
  const {ids,edges}=pathFrom(route);
  assert.equal(ids.length,edges.length+1);
  assert.equal(ids.length,270+30*D);
  assert.equal(ids.reduce((b,i)=>b|(1n<<BigInt(i)),0n),BigInt("0x"+hex));
  assert.equal(route.reduce((sum,[,w])=>sum+[...w].reduce((s,c)=>s+5-Number(c),0),0),24);
  if(!by[D].masks.has(hex)){
    const root=new Set(ids), reachable=new Set(ids);
    for(const ring of rings)if(ring.filter(v=>root.has(v)).length<=1)
      for(const v of ring)reachable.add(v);
    assert(reachable.size<720);
  }
  by[D].traces++;by[D].masks.add(hex);
 }
 const counts=by.slice(1).map(row=>[row.traces,row.masks.size]);
 assert.deepEqual(counts,[[23,23],[42,40],[354,256],[1076,621]]);
 console.error({counts});
}

const tmp=fs.mkdtempSync(path.join(os.tmpdir(),"haruhi-t4-bounded-"));
function run(exe,args,stdout="inherit"){
 return execFileSync(exe,args,{stdio:["ignore",stdout,"inherit"],encoding:"utf8",maxBuffer:16*1024*1024});
}
try{
 const shapes=path.join(tmp,"shapes"),tickets=path.join(tmp,"tickets");
 for(const [exe,name] of [[shapes,"verify-u22-shapes.cpp"],[tickets,"verify-u24-t4-bounded.cpp"]])
   run(process.env.CXX||"g++",["-O3","-std=c++17",path.join(__dirname,name),"-o",exe]);
 const half=path.join(tmp,"half.tsv"),bank=path.join(tmp,"bank.tsv"),trace=path.join(tmp,"trace");
 fs.writeFileSync(half,run(shapes,["14","9"],"pipe"));
 verifyHighDeficit(half);
 const rows=run(shapes,["16","4"],"pipe").trim().split("\n").map(line=>line.split(/\s+/).slice(0,3));
 assert.equal(rows.length,541);
 assert.deepEqual([0,1,2,3,4].map(m=>rows.filter(row=>+row[1]===m).length),[3,15,47,126,350]);
 assert.equal(new Set(rows.map(row=>row[2])).size,541);
 fs.writeFileSync(bank,rows.map(row=>row.join(" ")).join("\n")+"\n");
 run(tickets,[bank,"24","4","24","0","1","0","0","1",trace,"5"]);
 verifyTraces(trace+".0");
 run(process.execPath,[path.join(__dirname,"verify-u22-ring.js"),"--profiles",trace+".0","0"]);
}finally{
 fs.rmSync(tmp,{recursive:true,force:true});
}
