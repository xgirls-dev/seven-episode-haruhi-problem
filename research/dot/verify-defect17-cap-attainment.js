"use strict";
const WORD="0123456";
const TYPES=[8,10,12,14,16];
const RULES=[
 [
  [
   16,
   16,
   16
  ],
  794
 ],
 [
  [
   16,
   16,
   14
  ],
  1018
 ],
 [
  [
   16,
   16,
   12
  ],
  1642
 ],
 [
  [
   16,
   16,
   10
  ],
  914
 ],
 [
  [
   16,
   16,
   8
  ],
  2000
 ],
 [
  [
   16,
   14,
   14
  ],
  1512
 ],
 [
  [
   16,
   14,
   12
  ],
  1998
 ],
 [
  [
   16,
   14,
   10
  ],
  1026
 ],
 [
  [
   16,
   14,
   8
  ],
  2160
 ],
 [
  [
   16,
   12,
   12
  ],
  3594
 ],
 [
  [
   16,
   12,
   10
  ],
  2058
 ],
 [
  [
   16,
   12,
   8
  ],
  4560
 ],
 [
  [
   16,
   10,
   10
  ],
  1190
 ],
 [
  [
   16,
   10,
   8
  ],
  2672
 ],
 [
  [
   16,
   8,
   8
  ],
  6200
 ],
 [
  [
   14,
   14,
   14
  ],
  2740
 ],
 [
  [
   14,
   14,
   12
  ],
  4223
 ],
 [
  [
   14,
   14,
   10
  ],
  2241
 ],
 [
  [
   14,
   14,
   8
  ],
  5132
 ],
 [
  [
   14,
   12,
   12
  ],
  6636
 ],
 [
  [
   14,
   12,
   10
  ],
  3510
 ],
 [
  [
   14,
   10,
   10,
   10
  ],
  2032
 ],
 [
  [
   14,
   10,
   10,
   8
  ],
  2304
 ],
 [
  [
   14,
   12,
   8,
   8,
   8
  ],
  9462
 ],
 [
  [
   14,
   10,
   8,
   8,
   8
  ],
  6430
 ],
 [
  [
   14,
   8,
   8,
   8,
   8
  ],
  19630
 ],
 [
  [
   12,
   12,
   12,
   12,
   8
  ],
  75542
 ],
 [
  [
   12,
   12,
   12,
   10,
   10
  ],
  53622
 ],
 [
  [
   12,
   12,
   12,
   10,
   8
  ],
  65526
 ],
 [
  [
   12,
   12,
   12,
   8,
   8
  ],
  93782
 ],
 [
  [
   12,
   12,
   10,
   10,
   10
  ],
  43086
 ],
 [
  [
   12,
   12,
   10,
   10,
   8
  ],
  54990
 ],
 [
  [
   12,
   12,
   10,
   8,
   8
  ],
  83990
 ],
 [
  [
   12,
   12,
   8,
   8,
   8
  ],
  153236
 ],
 [
  [
   12,
   10,
   10,
   10,
   10
  ],
  37456
 ],
 [
  [
   12,
   10,
   10,
   10,
   8
  ],
  49360
 ],
 [
  [
   12,
   10,
   10,
   8,
   8
  ],
  79936
 ],
 [
  [
   12,
   10,
   8,
   8,
   8
  ],
  145772
 ],
 [
  [
   12,
   8,
   8,
   8,
   8
  ],
  327434
 ],
 [
  [
   10,
   10,
   10,
   10,
   10
  ],
  50808
 ],
 [
  [
   10,
   10,
   10,
   10,
   8
  ],
  69168
 ],
 [
  [
   10,
   10,
   10,
   8,
   8
  ],
  116348
 ],
 [
  [
   10,
   10,
   8,
   8,
   8
  ],
  225454
 ],
 [
  [
   10,
   8,
   8,
   8,
   8
  ],
  550788
 ],
 [
  [
   8,
   8,
   8,
   8,
   8
  ],
  2970594
 ]
];
const hitsExpected={"1":6857,"2":155};
const beforeExpected=[322794,515478,246291,24323];
const beforeHighExpected=[278457,453002,224786,24304];
const afterExpected=[322579,514867,245665,24081];
const afterHighExpected=[278244,452423,224188,24078];

function packingScreen(rules){
 const types=[8,10,12,14,16],type=new Map(types.map((x,i)=>[x,i])),forbidden=new Set(rules.map(r=>r.reduce((n,w)=>n+(1<<(4*type.get(w))),0)));
 function countBits(x){let n=0;while(x){x&=x-1;n++;}return n;}
 return function(pieces){
  const chosen=pieces.filter(p=>p[0]===0&&type.has(p[1])).map(p=>1<<(4*type.get(p[1])));if(chosen.length<3)return 0;
  if(chosen.length>12)throw Error("mask profile bound");
  const n=1<<chosen.length,words=new Uint32Array(n),edges=[];
  for(let m=1;m<n;m++){const bit=m&-m;words[m]=words[m^bit]+chosen[31-Math.clz32(bit)];if(forbidden.has(words[m]))edges.push(m);}
  if(!edges.length)return 0;
  let best=chosen.length;
  for(let m=1;m<n;m++){const bits=countBits(m);if(bits>=best)continue;if(edges.every(e=>e&m)){if(bits===1)return 1;best=bits;}}
  return best;
 };
}

