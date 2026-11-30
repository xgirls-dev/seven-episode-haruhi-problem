"use strict";
const plan={"support":[8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,34,35,36],"counts":[3,12,2,6,5,22,3,8,3,24,14,4,6,14,6,26,14,54,2,6,32,12,4,8,12,2,4,4],"pairs":[[19,18],[20,12],[20,14],[20,15],[20,16],[20,17],[20,18],[20,19],[20,20],[21,16],[21,17],[21,18],[21,19],[21,20],[21,21],[22,14],[22,15],[22,16],[22,17],[22,18],[22,19],[22,20],[22,21],[22,22],[23,14],[23,16],[23,18],[23,19],[23,20],[23,21],[23,22],[23,23],[24,14],[24,15],[24,16],[24,17],[24,18],[24,19],[24,20],[24,21],[24,22],[24,23],[24,24],[25,14],[25,16],[25,18],[25,19],[25,20],[25,21],[25,22],[25,23],[25,24],[25,25],[26,8],[26,9],[26,10],[26,11],[26,12],[26,13],[26,14],[26,15],[26,16],[26,17],[26,18],[26,19],[26,20],[26,21],[26,22],[26,23],[26,24],[26,25],[26,26],[27,8],[27,10],[27,12],[27,14],[27,16],[27,17],[27,18],[27,19],[27,20],[27,21],[27,22],[27,23],[27,24],[27,25],[27,26],[27,27],[28,14],[28,15],[28,16],[28,17],[28,18],[28,19],[28,20],[28,21],[28,22],[28,23],[28,24],[28,25],[28,26],[28,27],[28,28],[29,8],[29,10],[29,11],[29,12],[29,13],[29,14],[29,15],[29,16],[29,17],[29,18],[29,19],[29,20],[29,21],[29,22],[29,23],[29,24],[29,25],[29,26],[29,27],[29,28],[29,29],[30,8],[30,10],[30,12],[30,13],[30,14],[30,15],[30,16],[30,17],[30,18],[30,19],[30,20],[30,21],[30,22],[30,23],[30,24],[30,25],[30,26],[30,27],[30,28],[30,29],[30,30],[31,10],[31,11],[31,12],[31,13],[31,14],[31,15],[31,16],[31,17],[31,18],[31,19],[31,20],[31,21],[31,22],[31,23],[31,24],[31,25],[31,26],[31,27],[31,28],[31,29],[31,30],[31,31],[32,8],[32,9],[32,10],[32,11],[32,12],[32,13],[32,14],[32,15],[32,16],[32,17],[32,18],[32,19],[32,20],[32,21],[32,22],[32,23],[32,24],[32,25],[32,26],[32,27],[32,28],[32,29],[32,30],[32,31],[32,32],[34,8],[34,9],[34,10],[34,11],[34,12],[34,13],[34,14],[34,15],[34,16],[34,17],[34,18],[34,19],[34,20],[34,21],[34,22],[34,23],[34,24],[34,25],[34,26],[34,27],[34,28],[34,29],[34,30],[34,31],[34,32],[34,34],[35,8],[35,10],[35,11],[35,12],[35,13],[35,14],[35,15],[35,16],[35,17],[35,18],[35,19],[35,20],[35,21],[35,22],[35,23],[35,24],[35,25],[35,26],[35,27],[35,28],[35,29],[35,30],[35,31],[35,32],[35,34],[35,35],[36,8],[36,9],[36,10],[36,11],[36,12],[36,13],[36,14],[36,15],[36,16],[36,17],[36,18],[36,19],[36,20],[36,21],[36,22],[36,23],[36,24],[36,25],[36,26],[36,27],[36,28],[36,29],[36,30],[36,31],[36,32],[36,34],[36,35],[36,36]],"triples":[[24,12,8],[24,12,10],[24,12,12],[24,10,8],[24,10,10],[24,8,8],[22,12,8],[22,12,10],[22,12,12],[22,10,8],[22,10,10],[22,8,8],[20,10,8],[20,10,10],[19,19,8],[19,19,10],[19,19,12],[19,19,14],[19,19,16],[19,19,19],[19,16,8],[19,16,10],[19,16,12],[19,16,14],[19,16,16],[19,14,8],[19,14,10],[19,14,12],[19,14,14],[19,12,8],[19,12,10],[19,12,12],[19,10,8],[19,10,10],[19,8,8],[18,18,8],[18,18,10],[18,18,12],[18,18,14],[18,18,16],[18,18,18],[18,16,8],[18,16,10],[18,16,12],[18,16,14],[18,16,16],[18,14,8],[18,14,10],[18,14,12],[18,14,14],[18,12,12]]};
function verifyWidePacking(D,near,plan,{checkPairs=true,checkTriples=true}={}){
 const {support,counts,pairs,triples}=plan,repr=x=>JSON.stringify(x);
 if(pairs.length!==272||triples.length!==51||support.length!==28)throw Error("manifest sizes");
 const cap=D.split(/\r?\n/).find(s=>s.startsWith("0:")).split(":")[1].trim().split(/\s+/).map(Number),opts=support.map(h=>[h,cap[h]]);
 const A=near.makeCatalogue(cap,opts,true),B=near.makeCatalogue(cap,opts,false);
 if(repr(A.db.map(g=>g.es))!==repr(B.db.map(g=>g.es))||repr(A.groups)!==repr(B.groups)||repr(A.groups.map(g=>[g.h,g.ids.length]))!==repr(support.map((h,i)=>[h,counts[i]])))throw Error("literal catalogue");
 const cls=[],perms=[],id=new Map();
 near.permutations("0","123456",p=>{id.set(p,cls.length);cls.push(p);});near.permutations("","0123456",p=>perms.push(p));
 const maps=new Uint16Array(720*5040);
 for(let p=0;p<5040;p++)for(let c=0;c<720;c++){
  let q="";const w=cls[c],z=perms[p];for(let k=0;k<7;k++)q+=z[+w[k]];
  maps[p*720+c]=id.get(near.cls(q));
 }
 const cat=x=>new Map(x.groups.map(g=>[g.h,g.ids.map(i=>Uint16Array.from(x.db[i].es,e=>id.get(near.cls(e))))])),a=cat(A),b=cat(B);
 const seen=new Uint8Array(720);let combos=0,queries=0;
 if(checkPairs){
  for(const [i,j]of pairs)for(const x of a.get(i)){
   for(const k of x)seen[k]=1;
   for(const y of b.get(j)){
    combos++;
    for(let d=0;d<maps.length;d+=720){
     queries++;let v=0;while(v<y.length&&!seen[maps[d+y[v]]])v++;
     if(v===y.length)throw Error("pair packs "+i+","+j);
    }
   }
   for(const k of x)seen[k]=0;
  }
  if(combos!==34916||queries!==175976640)throw Error("pair totals");
 }
 let attempts=0,explicit=0;
 if(checkTriples){
  const bits=cls.map((_,i)=>1n<<BigInt(i)),pairKeys=new Set(pairs.map(x=>x.join(",")));
  for(const rule of triples){
   const [i,j,k]=rule;
   if(cap[i]*6-i+cap[j]*6-j+cap[k]*6-k>720||[[i,j],[i,k],[j,k]].some(z=>pairKeys.has(z.join(","))))throw Error("redundant triple");
   for(const x of a.get(i)){
    for(const z of x)seen[z]=1;
    const positions=h=>{
     const out=[];
     for(const y of b.get(h))for(let d=0;d<maps.length;d+=720){
      let v=0;while(v<y.length&&!seen[maps[d+y[v]]])v++;
      if(v!==y.length)continue;
      const r=Uint16Array.from(y,k=>maps[d+k]);let mask=0n;for(const z of r)mask|=bits[z];out.push({r,mask});
     }
     return out;
    };
    const L=positions(j),R=j===k?L:positions(k);
    for(const e of L)for(const z of R){attempts++;if(!(e.mask&z.mask))throw Error("mask triple packs "+rule);}
    for(const e of L){
     for(const z of e.r)seen[z]=1;
     for(const z of R){explicit++;if(z.r.every(k=>!seen[k]))throw Error("literal triple packs "+rule);}
     for(const z of e.r)seen[z]=0;
    }
    for(const z of x)seen[z]=0;
   }
  }
  if(attempts!==17506||explicit!==attempts)throw Error("triple totals "+attempts+" "+explicit);
 }
 return {catalogues:A.db.length,combos,queries,attempts,explicit};
}
const original=[[16,16,16],[16,16,14],[16,16,12],[16,16,10],[16,16,8],[16,14,14],[16,14,12],[16,14,10],[16,14,8],[16,12,12],[16,12,10],[16,12,8],[16,10,10],[16,10,8],[16,8,8],[14,14,14],[14,14,12],[14,14,10],[14,14,8],[14,12,12],[14,12,10],[14,10,10,10],[14,10,10,8],[14,12,8,8,8],[14,10,8,8,8],[14,8,8,8,8],[12,12,12,12,8],[12,12,12,10,10],[12,12,12,10,8],[12,12,12,8,8],[12,12,10,10,10],[12,12,10,10,8],[12,12,10,8,8],[12,12,8,8,8],[12,10,10,10,10],[12,10,10,10,8],[12,10,10,8,8],[12,10,8,8,8],[12,8,8,8,8],[10,10,10,10,10],[10,10,10,10,8],[10,10,10,8,8],[10,10,8,8,8],[10,8,8,8,8],[8,8,8,8,8]];
const allowed={"16+12+12":[16],"16+12+10":[16],"16+12+8":[16],"16+10+10":[16],"16+10+8":[16],"16+8+8":[16,8],"14+12+10":[12]};
function widePackingScreen(widePairs,wideTriples,cap,{pairs=true,triples=true,extraWeights=[]}={}){
 const type=[8,10,12,14,16],smallType=new Map(type.map((w,i)=>[w,1<<(4*i)])),old=new Map(),memo=new Map();
 for(const r of original)old.set(r.reduce((n,h)=>n+smallType.get(h),0),new Set(allowed[r.join("+")]??[]));
 const pi=new Set((pairs?widePairs:[]).map(([a,b])=>a*64+b)),tr=new Set((triples?wideTriples:[]).map(([a,b,c])=>(a*64+b)*64+c)),allowedW=new Set([...extraWeights,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,34,35,36]);
 return function(pieces){
  const items=[];for(const p of pieces)if(p[0]===0&&allowedW.has(p[1])&&p[2]===cap[p[1]]-p[1])items.push(p[1]);
  if(items.length<2)return 0;if(items.length>16)throw Error("too many candidates");
  items.sort((a,b)=>b-a);const k=items.join(",");if(memo.has(k))return memo.get(k);const edges=[];
  for(let i=0;i<items.length;i++)for(let j=i+1;j<items.length;j++){
   const pair=items[i]*64+items[j];
   if(pi.has(pair))edges.push({r:1,ids:[i,j],f:[1,1]});
   if(tr.size)for(let k=j+1;k<items.length;k++)if(tr.has(pair*64+items[k]))edges.push({r:1,ids:[i,j,k],f:[1,1,1]});
  }
  const subs=items.map((w,i)=>smallType.has(w)?i:-1).filter(i=>i>=0),keys=new Uint32Array(1<<subs.length);
  for(let m=1;m<keys.length;m++){
   const b=m&-m,j=31-Math.clz32(b);keys[m]=keys[m^b]+smallType.get(items[subs[j]]);const a=old.get(keys[m]);if(!a)continue;
   const ids=subs.filter((_,j)=>m&(1<<j));edges.push({r:2,ids,f:ids.map(i=>a.has(items[i])?2:1)});
  }
  if(!edges.length){memo.set(k,0);return 0;}
  edges.sort((a,b)=>a.ids.length-b.ids.length||b.r-a.r);
  const d=new Uint8Array(items.length),pow=Array.from(d,(_,i)=>3**i);
  for(let limit=1;limit<=2*items.length;limit++){
   const seen=new Set();
   function fit(n,key){
    if(seen.has(key))return false;seen.add(key);
    let fail=null;
    for(const e of edges){let r=0;for(let j=0;j<e.ids.length;j++)r+=d[e.ids[j]]*e.f[j];if(r<e.r){fail=e;break;}}
    if(!fail)return true;if(!n)return false;
    for(const i of fail.ids){if(d[i]===2)continue;d[i]++;const ok=fit(n-1,key+pow[i]);d[i]--;if(ok)return true;}
    return false;
   }
   if(fit(limit,0)){memo.set(k,limit);return limit;}
  }
  throw Error("no bounded solution");
 };
}
const lowPairs=[[34,4],[34,6],[34,7],[36,6]];
function verifyLowPairs(D,near){
 const support=[4,6,7,34,36],cap=D.split(/\r?\n/).find(s=>s.startsWith("0:")).split(":")[1].trim().split(/\s+/).map(Number);
 const opts=support.map(h=>[h,cap[h]]),A=near.makeCatalogue(cap,opts,true),B=near.makeCatalogue(cap,opts,false),eq=(x,y)=>JSON.stringify(x)===JSON.stringify(y);
 if(!eq(A.db.map(g=>g.es),B.db.map(g=>g.es))||!eq(A.groups,B.groups)||String(A.groups.map(g=>g.ids.length))!=="1,4,14,2,4")throw Error("low literal catalogue");
 const classes=[],perms=[],ix=new Map(),maps=new Uint16Array(720*5040);
 near.permutations("0","123456",w=>{ix.set(w,classes.length);classes.push(w);});near.permutations("","0123456",p=>perms.push(p));
 for(let p=0;p<5040;p++)for(let c=0;c<720;c++){let w="";for(const x of classes[c])w+=perms[p][+x];maps[p*720+c]=ix.get(near.cls(w));}
 const cat=x=>new Map(x.groups.map(g=>[g.h,g.ids.map(i=>Uint16Array.from(x.db[i].es,e=>ix.get(near.cls(e))))])),a=cat(A),b=cat(B),mark=new Uint8Array(720);
 let checks=0;
 function negative(i,j){
  for(const x of a.get(i)){
   for(const k of x)mark[k]=1;
   for(const y of b.get(j))for(let p=0;p<maps.length;p+=720){
    checks++;let q=0;while(q<y.length&&!mark[maps[p+y[q]]])q++;
    if(q===y.length)throw Error("low pair packs "+i+","+j);
   }
   for(const k of x)mark[k]=0;
  }
 }
 for(const [i,j]of lowPairs){negative(i,j);negative(j,i);}
 if(checks!==544320)throw Error("low pair replay total");
 return {pairs:lowPairs.length,checks};
}
function verifyWideCensus(D,RX,screen,near,sat,overlay){
 const table=D.replace(/^R:.*$/m,RX.match(/^R:.*$/m)[0]),{combined}=overlay.deriveAll(table,D,screen,near,sat),{cap}=screen.capRows(table);
 const expected=[[322475,514556,245346,23955],[316314,499250,231554,19907],[316077,498264,230481,19503],[316038,498197,230449,19503]];
 const flags=[{pairs:false,triples:false},{pairs:true,triples:false},{pairs:true,triples:true},{pairs:true,triples:true,extraWeights:[4,6,7]}];
 const out=flags.map((f,i)=>{
  const r=screen.census(table,combined,widePackingScreen(i===3?[...plan.pairs,...lowPairs]:plan.pairs,plan.triples,cap[0],f));
  if(String(r.left)!==String(expected[i]))throw Error("census layer "+i+": "+r.left);
  return {profiles:r.left,weight91plus:r.high};
 });
 if(out[2].weight91plus.reduce((n,x,i)=>n+x-out[3].weight91plus[i],0)!==99)throw Error("low pair census");
 if(out[0].weight91plus.reduce((n,x,i)=>n+x-out[2].weight91plus[i],0)!==35624)throw Error("high census");
 return out;
}
function rotationClass(w){const i=w.indexOf("0");return w.slice(i)+w.slice(0,i);}
function permutations(p,t,cb){if(!t){cb(p);return;}for(let i=0;i<t.length;i++)permutations(p+t[i],t.slice(0,i)+t.slice(i+1),cb);}
if(typeof require!=="undefined"&&require.main===module){
 const screen=require("./screen-defect17-complements.js"),sat=require("./verify-residual17-max-link-kernels.js"),base=require("./verify-residual17-near-max-kernel.js"),overlay=require("./verify-defect17-sequence-cap-overlay.js");
 if(!process.argv[2]||!process.argv[3])throw Error("usage: node verify-defect17-cap-attainment-wide.js capD.txt capD_r.txt [rules-only]");
 const D=screen.read(process.argv[2],"7a586e78788179679737c6ffa961eb1e7fb00abb"),RX=screen.read(process.argv[3],"11a13730ed6624e7c5708348976bcbb304bada02");
 const near={...base,permutations,cls:rotationClass};
 console.log(JSON.stringify(verifyWidePacking(D,near,plan)));
 console.log(JSON.stringify(verifyLowPairs(D,near)));
 if(process.argv[4]!=="rules-only")console.log(JSON.stringify(verifyWideCensus(D,RX,screen,near,sat,overlay)));
}
if(typeof module!=="undefined")module.exports={verifyWidePacking,verifyWideCensus,verifyLowPairs,plan};