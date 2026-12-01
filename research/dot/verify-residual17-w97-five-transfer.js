
"use strict";
const ABC="0123456";
const targets={
 98:{H:32,L:122,N:12,capSum:124,shapes:17,ch:56,prefixes:201042,lastDepth:10},
 99:{H:33,L:123,N:12,capSum:124,shapes:18,ch:79,prefixes:355385,lastDepth:9}
};
const cls=p=>{const x=p.indexOf("0");return p.slice(x)+p.slice(0,x);};
const tau=p=>p.slice(1,-1)+p[0]+p.at(-1),inverse=p=>p.at(-1)+p.slice(0,-1);
const rename=(e,p)=>[...e].map(c=>p[+c]).join("");
function permutations(p,t,cb){if(!t){cb(p);return;}for(let j=0;j<t.length;j++)permutations(p+t[j],t.slice(0,j)+t.slice(j+1),cb);}
function weight(a,b){for(let j=1;j<=7;j++)if(a.slice(j)===b.slice(0,7-j))return j;}
function successors(a,w){const out=[];permutations(a.slice(w),a.slice(0,w),p=>{if(weight(a,p)!==w)throw Error("bad seam");out.push(p);});return out;}

function shapeOptions(cap,{H,L,N,capSum,shapes}){
 const d=Array.from({length:N+1},()=>Array(H+1).fill(-Infinity));d[0][0]=0;
 for(let k=1;k<=N;k++)for(let h=0;h<=H;h++)for(let b=0;b<=h;b++)d[k][h]=Math.max(d[k][h],d[k-1][h-b]+cap[b]);
 if(d[N][H]!==capSum)throw Error("wrong cap");
 const opts=[];
 for(let h=0;h<=H;h++)for(let l=cap[h];l>=Math.max(1,L-d[N-1][H-h]);l--)opts.push([h,l]);
 if(opts.length!==shapes)throw Error("wrong shape family");
 return opts;
}

function makeCatalogue(cap,options,intervals){
 const ps=[],ix=new Map();permutations("",ABC,p=>{ix.set(p,ps.length);ps.push(p);});
 const cid=ps.map(p=>ix.get(cls(p))),tw=ps.map(p=>ix.get(tau(p))),links=ps.map(p=>successors(inverse(p),3).map(q=>ix.get(q)));
 const groups=[],db=[];
 for(const [H0,L0] of options){
  const used=new Uint8Array(720),sequence=[],pre=[0],ids=[];
  function grow(first,h,r){
   const saved=sequence.length;
   for(let k=1,p=first;k<=6;k++,p=tw[p]){
    const c=cid[p];if(used[c])break;used[c]=1;sequence.push(p);
    const rest=h-(6-k),left=L0-r-1,prefix=H0-rest;
    if(rest<0||rest>5*left||left>cap[rest])continue;
    if(intervals&&pre.some((old,j)=>r+1-j>cap[prefix-old]))continue;
    if(left===0){
     const es=sequence.map(i=>ps[i]);
     ids.push(db.length);db.push({es,exit:inverse(ps[p]),canonical:new Set(es.map(cls))});
    }else{
     pre.push(prefix);
     for(const q of links[p])if(!used[cid[q]])grow(q,rest,r+1);
     pre.pop();
    }
   }
   while(sequence.length>saved)used[cid[sequence.pop()]]=0;
  }
  grow(0,H0,0);if(ids.some(i=>db[i].es.length!==6*L0-H0))throw Error("chain accounting");
  if(ids.length)groups.push({h:H0,l:L0,ids});
 }
 return {db,groups};
}


