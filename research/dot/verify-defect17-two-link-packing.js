"use strict";

function twoLinkCatalogues(D,P,near){
 const cap=Object.fromEntries(D.trim().split(/\r?\n/).map(s=>{const i=s.indexOf(":");return [s.slice(0,i),s.slice(i+1).trim().split(/\s+/).map(Number)]}));
 const row=(s,h)=>Math.min(cap[s]?.[h]??-Infinity,P[s]?.[h]??Infinity,h+6*s<=96?h+5*s+39:Infinity);
 const memo=new Map(),cls=w=>w.slice(w.indexOf("0"))+w.slice(0,w.indexOf("0"));
 function perms(p,s,f){if(!s){f(p);return;}for(let j=0;j<s.length;j++)perms(p+s[j],s.slice(0,j)+s.slice(j+1),f);}
 const rename=(w,p)=>[...w].map(c=>p[+c]).join("");
 function build(s,h,r){
  const k=[s,h,r].join("/");if(memo.has(k))return memo.get(k); const out=[];memo.set(k,out);
  if(r<1||r>row(s,h))return out;
  if(!s){for(const t of near.makeCatalogue(cap[0],[[h,r]],true).db)out.push({classes:t.es.map(cls),exit:t.exit});return out;}
  for(let a=0;a<=h;a++)for(let l=Math.max(1,r-row(0,h-a));l<r&&l<=row(s-1,a);l++){
   const left=build(s-1,a,l),right=build(0,h-a,r-l);
   if(!right.length)continue;
   for(const L of left){
    const old=new Set(L.classes);
    perms(L.exit.slice(4),L.exit.slice(0,4),p=>{
     for(const Q of right){const add=Q.classes.map(w=>cls(rename(w,p)));if(add.some(c=>old.has(c)))continue;
      const classes=L.classes.concat(add);
      if(classes.length!==6*r-h||new Set(classes).size!==classes.length)throw Error("class accounting");
      out.push({classes,exit:rename(Q.exit,p)});
     }
    });
   }
  }
  return out;
 }
 function at(s,h,exact){
  const R=exact??row(s,h),raw=build(s,h,R),fp=new Map();
  for(const a of raw){const q=a.classes.slice().sort();fp.set(q.join(","),q);}
  return {R,raw:raw.length,rows:[...fp.values()]};
 }
 return {at,capAt:row};
}

function verifyTwoLinkPacking(D,P,near){
 const scene=twoLinkCatalogues(D,P,near);
 const ts=Array.from({length:22},(_,h)=>scene.at(2,h));
 const counts=ts.map(({R,raw,rows})=>[R,rows.length,raw]),scope=ts.flatMap((v,h)=>h>=4&&v.rows.length<=30?[h]:[]);
 if(String(scope)!=="4,6,8,10,11,12,13,14,16,17,18,20,21")throw Error("two-link selection");
 const zs=[...Array.from({length:29},(_,i)=>i+4),34,35,36].map(h=>[h,scene.at(0,h)]);
 const os=Array.from({length:25},(_,i)=>i+4).map(h=>[h,scene.at(1,h)]).filter(([,z])=>z.rows.length<=30);
 if(os.length!==21)throw Error("one-link selection "+os.length);
 const classes=[],perms=[],idx=new Map();
 function permutations(p,s,f){if(!s){f(p);return;}for(let j=0;j<s.length;j++)permutations(p+s[j],s.slice(0,j)+s.slice(j+1),f);}
 permutations("0","123456",p=>{idx.set(p,classes.length);classes.push(p);});permutations("","0123456",p=>perms.push(p));
 const cls=w=>w.slice(w.indexOf("0"))+w.slice(0,w.indexOf("0"));
 const rename=(w,p)=>p[+w[0]]+p[+w[1]]+p[+w[2]]+p[+w[3]]+p[+w[4]]+p[+w[5]]+p[+w[6]];
 const maps=new Uint16Array(5040*720),off=Uint32Array.from(perms,(_,i)=>720*i),live=new Uint32Array(5040),mark=new Uint8Array(720);
 for(let t=0;t<5040;t++)for(let i=0;i<720;i++)maps[off[t]+i]=idx.get(cls(rename(classes[i],perms[t])));
 const cache=new Map(),encoded=c=>{
  if(!cache.has(c))cache.set(c,c.rows.map(xs=>Uint16Array.from(xs,w=>idx.get(w))));
  return cache.get(c);
 };
 function direct(row){for(const p of off){let i=0;while(i<row.length&&!mark[maps[p+row[i]]])i++;if(i===row.length)return true;}return false;}
 function filter(row){live.set(off);let n=live.length;for(const i of row){let m=0;for(let j=0;j<n;j++){const p=live[j];if(!mark[maps[p+i]])live[m++]=p;}n=m;if(!n)return false;}return true;}
 const neg=[],tested=[0,0,0],negative=[0,0,0];let footprintPairs=0;
 function test(a,s,b,z){
  const u=ts[a];if(!u.rows.length||!z.rows.length)throw Error("empty selected catalogue");
  if(u.rows.length*z.rows.length>180||6*(u.R+z.R)-a-b>720)return;tested[s]++;
  let A=encoded(u),B=encoded(z);if(A.length>B.length)[A,B]=[B,A];
  for(const x of A){for(const i of x)mark[i]=1;for(const y of B)if(direct(y)){for(const i of x)mark[i]=0;return;}for(const i of x)mark[i]=0;}
  for(const x of A){for(const i of x)mark[i]=1;for(const y of B){footprintPairs++;if(filter(y))throw Error("negative disagreement");}for(const i of x)mark[i]=0;}
  neg.push([a,s,b]);negative[s]++;
 }
 for(const a of scope){for(const [b,v]of zs)test(a,0,b,v);for(const [b,v]of os)test(a,1,b,v);for(const b of scope)if(b>=a)test(a,2,b,ts[b]);}
 let hash=2166136261;for(const c of neg.map(([a,s,b])=>"2:"+a+"+"+s+":"+b).sort().join("\n"))hash=Math.imul(hash^c.charCodeAt(0),16777619);
 const digest=(hash>>>0).toString(16).padStart(8,"0");
 if(String(tested)!=="347,205,70"||String(negative)!=="198,131,48"||footprintPairs!==19533||digest!=="7610f80a")throw Error(JSON.stringify({tested,negative,footprintPairs,digest}));
 return {neg,tested,negative,footprintPairs,digest,counts,R:ts.map(x=>x.R)};
}