function verifyRules(D,near){
 const cap=D.trim().split(/\r?\n/).find(l=>l.startsWith("0:")).split(":")[1].trim().split(/\s+/).map(Number);
 const opts=TYPES.map(h=>[h,cap[h]]);
 const a=near.makeCatalogue(cap,opts,true),b=near.makeCatalogue(cap,opts,false);
 const same=(x,y)=>JSON.stringify(x)===JSON.stringify(y);
 if(!same(a.db.map(x=>x.es),b.db.map(x=>x.es))||!same(a.groups,b.groups))throw Error("literal catalogues disagree");
 if(!same(a.groups.map(g=>[g.h,g.l,g.ids.length]),[[8,20,3],[10,24,2],[12,27,5],[14,31,3],[16,34,3]]))throw Error("catalogue shapes");
 const perms=[],labels=[],cid=new Map();
 function permutations(p,rest,out){
  if(!rest)out.push(p);else for(let i=0;i<rest.length;i++)permutations(p+rest[i],rest.slice(0,i)+rest.slice(i+1),out);
 }
 const cls=p=>{const n=p.indexOf("0");return p.slice(n)+p.slice(0,n);};
 permutations("",WORD,perms);permutations("0","123456",labels);labels.forEach((s,i)=>cid.set(s,i));
 const maps=perms.map(p=>Uint16Array.from(labels,e=>cid.get(cls([...e].map(x=>p[+x]).join("")))));
 const one=labels.map((_,v)=>1n<<BigInt(v));
 const catalogue=x=>new Map(x.groups.map(g=>[g.h,g.ids.map(i=>Uint16Array.from(x.db[i].es,e=>cid.get(cls(e))))]));
 const ca=catalogue(a),cb=catalogue(b);
 const pm=new Map(TYPES.map(w=>[w,ca.get(w).flatMap(es=>maps.map(map=>{let m=0n;for(const v of es)m|=one[map[v]];return m;}))]));
 const pl=new Map(TYPES.map(w=>[w,cb.get(w).flatMap(es=>maps.map(map=>Uint16Array.from(es,v=>map[v])))]));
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
 let placements=0;
 for(const [rule,count] of RULES){
  const x=packed(rule),y=literal(rule);
  if(x.full||y.full||x.nodes!==count||y.nodes!==count)throw Error("attainment-pack replay "+rule.join("+"));
  placements+=count;
 }
 if(placements!==5344570)throw Error("placement total");
 return {rules:RULES.length,placements};
}

function verifyCensus(D,RX,screen,near,sat,overlay){
 const table=D.replace(/^R:.*$/m,RX.match(/^R:.*$/m)[0]);
 const {combined}=overlay.deriveAll(table,D,screen,near,sat);
 const v=screen.census(table,combined,packingScreen(RULES.map(x=>x[0])));
 const eq=(a,b)=>JSON.stringify(a)===JSON.stringify(b);
 if(!eq(v.prior,beforeExpected)||!eq(v.priorHigh,beforeHighExpected)||!eq(v.left,afterExpected)||!eq(v.high,afterHighExpected)||!eq(v.byHitting,hitsExpected))throw Error("census replay");
 return {baseline:v.prior,remaining:v.left,weight91plusBaseline:v.priorHigh,weight91plusRemaining:v.high,forcedShortfall:v.byHitting};
}

if(typeof require!=="undefined"&&require.main===module){
 const screen=require("./screen-defect17-complements.js"),sat=require("./verify-residual17-max-link-kernels.js"),near=require("./verify-residual17-near-max-kernel.js"),overlay=require("./verify-defect17-sequence-cap-overlay.js");
 if(!process.argv[2]||!process.argv[3])throw Error("usage: node verify-defect17-cap-attainment.js capD.txt capD_r.txt [rules-only]");
 const D=screen.read(process.argv[2],"7a586e78788179679737c6ffa961eb1e7fb00abb"),RX=screen.read(process.argv[3],"11a13730ed6624e7c5708348976bcbb304bada02");
 console.log(JSON.stringify(verifyRules(D,near)));
 if(process.argv[4]!=="rules-only")console.log(JSON.stringify(verifyCensus(D,RX,screen,near,sat,overlay)));
}
if(typeof module!=="undefined")module.exports={verifyRules,verifyCensus};
