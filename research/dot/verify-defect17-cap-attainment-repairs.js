"use strict";
const WORD="0123456",TYPES=[8,10,12,14,16];
const original=[[16,16,16],[16,16,14],[16,16,12],[16,16,10],[16,16,8],[16,14,14],[16,14,12],[16,14,10],[16,14,8],[16,12,12],[16,12,10],[16,12,8],[16,10,10],[16,10,8],[16,8,8],[14,14,14],[14,14,12],[14,14,10],[14,14,8],[14,12,12],[14,12,10],[14,10,10,10],[14,10,10,8],[14,12,8,8,8],[14,10,8,8,8],[14,8,8,8,8],[12,12,12,12,8],[12,12,12,10,10],[12,12,12,10,8],[12,12,12,8,8],[12,12,10,10,10],[12,12,10,10,8],[12,12,10,8,8],[12,12,8,8,8],[12,10,10,10,10],[12,10,10,10,8],[12,10,10,8,8],[12,10,8,8,8],[12,8,8,8,8],[10,10,10,10,10],[10,10,10,10,8],[10,10,10,8,8],[10,10,8,8,8],[10,8,8,8,8],[8,8,8,8,8]];
const allowed={"16+12+12":[16],"16+12+10":[16],"16+12+8":[16],"16+10+10":[16],"16+10+8":[16],"16+8+8":[16,8],"14+12+10":[12]};
function verifyRules(D,near){
 const cap=D.trim().split(/\r?\n/).find(l=>l.startsWith("0:")).split(":")[1].trim().split(/\s+/).map(Number);
 const opts=TYPES.flatMap(h=>[[h,cap[h]],[h,cap[h]-1]]);
 const a=near.makeCatalogue(cap,opts,true),b=near.makeCatalogue(cap,opts,false);
 const same=(x,y)=>JSON.stringify(x)===JSON.stringify(y);
 if(!same(a.db.map(x=>x.es),b.db.map(x=>x.es))||!same(a.groups,b.groups))throw Error("literal catalogues disagree");
 if(!same(a.groups.map(g=>[g.h,g.l,g.ids.length]),[[8,20,3],[8,19,7],[10,24,2],[10,23,7],[12,27,5],[12,26,10],[14,31,3],[14,30,8],[16,34,3],[16,33,13]]))throw Error("catalogue shapes");
 const perms=[],labels=[],cid=new Map();
 function permutations(p,rest,out){
  if(!rest)out.push(p);else for(let i=0;i<rest.length;i++)permutations(p+rest[i],rest.slice(0,i)+rest.slice(i+1),out);
 }
 const cls=p=>{const n=p.indexOf("0");return p.slice(n)+p.slice(0,n);};
 permutations("",WORD,perms);permutations("0","123456",labels);labels.forEach((s,i)=>cid.set(s,i));
 const maps=perms.map(p=>Uint16Array.from(labels,e=>cid.get(cls([...e].map(x=>p[+x]).join("")))));
 const one=labels.map((_,v)=>1n<<BigInt(v));
 const catalogue=x=>new Map(x.groups.map(g=>[g.h+"/"+(cap[g.h]-g.l),g.ids.map(i=>Uint16Array.from(x.db[i].es,e=>cid.get(cls(e))))]));
 const ca=catalogue(a),cb=catalogue(b);
 const pm=new Map([...ca.keys()].map(w=>[w,ca.get(w).flatMap(es=>maps.map(map=>{let m=0n;for(const v of es)m|=one[map[v]];return m;}))]));
 const pl=new Map([...cb.keys()].map(w=>[w,cb.get(w).flatMap(es=>maps.map(map=>Uint16Array.from(es,v=>map[v])))]));
 function packed(rule){
  let nodes=0;
  for(const a of ca.get(rule[0])){
   let anchor=0n;for(const v of a)anchor|=one[v];
   const avail=new Map([...new Set(rule.slice(1))].map(w=>[w,pm.get(w).filter(m=>(m&anchor)===0n)]));
   function rec(k,used){
    if(k===rule.length)return true;
    for(const p of avail.get(rule[k])){nodes++;if(!(p&used)&&rec(k+1,p|used))return true;}
    return false;
   }
   if(rec(1,anchor))return {nodes,full:true};
  }
  return {nodes,full:false};
 }
 function literal(rule){
  let nodes=0;const used=new Uint8Array(720);
  for(const a of cb.get(rule[0])){
   for(const v of a)used[v]=1;
   const avail=new Map([...new Set(rule.slice(1))].map(w=>[w,pl.get(w).filter(p=>p.every(v=>!used[v]))]));
   function rec(k){
    if(k===rule.length)return true;
    for(const p of avail.get(rule[k])){
     nodes++;if(!p.every(v=>!used[v]))continue;for(const v of p)used[v]=1;
     const found=rec(k+1);for(const v of p)used[v]=0;if(found)return true;
    }
    return false;
   }
   const found=rec(1);for(const v of a)used[v]=0;if(found)return {nodes,full:true};
  }
  return {nodes,full:false};
 }
 let placements=0,substitutions=0,positive=0;
 for(const rule of original)for(const w of new Set(rule)){
  const seq=rule.map((h,i)=>h+"/"+(i===rule.indexOf(w)?1:0));
  seq.sort((x,y)=>ca.get(x).length-ca.get(y).length||parseInt(y)-parseInt(x)||x.localeCompare(y));
  const x=packed(seq),y=literal(seq),feasible=!!allowed[rule.join("+")]?.includes(w);
  if(!same(x,y)||x.full!==feasible)throw Error("incorrect repair "+seq.join(","));
  substitutions++;placements+=x.nodes;positive+=+feasible;
 }
 if(substitutions!==102||placements!==31267328||positive!==8)throw Error("repair count");
 return {substitutions,placements,positive};
}
function repairPackingScreen(refined){
 const id=new Map(TYPES.map((x,i)=>[x,i])),typeCount=w=>1<<(4*id.get(w)),rule=new Map();
 for(const e of original)rule.set(e.reduce((n,w)=>n+typeCount(w),0),new Set(refined?(allowed[e.join("+")]??[]):e));
 return function(pieces){
  const items=pieces.filter(p=>p[0]===0&&id.has(p[1])).map(p=>p[1]);
  if(items.length<3)return 0;if(items.length>12)throw Error("too many pieces");
  const n=1<<items.length,masks=new Uint32Array(n),edges=[];
  for(let m=1;m<n;m++){
   const bit=m&-m,i=31-Math.clz32(bit);masks[m]=masks[m^bit]+typeCount(items[i]);const w=rule.get(masks[m]);if(!w)continue;
   const edge=[];for(let j=0;j<items.length;j++)if(m&(1<<j))edge.push([j,w.has(items[j])?2:1]);edges.push(edge);
  }
  if(!edges.length)return 0;
  edges.sort((a,b)=>a.length-b.length);
  const d=new Uint8Array(items.length),code=Array.from(d,(_,i)=>3**i);
  for(let budget=1;budget<=2*items.length;budget++){
   const seen=new Set();
   function f(left,k){
    if(seen.has(k))return false;seen.add(k);
    const edge=edges.find(e=>e.reduce((s,[i,a])=>s+a*d[i],0)<2);
    if(!edge)return true;if(!left)return false;
    for(const [i] of edge){if(d[i]>=2)continue;d[i]++;const ok=f(left-1,k+code[i]);d[i]--;if(ok)return true;}
    return false;
   }
   if(f(budget,0))return budget;
  }
  throw Error("no bounded cover");
 };
}
function verifyCensus(D,RX,screen,near,sat,overlay){
 const table=D.replace(/^R:.*$/m,RX.match(/^R:.*$/m)[0]),{combined}=overlay.deriveAll(table,D,screen,near,sat);
 const old=screen.census(table,combined,repairPackingScreen(false)),next=screen.census(table,combined,repairPackingScreen(true));
 if(String(old.left)!=="322579,514867,245665,24081"||String(next.left)!=="322475,514556,245346,23955")throw Error("refined census");
 const gap=(a,b)=>a.reduce((n,x,i)=>n+x-b[i],0);
 if(gap(old.high,next.high)!==839||gap(old.left,next.left)!==860)throw Error("refined census totals");
 return {baseline:old.left,remaining:next.left,highBaseline:old.high,highRemaining:next.high};
}
if(typeof require!=="undefined"&&require.main===module){
 const screen=require("./screen-defect17-complements.js"),sat=require("./verify-residual17-max-link-kernels.js"),near=require("./verify-residual17-near-max-kernel.js"),overlay=require("./verify-defect17-sequence-cap-overlay.js");
 if(!process.argv[2]||!process.argv[3])throw Error("usage: node verify-defect17-cap-attainment-repairs.js capD.txt capD_r.txt [rules-only]");
 const D=screen.read(process.argv[2],"7a586e78788179679737c6ffa961eb1e7fb00abb"),RX=screen.read(process.argv[3],"11a13730ed6624e7c5708348976bcbb304bada02");
 console.log(JSON.stringify(verifyRules(D,near)));
 if(process.argv[4]!=="rules-only")console.log(JSON.stringify(verifyCensus(D,RX,screen,near,sat,overlay)));
}
if(typeof module!=="undefined")module.exports={verifyRules,verifyCensus};