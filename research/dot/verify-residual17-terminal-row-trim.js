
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


function rowLengths(es){
 if(!es.length)throw Error("empty chain");
 const a=[1];
 for(let i=1;i<es.length;i++){
  if(tau(es[i-1])===es[i])a[a.length-1]++;
  else{
   if(weight(inverse(es[i-1]),es[i])!==3)throw Error("not a literal chain");
   a.push(1);
  }
 }
 if(a.some(x=>x>6))throw Error("row length overflow");
 return a;
}
function trimCaps(table,overlay){
 const raw=new Map(table.trim().split(/\r?\n/).map(l=>{
  const [s,t]=l.split(":");
  return [Number(s),t.trim().split(/\s+/).map(Number)];
 }));
 const out={};
 for(const S of [8,9,10])for(const H of [36,37]){
  const bounds=out[S+":"+H]=[];
  for(let x=0;x<=5;x++){
   const h=H-x,rowsRaw=raw.get(S)?.[h],rawV=rowsRaw===undefined?null:rowsRaw-h-5*S;
   const cap=overlay.combined[S]?.[h]??rawV;
   if(!Number.isInteger(cap)||rawV===null||cap>rawV)throw Error("bad cap provenance");
   const trimmedValue=34+x;
   bounds.push({outerHoles:x,holes:h,cap,trimmedValue,excluded:trimmedValue>cap});
  }
 }
 return out;
}
function controlsTrim(table){
 const cap=table.trim().split(/\r?\n/).find(x=>x.startsWith("0:")).split(":")[1].trim().split(/\s+/).map(Number);
 const options=[];
 for(const d of [0,1,2,3,4,5,6,7])for(let h=0;h<=10;h++){
  const r=5+2*h-d;if(r>0&&r<=cap[h])options.push([h,r]);
 }
 const cat=makeCatalogue(cap,options,true), ctl={chains:0,trimmedEnds:0,counts:Array(6).fill(0)};
 for(const {h,l,ids} of cat.groups)for(const id of ids){
  const a=cat.db[id].es,row=rowLengths(a);
  if(row.length!==l||a.length!==6*l-h||row.reduce((z,x)=>z+6-x,0)!==h)throw Error("row accounting");
  ctl.chains++;
  if(l===1)continue;
  for(const side of [0,1]){
   const len=side?row.at(-1):row[0],x=6-len,trimmed=side?a.slice(0,-len):a.slice(len);
   const shapes=rowLengths(trimmed);
   if(shapes.length!==l-1||trimmed.length!==6*(l-1)-(h-x)||
     5+2*(h-x)-(l-1)!==5+2*h-l+1-2*x||
     new Set(trimmed.map(cls)).size!==trimmed.length)throw Error("trim failed");
   ctl.trimmedEnds++;ctl.counts[x]++;
  }
 }
 return ctl;
}

if(typeof module!=="undefined"){
 module.exports={rowLengths,trimCaps,controlsTrim};
 if(require.main===module){
  const fs=require("node:fs"),crypto=require("node:crypto"),path=require("node:path");
  const blob=fs.readFileSync(process.argv[2]),overlayBlob=fs.readFileSync(path.join(__dirname,"defect17-sequence-cap-overlay.json"));
  const hash=b=>crypto.createHash("sha1").update("blob "+b.length).update(Buffer.from([0])).update(b).digest("hex");
  if(hash(blob)!=="7a586e78788179679737c6ffa961eb1e7fb00abb"||
     hash(overlayBlob)!=="5f762859d927b38abf37bce60ad3496db5334872")throw Error("pinned input hash mismatch");
  const cap=blob.toString("utf8"),overlay=JSON.parse(overlayBlob.toString("utf8"));
  const got={bounds:trimCaps(cap,overlay),controls:controlsTrim(cap)};
  const expected=JSON.parse(fs.readFileSync(path.join(__dirname,"residual17-terminal-row-trim.json"),"utf8"));
  if(JSON.stringify(got)!==JSON.stringify(expected))throw Error("certificate mismatch");
  console.log(JSON.stringify(got,null,2));
 }
}
