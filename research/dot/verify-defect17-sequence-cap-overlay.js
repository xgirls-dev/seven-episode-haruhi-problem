
"use strict";
function derivePadding(P,pin,near,sat){
 const cap=pin.trim().split(/\r?\n/).find(s=>s.startsWith("0:")).split(":")[1].trim().split(/\s+/).map(Number);
 const targets=[
  {H:32,L:122,N:12,capSum:124,shapes:17,cut:11,size:56},
  {H:33,L:123,N:12,capSum:124,shapes:18,cut:10,size:79},
  {H:34,L:124,N:12,capSum:128,shapes:38,cut:11,size:369},
  {H:35,L:125,N:12,capSum:128,shapes:53,cut:11,size:1375}
 ].map(t=>{
  const q=near.shapeOptions(cap,t),a=near.makeCatalogue(cap,q,true),b=near.makeCatalogue(cap,q,false);
  if(a.db.length!==t.size||JSON.stringify(a.db.map(x=>x.es))!==JSON.stringify(b.db.map(x=>x.es)))throw Error("padding catalogue");
  return {...t,A:a.groups.map(g=>[g.h,g.l])};
 });
 const geom=sat.check(pin).prefixHistogram;
 if(geom.length!==14)throw Error("saturated prefix histogram");
 for(const [N,L] of [[12,120],[13,125]])targets.push({N,L,H:30,A:[[0,5],[2,9],[4,13]],geom});
 const dp=targets.map(t=>{
  const D=Array.from({length:t.N+1},()=>Array(t.H+1).fill(0n));D[0][0]=1n;
  for(let n=1;n<=t.N;n++)for(let h=0;h<=t.H;h++)for(const [a,b] of t.A)if(a<=h)D[n][h]|=D[n-1][h-a]<<BigInt(b);
  return D;
 });
 const memo=targets.map(()=>new Map());
 function independent(i,k,h,r){
  if(Math.min(k,h,r)<0)return false;
  if(!k)return h===0&&r===0;
  const z=[k,h,r].join();if(memo[i].has(z))return memo[i].get(z);
  const ok=targets[i].A.some(([a,b])=>independent(i,k-1,h-a,r-b));memo[i].set(z,ok);return ok;
 }
 const overlay={};
 for(const [s,row] of P.entries())for(const [h,r] of row.entries()){
  const n=s+1,start=r-h-5*s;let v=start;
  function excluded(v){
   return targets.some((t,i)=>{
    if(n>t.N||h>t.H||!(t.geom?!t.geom[n]?.[h]:n>=t.cut))return false;
    const k=t.N-n,x=t.H-h,y=t.L-(h+5*s+v);
    if(y<0)return false;
    const a=(dp[i][k][x]&(1n<<BigInt(y)))!==0n;
    if(a!==independent(i,k,x,y))throw Error("false padding DP");
    return a;
   });
  }
  while(excluded(v))v--;
  if(v<start)(overlay[s]??={})[h]=v;
 }
 return overlay;
}
function cutOverlay(P,overlay,half=false){
 const U=P.map(x=>x.slice());
 for(const [s,row] of Object.entries(overlay))for(const [h,v] of Object.entries(row))U[s][h]=Math.min(U[s][h],+h+5*s+v);
 for(let s=1;s<U.length;s++)for(let h=0;h<U[s].length;h++){
  const last=half?Math.floor((s-1)/2):s-1;
  for(let i=0;i<=last;i++){
   let r=-Infinity;
   for(let x=0;x<=h;x++)r=Math.max(r,U[i][x]+U[s-1-i][h-x]);
   U[s][h]=Math.min(U[s][h],r);
  }
 }
 const result={};
 for(const [s,row] of P.entries())for(const [h,r] of row.entries())if(U[s][h]<r)(result[s]??={})[h]=U[s][h]-h-5*s;
 return result;
}
function deriveAll(table,D,screen,near,sat){
 const {P}=screen.capRows(table),padding=derivePadding(P,D,near,sat),cutOnly=cutOverlay(P,{}),combined=cutOverlay(P,padding);
 const count=t=>Object.values(t).reduce((s,x)=>s+Object.keys(x).length,0);
 if(count(padding)!==67||count(cutOnly)!==95||count(combined)!==205||JSON.stringify(combined)!==JSON.stringify(cutOverlay(P,padding,true)))throw Error("cap ledger mismatch");
 return {baseline:{},padding,cutOnly,combined};
}
function allCensuses(table,overlays,screen){
 const r={};
 for(const [k,o] of Object.entries(overlays)){
  const v=screen.census(table,o);
  r[k]={survivors:v.left,weight91plus:v.high};
 }
 return r;
}

