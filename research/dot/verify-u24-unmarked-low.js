"use strict";
const fs=require("node:fs"),os=require("node:os"),path=require("node:path"),assert=require("node:assert/strict");
const {spawnSync}=require("node:child_process");
const {labels,rings,rotors,pathFrom}=require("./verify-u22-ring.js");
const temp=fs.mkdtempSync(path.join(os.tmpdir(),"haruhi-u24-low-"));
const p=x=>path.join(temp,x);
function run(cmd,args=[]){
 const r=spawnSync(cmd,args.map(String),{encoding:"utf8",maxBuffer:16*1024*1024});
 if(r.error||r.status!==0)throw Error(r.error||r.stderr||r.stdout||String(r.status));
 return r;
}
const build=(file,out)=>run(process.env.CXX||"g++",["-std=c++20","-O3",path.join(__dirname,file+".cpp"),"-o",p(out)]);
const entries=s=>s.trim().split("\n").filter(Boolean);
const mask=a=>a.reduce((b,i)=>b|(1n<<BigInt(i)),0n).toString(16);
try{
 build("verify-u22-shapes","shapes");
 build("verify-u23-ticket","ticket");
 build("verify-u22-cover","cover");
 const {stdout,stderr}=run(p("shapes"),[24,4]);
 assert.match(stderr,/maxima 4 4 8 8 12 12 15 15 19 19 23 23 26 26 30 30 33 33 35 37 39 40 42 43 45/);
 const catalogue=entries(stdout).map(x=>x.split(" "));
 assert(catalogue.every(([u,m])=>+m>=2*(+u%2)));
 assert.deepEqual(catalogue.filter(([, , ,c])=>c==="1").map(x=>x.slice(0,3)),[["0","0","55555"]]);
 const control=new Set();
 // The reused cover and solver require the complete 2,604-entry
 // catalogue including the inactive third cycle species.
 const p6=s=>s.slice(2,6)+s[1]+s[0]+s[6];
 function* perms(s,p=""){if(!s){yield p;return}for(let i=0;i<s.length;i++)yield* perms(s.slice(0,i)+s.slice(i+1),p+s[i])}
 for(const s of perms("1234567")){
  const r=pathFrom([[-1,"3555355535553555"]],s);
  assert.equal(p6(r.tail),s);assert.equal(r.ids.length,88);
  control.add(mask(r.ids));
 }
 const items=[...rings.map(a=>"0 "+mask(a)),...rotors.map(a=>"1 "+mask(a)),...[...control].map(h=>"2 "+h)];
 assert.equal(items.length,2604);fs.writeFileSync(p("masks"),items.join("\n")+"\n");
 const limit=Number(process.env.HARUHI_JOBS||4);assert(Number.isInteger(limit)&&limit>=1&&limit<=12);
 const lows=[],highs=[];
 for(let k=0;k<=4;k++){
  const m=4-k, rows=catalogue.filter(([u,l])=>+l<=m&&(+u%2===0||+l<=m-2));
  fs.writeFileSync(p("in"),rows.map(a=>a.slice(0,3).join(" ")).join("\n")+"\n");
  run(p("ticket"),[p("in"),24,m,90-7*k,0,0,0,0,limit,p("shard"),3]);
  const z=run("sort",["-u",...Array.from({length:limit},(_,i)=>p("shard")+"."+i)]).stdout;
  for(const [K,C,target] of [[k,90,lows],[k+5,96,highs]]){
   const a=entries(z).map(x=>x.split(":")).filter(([, ,d])=>C-6*+d-7*K>=0);
   fs.writeFileSync(p("profiles"),a.map(([f,_,d,h])=>[f,K,d,h].join(":")).join("\n")+"\n");
   const c=run(p("cover"),[p("masks"),p("profiles"),C,0]);
   assert.equal(c.stdout,"");
   target.push(a.length);
  }
 }
 assert.deepEqual(lows,[614,60,5,0,0]);
 assert.deepEqual(highs,[603,60,5,0,0]);
 console.log(JSON.stringify({R857:lows,R858WithAtLeastFiveRotors:highs}));
 console.log("Excluded unmarked deficit 24 at length <= 5903 and the pure ring/rotor branch with 5+ rotors at 5904.");
}finally{fs.rmSync(temp,{recursive:true,force:true})}
