"use strict";
function verifyW9197Coverage(read,plan) {
 const types=Array.from({length:7},(_,i)=>["e"+(i+1),i+1,0]).concat(Array.from({length:6},(_,i)=>["o"+(i+2),i+2,1]));
 const wanted=new Set(),ord=q=>[...q].sort().join("+");
 function generate(i,d,p,q){
  if(!d){if(p%2)wanted.add(ord(q));return;} if(i===types.length)return;
  const [t,w,v]=types[i];for(let n=0;n*w<=d;n++)generate(i+1,d-n*w,p+n*v,q.concat(Array(n).fill(t)));
 }
 generate(0,7,0,[]);
 if(wanted.size!==21||plan.length!==21)throw Error("wrong profile total");
 const fromObject=q=>ord(Object.entries(q).flatMap(([t,n])=>Array(n).fill(t)));
 const canon=q=>ord(q.split("+").flatMap(part=>{const [t,n]=part.split("^");return Array(Number(n??1)).fill(t);}));
 const cache=new Map();const coverage=[];
 for(const [profile,slug] of plan){
  if(!wanted.delete(canon(profile)))throw Error("missing or duplicate "+profile);
  if(!cache.has(slug)) cache.set(slug,read("residual17-w97-"+slug));
  const cert=cache.get(slug);
  const fail=()=>{throw Error("invalid or nonempty "+slug+" "+profile);};
  let mode;
  if(slug==="single-mark"){
   if(profile!=="o7")fail();
   for(const m of [cert.bits,cert.literal]){
    if(m.H!==37||m.N!==11||m.R!==122||m.truncated!==false||m.complete!==0||m.byPosition.length!==11||
       m.byPosition.some((a,i)=>a.pos!==i||a.partial!==false||a.complete!==0||a.depth.length!==12||
        a.depth[11]!==0||(i<10&&a.depth[10]!==0)))fail();
   }
   if(JSON.stringify(cert.bits.byPosition)!==JSON.stringify(cert.literal.byPosition))fail();
   mode="single-mark padding";
  }else if(["three-odd","low-odd2","o211111"].includes(slug)){
   const c=(Array.isArray(cert)?cert:[cert]).find(a=>fromObject(a.quota)===canon(profile));
   if(!c||c.H!==37||c.N!==11||c.R!==122||c.truncated!==false||c.complete!==0||c.depth.length!==12||c.depthAfterAll.length!==12||c.depthAfterAll[10]!==0||c.depth[11]!==0)fail();
   mode="resource padding";
  }else{
   const c=slug==="o2311"?cert.scope:cert;
   if(!c||fromObject(c.quota)!==canon(profile)||c.H!==37||c.truncated!==false||
      JSON.stringify(c.results.map(x=>[x.retainedWeight,x.size,x.rows,x.complete,x.depth[x.size]]))!==JSON.stringify([[91,10,117,0,0],[97,11,122,0,0]]))fail();
   mode="dual target";
  }
  coverage.push({profile,report:"residual17-w97-"+slug+".md",mode});
 }
 if(wanted.size)throw Error("missing profiles");
 return {holes:37,value:35,targets:[{weight:91,links:9,rows:117},{weight:97,links:10,rows:122}],coverage};
}
function verifyW97Descent(text,overlay){
 const row=text.trim().split(/\r?\n/).find(l=>l.startsWith("10:")).split(":")[1].trim().split(/\s+/).map(Number);
 const caps=Array.from({length:5},(_,i)=>{const x=i+1,h=37-x;return x===1?34:Math.min(row[h]-h-50,overlay.combined[10]?.[h]??Infinity);});
 if(caps.some((c,i)=>!Number.isInteger(c)||c>=35+i))throw Error("nonfull terminal row has not been excluded");
 const d=[];for(let v=36;v<=42;v++){const shortfall=42-v;if(shortfall>=8)throw Error("two single-row ends not excluded");d.push(v);}
 return {weight:97,links:10,holes:37,maxValue:34,caps,descendsFrom:d};
}

const fs=require("node:fs"),path=require("node:path"),crypto=require("node:crypto");
const read=n=>JSON.parse(fs.readFileSync(path.join(__dirname,n+".json"),"utf8"));
const cap=fs.readFileSync(process.argv[2]),o=fs.readFileSync(path.join(__dirname,"defect17-sequence-cap-overlay.json"));
const id=b=>crypto.createHash("sha1").update("blob "+b.length).update(Buffer.from([0])).update(b).digest("hex");
if(id(cap)!=="7a586e78788179679737c6ffa961eb1e7fb00abb"||id(o)!=="5f762859d927b38abf37bce60ad3496db5334872")throw Error("pinned cap inputs differ");
const plan=[["o7","single-mark"],["o2^3+e1","three-odd"],["o2^2+o3","three-odd"],["o2+e1^5","o211111"],["o2+e2+e1^3","low-odd2"],["o2+e2^2+e1","low-odd2"],["o2+e3+e1^2","o2311"],["o2+e3+e2","o232"],["o2+e4+e1","o241"],["o2+e5","o25"],["o3+e1^4","o31111"],["o3+e2+e1^2","o3211"],["o3+e2^2","o322"],["o3+e3+e1","o331"],["o3+e4","o34"],["o4+e1^3","o4111"],["o4+e2+e1","o421"],["o4+e3","o43"],["o5+e1^2","o511"],["o5+e2","o52"],["o6+e1","o61"]];
const q={...verifyW9197Coverage(read,plan),descent:verifyW97Descent(cap.toString("utf8"),JSON.parse(o.toString("utf8")))};
if(JSON.stringify(q)!==JSON.stringify(read("residual17-w91-w97-complete")))throw Error("ledger mismatch");
console.log(JSON.stringify({profiles:q.coverage.length,targets:q.targets,descent:q.descent}));
