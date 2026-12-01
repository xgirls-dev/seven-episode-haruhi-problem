"use strict";
const alphabet="1234567";
function perms(s){
  if(!s.length)return [""];
  return [...s].flatMap((c,i)=>perms(s.slice(0,i)+s.slice(i+1)).map(w=>c+w));
}
function canon(s){const p=s.indexOf([...s].sort()[0]);return s.slice(p)+s.slice(0,p);}
const classes=perms(alphabet.slice(1)).map(w=>"1"+w), ids=new Map(classes.map((w,i)=>[w,i])), state=new Map();
for(const [i,w] of classes.entries())for(let j=0;j<7;j++)state.set((w.slice(j)+w.slice(0,j)).slice(0,6),i);
const lines=[];
for(const a of alphabet){
  const s=alphabet.replace(a,"");
  for(const p of perms(s.slice(1))){
    const q=s[0]+p;
    lines.push(Array.from({length:6},(_,i)=>ids.get(canon(q.slice(0,i+1)+a+q.slice(i+1)))));
  }
}
function pattern(w){const a=[...new Set(w)];return [...w].map(c=>a.indexOf(c)).join("");}
function rename(w,map){let t="";for(const x of w)t+=map[x];return t;}
function spell(w, closed){
  const s=closed?w+w.slice(0,5):w,seen=new Set(),covered=new Set(),hubs=[];
  for(let i=0;i<=s.length-6;i++){
    const q=s.slice(i,i+6);if(seen.has(q))return null;seen.add(q);
    if(state.has(q))covered.add(state.get(q));else hubs.push(q);
  }
  if(!closed&&(!state.has(w.slice(0,6))||!state.has(w.slice(-6))))return null;
  return {w,covered,hubs,score:closed?6*covered.size-5*w.length:6*(covered.size-1)-5*(w.length-6)};
}
function parseInputs(data){
  const paths=new Map(),hist={};
  for(const [file,src] of Object.entries(data)){
    if(!file.endsWith(".txt"))continue;
    hist[file]={};
    for(let w of src.split("\n")){
      w=w.replace(/^\ufeff/,"").replace(/\r$/,"");
      if(w.length<6||w.length>864||/[^1-7]/.test(w))continue;
      const first=w.slice(0,6);
      if(!state.has(first)||!state.has(w.slice(-6)))continue;
      const a=[...new Set(first+alphabet)],map={};
      a.forEach((x,i)=>map[x]=alphabet[i]);w=rename(w,map);
      const p=spell(w,false);if(!p)continue;
      hist[file][p.score]=(hist[file][p.score]??0)+1;
      const key=w.length+":"+[...p.covered].sort((a,b)=>a-b).join(",")+":"+[...p.hubs].sort().join(",");
      if(!paths.has(key))paths.set(key,p);
    }
  }
  const cycles=[], byHub=new Map();let lowHist={};
  for(const line of data["short-cycles.jsonl"].trim().split("\n")){
    const row=JSON.parse(line);
    for(const [w,v] of Object.entries(row.cycles)){
      if(v<1||v>3)continue;
      const c=spell(w,true);
      if(!c||c.score!==v||w.length!==row.period)throw Error("invalid short donor");
      let index=cycles.length;cycles.push(c);lowHist[v]=(lowHist[v]??0)+1;
      for(const h of c.hubs){
        const key=v+":"+pattern(h);if(!byHub.has(key))byHub.set(key,[]);
        byHub.get(key).push({h,index});
      }
    }
  }
  return {paths:[...paths.values()],cycles,byHub,hist,lowHist};
}

function smallHigh(data){
 const {paths,cycles}=parseInputs(data), p29=paths.filter(p=>p.score===29),p31=paths.filter(p=>p.score===31);
 if(p29.length!==37||p31.length!==1)throw Error("path profile changed");
 const ps=perms(alphabet), maps=ps.map(w=>Object.fromEntries([...alphabet].map((x,i)=>[x,w[i]])));
 const P=new Uint16Array(5040*720);
 for(const [i,map] of maps.entries())for(const [j,c] of classes.entries())P[720*i+j]=ids.get(canon(rename(c,map)));
 const report={path29:{paths:37,attempted:0,placements:{},overlapOK:0,sharedDonorHub:0},
               path31:{paths:1,attempted:0,placements:{}},directAudit:0};
 for(const p of [...p29,...p31]){
  const bit=new Uint8Array(720),H=new Set(p.hubs),bank=[];
  for(const c of p.covered)bit[c]=1;
  const stats=p.score===29?report.path29:report.path31;
  for(const d of cycles){
   if(p.score===29&&d.score!==3)continue;
   const max=p.score===31&&d.score===3?2:1,C=[...d.covered];
   for(let j=0;j<5040;j++){
    stats.attempted++;
    const off=720*j;let overlaps=0;
    for(const i of C){overlaps+=bit[P[off+i]];if(overlaps>max)break;}
    if(overlaps>max)continue;
    const w=rename(d.w,maps[j]), q=spell(w,true);
    if(!q||q.score!==d.score||q.covered.size!==C.length||C.some(i=>!q.covered.has(P[off+i]))||
       [...q.covered].filter(i=>bit[i]).length!==overlaps)throw Error("direct spelling mismatch");
    const hit=q.hubs.some(x=>H.has(x));
    const style=d.score+":"+overlaps+":"+Number(hit);
    stats.placements[style]=(stats.placements[style]??0)+1;report.directAudit++;
    bank.push({r:overlaps,hit,A:q.covered,hubs:new Set(q.hubs)});
   }
  }
  if(p.score===31){
   if(bank.length)throw Error("unexpected eligible high-path placement");
   continue;
  }
  if(bank.some(c=>c.hit))throw Error("unexpected path-hub match");
  for(let i=0;i<bank.length;i++)for(let j=i;j<bank.length;j++){
   const a=bank[i],b=bank[j];
   let r=a.r+b.r;if(r>1)continue;
   for(const c of a.A)if(!bit[c]&&b.A.has(c))r++;
   if(r>1)continue;
   stats.overlapOK++;
   if([...a.hubs].some(h=>b.hubs.has(h)))stats.sharedDonorHub++;
  }
 }
 if(report.path29.sharedDonorHub)throw Error("unclosed pair");
 return report;
}

if(typeof module!=="undefined"){
  module.exports={smallHigh};
  if(require.main===module){
    const fs=require("node:fs"),path=require("node:path"),crypto=require("node:crypto");
    const manifest=JSON.parse(fs.readFileSync(path.join(__dirname,"long-cycle-join-inputs.json"),"utf8"));
    const data={},root=process.argv[2]??path.resolve(__dirname,"../..");
    for(const [key,m] of Object.entries(manifest)){
      if(key==="long-cycles.jsonl")continue;
      const b=fs.readFileSync(path.join(root,m.path));
      const sha=crypto.createHash("sha256").update(b).digest("hex");
      const git=crypto.createHash("sha1").update("blob "+b.length).update(Buffer.from([0])).update(b).digest("hex");
      if(sha!==m.sha256||git!==m.sha)throw Error("input changed: "+m.path);
      data[key]=b.toString("utf8");
    }
    const got=smallHigh(data);
    const expected=JSON.parse(fs.readFileSync(path.join(__dirname,"two-low-short-high-paths.json"),"utf8"));
    if(JSON.stringify(got)!==JSON.stringify(expected))throw Error("certificate mismatch");
    console.log(JSON.stringify(got,null,2));
  }
}