if(require.main===module){
 const screen=require("./screen-defect17-complements.js"),sat=require("./verify-residual17-max-link-kernels.js"),base=require("./verify-residual17-near-max-kernel.js"),overlay=require("./verify-defect17-sequence-cap-overlay.js"),one=require("./verify-defect17-one-link-packing.js");
 const [dPath,rPath,mode]=process.argv.slice(2);
 if(!dPath||!rPath||mode!==undefined&&mode!=="rules-only")throw Error("usage: node verify-defect17-two-link-packing.js capD.txt capD_r.txt [rules-only]");
 const D=screen.read(dPath,"7a586e78788179679737c6ffa961eb1e7fb00abb"),RX=screen.read(rPath,"11a13730ed6624e7c5708348976bcbb304bada02");
 const cls=w=>w.slice(w.indexOf("0"))+w.slice(0,w.indexOf("0"));
 const rename=(w,p)=>[...w].map(c=>p[+c]).join("");
 function permutations(p,t,cb){if(!t){cb(p);return;}for(let i=0;i<t.length;i++)permutations(p+t[i],t.slice(0,i)+t.slice(i+1),cb);}
 function successors(a,w){const out=[];permutations(a.slice(w),a.slice(0,w),p=>out.push(p));return out;}
 const near={...base,cls,rename,permutations,successors},scope=one.makeRows(D,RX,screen,near,sat,overlay);
 const test=verifyTwoLinkPacking(D,scope.P,near);
 const expect="15/1/4 15/4/16 19/5/12 19/29/68 23/9/18 23/83/152 27/12/17 27/95/137 31/13/16 31/80/104 35/7/7 35/27/27 39/1/1 39/6/6 42/4/4 42/44/50 45/28/34 46/4/4 49/4/4 49/85/100 52/26/28 53/8/8";
 if(test.counts.map(x=>x.join("/")).join(" ")!==expect)throw Error("capped catalogue mismatch");
 console.log(JSON.stringify({tested:test.tested,negative:test.negative,checkedFootprints:test.footprintPairs,digest:test.digest}));
 if(mode!=="rules-only"){
  const first=one.verifyOneLinkPacking(D,scope.P,near);
  console.log(JSON.stringify(one.verifyTwoLinkCensus(scope,first,test,screen)));
 }
}
module.exports={verifyTwoLinkPacking,twoLinkCatalogues};
