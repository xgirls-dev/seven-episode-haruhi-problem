"use strict";
const fs=require("node:fs"), os=require("node:os"), path=require("node:path"), assert=require("node:assert/strict");
const {spawnSync}=require("node:child_process");
const tmp=fs.mkdtempSync(path.join(os.tmpdir(),"har-u23-complete-")),cxx=process.env.CXX||"g++";
function run(program,args,file=null){
 const fd=file===null?null:fs.openSync(file,"w");
 try{
  const r=spawnSync(program,args.map(String),{encoding:"utf8",stdio:["ignore",fd??"pipe","pipe"],maxBuffer:8*1024*1024});
  if(r.error||r.status!==0)throw Error(String(r.error||r.stderr||program+": "+r.status+"/"+r.signal));
  return [r.stdout||"",r.stderr||""];
 }finally{if(fd!==null)fs.closeSync(fd)}
}
const p=(name)=>path.join(tmp,name);
const code=(name)=>path.join(__dirname,name);
const node=(name,args,out=null)=>run(process.execPath,[code(name),...args],out);
const count=(file)=>Number(run("awk",["END {print NR}",file])[0].trim());
try{
 const b={};
 for(const name of ["verify-frontier-shapes","verify-u23-core","verify-u23-heavy","verify-u23-wings"]){
  b[name]=p(name);
  run(cxx,["-O3","-std=c++20",code(name+".cpp"),"-o",b[name]]);
 }
 const full=p("full"),thin=p("thin46"),low=p("low40");
 const [,report]=run(b["verify-frontier-shapes"],[23,54],full);
 const maxima=report.match(/maxima((?: \d+)+)/)[1].trim().split(/\s+/).map(Number);
 assert.deepEqual(maxima,[4,4,8,8,12,12,15,15,19,19,23,23,26,26,30,30,33,33,35,37,39,40,42,43]);
 for(let u=0;u<maxima.length;u++)assert(4+2*u-maxima[u]>=2*(u%2));
 const [audit]=run("awk",['$4=="1" && 2*$1+$2<54 {pairs[$1":"2*$1+$2]=1; if (($1||$2)&&$2<5) bad++; if($1%2) odd++} END{for(p in pairs)n++; print NR,n,bad+0,odd+0}',full]);
 assert.equal(audit.trim(),"90639199 48 0 0");
 const calc='function w(k){return k=="5"?0:k=="4"?4:5} ';
 const e='2*$1+$2-w(substr($3,1,1))-w(substr($3,length($3),1))';
 run("awk",[calc+e+"<=46 {print $1,$2,$3}"],full,thin);
 run("awk",[calc+"$1<=16 && "+e+"<=40 {print $1,$2,$3}"],full,low);
 const high=p("high"),small=p("small");
 process.env.HARUHI_ROWS=String(count(thin));assert.equal(+process.env.HARUHI_ROWS,9689485);
 delete process.env.HARUHI_GOALS;
 const [,hs]=run(b["verify-u23-core"],[thin,23,858,0,0,0,0],high);
 const h=hs.trim().split("\n");
 assert.deepEqual(h.slice(0,24).map(x=>+x.split(" ")[1]),[255,8,7,10,10,14,14,18,18,22,23,27,27,31,31,35,36,39,40,44,44,48,49,52]);
 assert.deepEqual(h.slice(24).map(x=>+x.split(" ").at(-1)),[3186,84,1440,48,488,12,88]);
 process.env.HARUHI_ROWS=String(count(low));process.env.HARUHI_GOALS="1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16";
 run(b["verify-u23-core"],[low,23,858,0,0,0,14],small);
 assert.equal(count(small),39883);assert.equal(count(high),5346);
 const cores=p("cores");
 const all=fs.readFileSync(small,"utf8")+fs.readFileSync(high,"utf8");fs.writeFileSync(cores,all);
 assert.equal(count(cores),45229);
 const tiny=p("tiny7"),tails=p("tails"),heavyRows=p("heavyRows");
 run("awk",[calc+e+"<=7 {print $1,$2,$3}"],full,tiny);
 assert.equal(count(tiny),86);
 node("verify-u23-cheap-tails.js",[tiny],tails);assert.equal(count(tails),106);
 const [,heavyLog]=run(b["verify-u23-heavy"],[full,tails],heavyRows);
 assert.equal(heavyLog.trim(),"expensive shapes 838750 compatible tails 5468604 spellings 0");
 assert.equal(fs.statSync(heavyRows).size,0);
 const pairs=p("pairs"),hits=p("hits"),wings=p("wings");
 run("awk",["$2<=7 {print $1,$2,$3}",full],pairs);
 run("awk",["$2<=5 {print $1,$2,$3}",full],wings);
 node("verify-u23-cut-pairs.js",[pairs],hits);
 const pa=fs.readFileSync(hits,"utf8").trimEnd().split("\n");
 const pp=JSON.parse(pa.at(-1));
 assert.deepEqual(pp.pairs,[394932,394932]);
 assert.deepEqual(pp.minByLoss,[[27,21,10,8,3,2,1,0],[27,22,11,9,4,3,2,1]]);
 const cuts=JSON.parse(node("verify-u23-assembly.js",[wings,hits,"cuts"])[0]);
 assert.deepEqual(cuts,{centerCnt:12,counts:{"1:raw":4},status:{},cycleProfiles:[]});
 const two=JSON.parse(node("verify-u23-two-assembly.js",[wings,cores])[0]);
 assert.deepEqual(two,{cores:816,extensions:0,mixedRaw:0,paths:{"0:bodies":127321,"0:matches":20708,"0:physical":2034},masks:1563,status:{"impossible:ordinary components":1484,"impossible:forest":79}});
 const mixed=JSON.parse(node("verify-u23-assembly.js",[wings,cores,"mixed"])[0]);
 assert.deepEqual(mixed,{centerCnt:14432,counts:{},status:{},cycleProfiles:[]});
 const bodies=p("bodies"),lines=[];
 node("verify-u23-bodies.js",[wings,cores,"open"],bodies);
 for(const line of fs.readFileSync(bodies,"utf8").trimEnd().split("\n"))lines.push(line);
 assert.equal(lines.length,45229);
 assert(lines.every(l=>l.split(" ")[2]==="0"));
 const slices=Array.from({length:5},()=>[]);let a=0,k=0;
 for(const l of lines)if(l.split(" ")[1]==="5")slices[++a%2].push(l);else slices[2+(++k%3)].push(l);
 const todo=new Set();let matches=0,physical=0,profiles=0;
 for(let i=0;i<slices.length;i++){
  const part=p("part"),support=p("support");
  fs.writeFileSync(part,slices[i].join("\n")+"\n");
  const [,r]=run(b["verify-u23-wings"],[wings,part],support);
  const res=r.trim().split("\n");
  const mm=res.find(x=>x.startsWith("X 0 ")).split(" ");
  matches+=+mm[3];physical+=+mm[5];
  assert(res.filter(x=>x.startsWith("X ")&&!x.startsWith("X 0 ")).every(x=>+x.split(" ")[5]===0));
  profiles+=res.find(x=>x.startsWith("distinct ")).split(" ").slice(1).map(Number).reduce((x,y)=>x+y,0);
  for(const line of fs.readFileSync(support,"utf8").trimEnd().split("\n").filter(Boolean))todo.add(line.split(":").slice(0,2).join(":"));
 }
 assert.deepEqual([matches,physical,profiles,todo.size],[1079669931,333411,227084,793]);
 const ring=require("./verify-u22-ring.js");
 for(const trace of [[[-1,"4"],[1788,"0"]],[[-1,"4"],[1788,"5"],[1788,"0"]]])assert.notEqual(ring.pathFrom(trace).tail,"1234567");
 let max=0;
 for(const q of todo){
  const [k,hex]=q.split(":"),mask=BigInt("0x"+hex);
  const root=ring.labels.flatMap((_,i)=>((mask>>BigInt(i))&1n)?[i]:[]);
  const r=ring.solveMany(root,+k,10000);assert.equal(r.status,"impossible");
  max=Math.max(max,r.nodes??0);
 }
 assert.equal(max,3429);
 console.log(JSON.stringify({bodies:lines.length,matches,physical,profileChecks:profiles,exact:todo.size,maxNodes:max}));
 console.log("Excluded deficit 23 at length <= 5904.");
}finally{fs.rmSync(tmp,{recursive:true,force:true})}