function endpointAudit(table,overlays,screen,near){
 const {P,cap}=screen.capRows(table),t={H:36,L:126,N:12,capSum:132,shapes:73};
 const A=near.shapeOptions(cap[0],t).map(([h,l])=>[h,5+2*h-l]);
 if(A.some(([,d])=>d<0))throw Error("negative local gap");
 const dp=Array.from({length:13},()=>Array.from({length:37},()=>Array(7).fill(0n)));dp[0][0][0]=1n;
 for(let k=1;k<=12;k++)for(let h=0;h<=36;h++)for(let d=0;d<=6;d++)for(const [a,b] of A)if(a<=h&&b<=d)dp[k][h][d]+=dp[k-1][h-a][d-b];
 const out={};
 for(const k of ["baseline","padding","combined"]){
  const limits=overlays[k],E=A.filter(([h,d])=>{
   const x=36-h,cap=limits[10]?.[x]??P[10][x]-x-50;
   return 35-h+d<=cap;
  });
  let count=0n;
  for(const [h,d] of E)for(const [j,e] of E)if(h+j<=36&&d+e<=6)count+=dp[10][36-h-j][6-d-e];
  out[k]=[E.length,count.toString()];
 }
 if(JSON.stringify(out)!==JSON.stringify({baseline:[73,"16856500002"],padding:[20,"14957278920"],combined:[20,"14957278920"]}))throw Error("endpoint census");
 return out;
}

const censusExpected={
 "baseline": {
  "survivors": [
   324157,
   517497,
   247090,
   24323
  ],
  "weight91plus": [
   279610,
   454791,
   225585,
   24304
  ]
 },
 "padding": {
  "survivors": [
   323578,
   516536,
   246701,
   24323
  ],
  "weight91plus": [
   279107,
   453919,
   225196,
   24304
  ]
 },
 "cutOnly": {
  "survivors": [
   322991,
   515733,
   246358,
   24323
  ],
  "weight91plus": [
   278628,
   453229,
   224853,
   24304
  ]
 },
 "combined": {
  "survivors": [
   322794,
   515478,
   246291,
   24323
  ],
  "weight91plus": [
   278457,
   453002,
   224786,
   24304
  ]
 }
};
if(typeof require!=="undefined"&&require.main===module){
 const screen=require("./screen-defect17-complements.js"),near=require("./verify-residual17-near-max-kernel.js"),sat=require("./verify-residual17-max-link-kernels.js");
 const D=screen.read(process.argv[2],"7a586e78788179679737c6ffa961eb1e7fb00abb");
 const RX=screen.read(process.argv[3],"11a13730ed6624e7c5708348976bcbb304bada02");
 const t=D.replace(/^R:.*$/m,RX.match(/^R:.*$/m)[0]),o=deriveAll(t,D,screen,near,sat);
 const census=allCensuses(t,o,screen);
 if(JSON.stringify(census)!==JSON.stringify(censusExpected))throw Error("census regression");
 console.log(JSON.stringify({caps:o,census,endpoints:endpointAudit(t,o,screen,near)}));
}
if(typeof module!=="undefined")module.exports={deriveAll,allCensuses,endpointAudit};