const canon=q=>[...q].sort().join("+");
const val=t=>Number(t.slice(1));
const odd=t=>t[0]==="o"?1:0;
function profiles(total,parity){
 const types=[];
 for(let d=1;d<=total;d++){types.push("e"+d);if(d>=2)types.push("o"+d);}
 const result=[],q=[];
 function rec(i,left,p){
  if(left===0){if(p===parity)result.push(q.slice());return;}
  for(let j=i;j<types.length;j++){
   const t=types[j],d=val(t);if(d>left)break;
   q.push(t);rec(j,left-d,p^odd(t));q.pop();
  }
 }
 rec(0,total,0);
 if(new Set(result.map(canon)).size!==result.length)throw Error("duplicate profile");
 return result;
}
function checkW97TrimProfiles(certified96){
 const input96=profiles(6,0).map(canon).sort(),input97=profiles(7,1);
 if(input96.length!==16||input97.length!==21)throw Error("typed profile totals");
 const closed=new Set(certified96.map(canon));
 if(closed.size!==certified96.length||[...closed].some(x=>!input96.includes(x)))throw Error("bad closure list");
 const open=input96.filter(x=>!closed.has(x)),rows=[];
 for(const q of input97){
  const outs=[];
  for(const t of new Set(q)){
   const d=val(t)-1,p=1-odd(t),r=q.slice();r.splice(r.indexOf(t),1);
   if(d<0||p&&d<2)continue;
   if(d)r.push((p?"o":"e")+d);
   const dest=canon(r);if(!input96.includes(dest))throw Error("unknown trimmed quota");
   if(!closed.has(dest))outs.push({removable:t,trimmed:dest});
  }
  rows.push({quota:canon(q),outs});
 }
 const reversed=[];
 for(const q of open){
  const v=q.split("+");
  for(const t of new Set(v)){
   const w=v.slice();w.splice(w.indexOf(t),1);
   w.push((odd(t)?"e":"o")+(val(t)+1));
   const key=canon(w);
   if(!rows.some(row=>row.quota===key))throw Error("invalid reverse quota");
   reversed.push({key,removable:(odd(t)?"e":"o")+(val(t)+1),trimmed:q});
  }
 }
 const got=rows.flatMap(row=>row.outs.map(x=>({key:row.quota,...x})));
 const normalize=x=>x.map(y=>JSON.stringify(y)).sort().join("\n");
 if(normalize(reversed)!==normalize(got))throw Error("reverse trim disagrees");
 return {closed:closed.size,open,rows,withAllowance:got};
}

function checkOddSmallFive(text){
 const c=text.trim().split(/\r?\n/).find(x=>x.startsWith("0:")).split(":")[1].trim().split(/\s+/).map(Number);
 const options=[];
 for(let d=2;d<=3;d++)for(let h=1;h<=37;h+=2){
  const r=5+2*h-d;if(r>=1&&r<=c[h])options.push([h,r]);
 }
 const x=makeCatalogue(c,options,true),y=makeCatalogue(c,options,false);
 if(JSON.stringify(x.db.map(t=>t.es))!==JSON.stringify(y.db.map(t=>t.es))||
    JSON.stringify(x.groups)!==JSON.stringify(y.groups))throw Error("catalogue disagreement");
 const a={groups:[],counts:{}};
 for(const {h,l,ids} of x.groups){
  const d=5+2*h-l;let count=0;
  for(const i of ids){
   const entries=x.db[i].es,rows=[1];
   for(let j=1;j<entries.length;j++)if(tau(entries[j-1])===entries[j])rows[rows.length-1]++;
   else{if(weight(inverse(entries[j-1]),entries[j])!==3)throw Error("bad row");rows.push(1);}
   if(rows.length!==l||rows.reduce((s,n)=>s+6-n,0)!==h)throw Error("row shapes");
   if(!rows.includes(5)||rows.length===1)count++;
  }
  const q=a.counts[d]??(a.counts[d]={chains:0,noFive:0});q.chains+=ids.length;q.noFive+=count;
  a.groups.push({h,d,chains:ids.length,kept:count});
 }
 return a;
}

if(typeof module!=="undefined"&&require.main===module){
 const fs=require("node:fs"),path=require("node:path"),crypto=require("node:crypto");
 const read=n=>JSON.parse(fs.readFileSync(path.join(__dirname,n+".json"),"utf8"));
 const raw=fs.readFileSync(process.argv[2]);
 const oid=crypto.createHash("sha1").update("blob "+raw.length).update(Buffer.from([0])).update(raw).digest("hex");
 if(oid!=="7a586e78788179679737c6ffa961eb1e7fb00abb")throw Error("pinned capD mismatch");
 const s=read("residual17-w96-single-mark"),same=(a,b)=>JSON.stringify(a)===JSON.stringify(b);
 if(!same({...s.bits,mode:""}, {...s.literal,mode:""})||s.bits.truncated||s.bits.complete||s.bits.N!==11||s.bits.H!==36||s.bits.R!==121)
  throw Error("single mark certificate");
 const certs=[...read("residual17-w96-two-odd"),...read("residual17-w96-even-two-mark"),
  ...read("residual17-w96-mixed-three-mark").scopes,
  read("residual17-w96-even-three-equal").scope,
  read("residual17-w96-even-four-mixed"),
  read("residual17-w96-even-four-balanced").scope];
 if(certs.length!==13||certs.some(x=>x.truncated||x.complete||x.depth[11]||x.N!==11||x.H!==36||x.R!==121))
  throw Error("ineligible W96 certificate");
 const closed=[["e6"],...certs.map(x=>Object.entries(x.quota).flatMap(([t,n])=>Array(n).fill(t)))];
 const got={profiles:checkW97TrimProfiles(closed),small:checkOddSmallFive(raw.toString("utf8"))};
 if(!same(got,read("residual17-w97-five-transfer")))throw Error("certificate mismatch");
 console.log(JSON.stringify(got,null,2));
}
