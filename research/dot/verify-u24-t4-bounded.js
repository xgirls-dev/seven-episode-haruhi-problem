"use strict";
const fs=require("node:fs"),assert=require("node:assert/strict");
const os=require("node:os"),path=require("node:path");
const {execFileSync}=require("node:child_process");
const {pathFrom,rings,rotors}=require("./verify-u22-ring.js");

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

const expected=[null,[23,23],[42,40],[354,256],[1076,621],[2371,1035],[5102,1425],[6834,1437],[7256,1071],[2252,191],[432,49],[96,9],[0,0]];
function verifyRows(input,lo,hi,K,want){
 const traces=new Set(input.trim().split("\n").filter(Boolean));
 const masks=new Set();
 for(const line of traces){
  const [k,hex,data]=line.split(":");assert.equal(Number(k),K);
  const route=data.split(";").map(p=>{const [c,s]=p.split(",");return [+c,s]});
  const D=route.length-1;
  assert(D>=lo&&D<=hi&&route[0][0]===-1);
  assert(route.slice(1).every(([k])=>k>=0&&k<52));
  assert.equal(route.filter(([k])=>k>=8).length,1);
  const {ids,edges}=pathFrom(route);
  assert.equal(ids.length,edges.length+1);
  assert.equal(ids.length,270+30*D+6*K);
  assert(90-6*D-7*K>=0);
  assert.equal(ids.reduce((b,i)=>b|(1n<<BigInt(i)),0n),BigInt("0x"+hex));
  assert.equal(route.reduce((sum,[,w])=>sum+[...w].reduce((s,c)=>s+5-Number(c),0),0),24);
  if(!masks.has(hex)){
    const root=new Set(ids), reachable=new Set(ids);
    for(const ring of (K?rings.concat(rotors):rings))if(ring.filter(v=>root.has(v)).length<=1)
      for(const v of ring)reachable.add(v);
    assert(reachable.size<720);
  }
  masks.add(hex);
 }
 const counts=[traces.size,masks.size];
 assert.deepEqual(counts,want);
 console.error({K,depths:[lo,hi],counts});
}

const shortcut=process.argv[2]==="--audit";
if(shortcut){
 const depth=Number(process.argv[3]);
 assert(expected[depth]);
 verifyRows(fs.readFileSync(process.argv[4],"utf8"),depth,depth,0,expected[depth]);
 process.exit(0);
}
const finish=process.argv[2]==="--finish";
const finishCuts=[[0,13,15,[0,0]],[1,1,13,[2120,507]],[2,1,12,[135,29]],[3,1,11,[8,2]],[4,1,10,[0,0]]];
if(process.argv[2]==="--audit-finish"){
 assert.equal(process.argv.length,8);
 finishCuts.forEach(([k,lo,hi,want],i)=>verifyRows(fs.readFileSync(process.argv[3+i],"utf8"),lo,hi,k,want));
 process.exit(0);
}
const bankOnly=process.argv[2]==="--bank";
const first=Number(finish||bankOnly?1:process.argv[2]||1),last=Number(finish||bankOnly?1:process.argv[3]||expected.length-1);
assert(Number.isInteger(first)&&Number.isInteger(last)&&first>=1&&first<=last&&last<expected.length);
const jobs=Number(process.env.HARUHI_JOBS||4);
assert(Number.isInteger(jobs)&&jobs>=1&&jobs<=12);
const tmp=fs.mkdtempSync(path.join(os.tmpdir(),"haruhi-t4-bounded-"));
function run(exe,args,stdout="inherit"){
 return execFileSync(exe,args,{stdio:["ignore",stdout,"inherit"],encoding:"utf8",maxBuffer:16*1024*1024});
}
try{
 const shapes=path.join(tmp,"shapes"),tickets=path.join(tmp,"tickets");
 const compile=(exe,name)=>run(process.env.CXX||"g++",["-O3","-std=c++17",path.join(__dirname,name),"-o",exe]);
 compile(shapes,"verify-u22-shapes.cpp");
 const half=path.join(tmp,"half.tsv"),bank=path.join(tmp,"bank.tsv"),trace=path.join(tmp,"trace");
 fs.writeFileSync(half,run(shapes,["14","9"],"pipe"));
 verifyHighDeficit(half);
 const catalogue=run(shapes,["16","4"],"pipe").trim().split("\n").map(line=>line.split(/\s+/));
 const rows=catalogue.map(row=>row.slice(0,3));
 assert.deepEqual(catalogue.filter(x=>x[3]==="1").map(x=>x.slice(0,3)),[["0","0","55555"]]);
 assert.equal(rows.length,541);
 assert.deepEqual([0,1,2,3,4].map(m=>rows.filter(row=>+row[1]===m).length),[3,15,47,126,350]);
 assert.equal(new Set(rows.map(row=>row[2])).size,541);
 fs.writeFileSync(bank,rows.map(row=>row.join(" ")).join("\n")+"\n");
 if(bankOnly){
  assert.equal(process.argv.length,4);
  fs.copyFileSync(bank,process.argv[3]);
 }else{
 compile(tickets,finish?"verify-u24-t4-range.cpp":"verify-u24-t4-bounded.cpp");
 if(finish){
  for(const [k,lo,hi,want] of finishCuts){
   run(tickets,[bank,String(lo),String(hi),String(jobs),trace,String(k)]);
   const input=Array.from({length:jobs},(_,i)=>fs.readFileSync(trace+"."+i,"utf8")).join("");
   verifyRows(input,lo,hi,k,want);
  }
 }else for(let depth=first;depth<=last;depth++){
   run(tickets,[bank,String(depth),String(jobs),trace]);
   const input=Array.from({length:jobs},(_,i)=>fs.readFileSync(trace+"."+i,"utf8")).join("");
   fs.writeFileSync(trace,input);
   verifyRows(input,depth,depth,0,expected[depth]);
   run(process.execPath,[path.join(__dirname,"verify-u22-ring.js"),"--profiles",trace,"0"]);
 }
 }
}finally{
 fs.rmSync(tmp,{recursive:true,force:true});
}
