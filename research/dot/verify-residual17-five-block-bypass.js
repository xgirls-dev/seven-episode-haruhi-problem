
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


function checkFiveBypass(table,overlay){
 const reverse=w=>[...w].reverse().join(""),J=p=>reverse(inverse(p));
 const out={entries:0,precedingWeight3:0,precedingWeight4:0,chains:0,deletedRows:0,chainsChanged:0,caps:{}};
 permutations("",ABC,q=>{
  let last=q;for(let j=0;j<4;j++)last=tau(last);
  const following=successors(inverse(last),3);
  if(following.length!==6||following.some(u=>u.slice(0,4)!==q.slice(0,4)))throw Error("five-block prefix restoration");
  if(tau(J(tau(q)))!==J(q)||inverse(J(q))!==reverse(q)||J(J(q))!==q)throw Error("reflection");
  out.entries++;
  for(const w of [3,4]){
   const t=7-w;
   permutations("",q.slice(t),pre=>{
    const p=pre+q.slice(0,t);if(weight(p,q)!==w)throw Error("preceding seam");
    for(const u of following){
     if(weight(p,u)!==w)throw Error("bypass changes seam");
     out["precedingWeight"+w]++;
    }
   });
  }
 });
 const parse=table.trim().split(/\r?\n/).map(x=>{const [s,r]=x.split(":");return [Number(s),r.trim().split(/\s+/).map(Number)];});
 const raw=new Map(parse),c0=raw.get(0),opts=[];
 for(let d=0;d<=7;d++)for(let h=0;h<=10;h++){
  const rows=5+2*h-d;if(rows>0&&rows<=c0[h])opts.push([h,rows]);
 }
 const cat=makeCatalogue(c0,opts,true);
 for(const g of cat.groups)for(const i of g.ids){
  const entries=cat.db[i].es,rows=[[entries[0]]];
  for(let j=1;j<entries.length;j++)if(tau(entries[j-1])===entries[j])rows.at(-1).push(entries[j]);else rows.push([entries[j]]);
  if(rows.length!==g.l||6*g.l-entries.length!==g.h||rows.some(r=>r.length>6))throw Error("row decomposition");
  const credit=rows.filter(r=>r.length===5).length-Number(rows.every(r=>r.length===5));
  const keep=rows.filter(r=>r.length!==5);if(!keep.length)keep.push(rows[0]);
  if(keep.length!==g.l-credit||6*keep.length-keep.flat().length!==g.h-credit||
     new Set(keep.flat().map(cls)).size!==keep.flat().length)throw Error("five-block trimmed accounting");
  for(let j=1;j<keep.length;j++)if(weight(inverse(keep[j-1].at(-1)),keep[j][0])!==3)throw Error("trimmed row seam");
  out.chains++;out.deletedRows+=credit;out.chainsChanged+=Number(credit>0);
 }
 for(const s of [8,9,10])for(const H of [36,37]){
  const checked=[];
  for(let m=1;m<=H;m++){
   const h=H-m,rRaw=raw.get(s)?.[h];if(rRaw===undefined)break;
   const v=overlay.combined[s]?.[h]??(rRaw-h-5*s);
   if(v>rRaw-h-5*s)throw Error("overlay exceeds raw");
   checked.push(v);if(v<35)break;
  }
  if(checked.at(-1)>=35)throw Error("no threshold");
  out.caps[s+":"+H]={firstForbidden:checked.length,checked};
 }
 return out;
}

if(typeof module!=="undefined"){
 module.exports={checkFiveBypass};
 if(require.main===module){
  const fs=require("node:fs"),crypto=require("node:crypto"),path=require("node:path");
  const cap=fs.readFileSync(process.argv[2]),overlay=fs.readFileSync(path.join(__dirname,"defect17-sequence-cap-overlay.json"));
  const id=b=>crypto.createHash("sha1").update("blob "+b.length).update(Buffer.from([0])).update(b).digest("hex");
  if(id(cap)!=="7a586e78788179679737c6ffa961eb1e7fb00abb"||id(overlay)!=="5f762859d927b38abf37bce60ad3496db5334872")throw Error("pinned input mismatch");
  const r=checkFiveBypass(cap.toString("utf8"),JSON.parse(overlay.toString("utf8")));
  const e=JSON.parse(fs.readFileSync(path.join(__dirname,"residual17-five-block-bypass.json"),"utf8"));
  if(JSON.stringify(r)!==JSON.stringify(e))throw Error("certificate mismatch");
  console.log(JSON.stringify(r,null,2));
 }
}
