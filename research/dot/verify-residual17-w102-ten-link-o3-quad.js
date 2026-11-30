"use strict";
const expectedO3={
  "1/1": null,
  "1/2": null,
  "1/3": null,
  "1/4": null,
  "3/1": null,
  "3/2": null,
  "3/3": null,
  "3/4": null,
  "5/1": [
    [
      0,
      72,
      918,
      7079,
      2900,
      129,
      0,
      0,
      0,
      0,
      0,
      0
    ],
    72,
    11098
  ],
  "5/2": [
    [
      0,
      72,
      2670,
      49660,
      75268,
      11491,
      690,
      0,
      0,
      0,
      0,
      0
    ],
    72,
    139851
  ],
  "5/3": [
    [
      0,
      72,
      2814,
      59160,
      233159,
      77956,
      6874,
      60,
      0,
      0,
      0,
      0
    ],
    72,
    380095
  ],
  "5/4": [
    [
      0,
      72,
      1524,
      19421,
      88508,
      92197,
      12050,
      651,
      0,
      0,
      0,
      0
    ],
    72,
    214423
  ],
  "7/1": [
    [
      0,
      84,
      2358,
      44772,
      201193,
      173686,
      29857,
      1195,
      148,
      0,
      0,
      0
    ],
    84,
    453293
  ],
  "7/2": [
    [
      0,
      84,
      3018,
      58646,
      286612,
      419874,
      172762,
      11514,
      1194,
      0,
      0,
      0
    ],
    84,
    953704
  ],
  "7/3": [
    [
      0,
      84,
      3018,
      25906,
      99254,
      181304,
      119679,
      15618,
      1156,
      6,
      0,
      0
    ],
    84,
    446025
  ],
  "7/4": [
    [
      0,
      84,
      960,
      3809,
      9850,
      15096,
      12822,
      3182,
      340,
      0,
      0,
      0
    ],
    84,
    46143
  ],
  "9/1": [
    [
      0,
      72,
      2358,
      43609,
      235959,
      428156,
      288038,
      27478,
      866,
      0,
      0,
      0
    ],
    72,
    1026536
  ],
  "9/2": [
    [
      0,
      72,
      2634,
      50072,
      225927,
      461366,
      393968,
      70051,
      6232,
      0,
      0,
      0
    ],
    72,
    1210322
  ],
  "9/3": [
    [
      0,
      72,
      2634,
      16738,
      48816,
      101116,
      154886,
      78048,
      12394,
      368,
      0,
      0
    ],
    72,
    415072
  ],
  "9/4": [
    [
      0,
      72,
      540,
      1743,
      3696,
      6514,
      8616,
      9920,
      5232,
      640,
      0,
      0
    ],
    72,
    36973
  ],
  "11/1": [
    [
      0,
      36,
      552,
      6524,
      34165,
      61925,
      40734,
      5638,
      1082,
      0,
      0,
      0
    ],
    36,
    150656
  ],
  "11/2": [
    [
      0,
      36,
      558,
      6627,
      23774,
      47952,
      33360,
      6534,
      1658,
      40,
      0,
      0
    ],
    36,
    120539
  ],
  "11/3": [
    [
      0,
      36,
      558,
      1650,
      4270,
      6998,
      5772,
      3584,
      1224,
      128,
      0,
      0
    ],
    36,
    24220
  ],
  "11/4": null
};
function verifyQuadO3(D,P,near,central,requested){
 const cap0=D.trim().split(/\r?\n/).find(x=>x.startsWith("0:")).split(":")[1].trim().split(/\s+/).map(Number);
 const H=42,L=127,N=11,target={H,L,N};
 const val=(k,h)=>k===0?(h===0?0:-Infinity):(P[k-1]?.[h]??-Infinity);
 const split=(k,h)=>{let out=-Infinity;for(let a=0;a<=k;a++)for(let x=0;x<=h;x++)out=Math.max(out,val(a,x)+val(k-a,h-x));return out;};
 const raw=Array.from({length:N},()=>Array(H+1).fill(-Infinity));raw[0][0]=0;
 for(let k=1;k<N;k++)for(let h=0;h<=H;h++)for(let x=0;x<=h;x++)raw[k][h]=Math.max(raw[k][h],raw[k-1][h-x]+cap0[x]);
 const opt=[];
 for(let h=0;h<=H;h++){
  const d=h%2?3:0,l=5+2*h-d;if(l>=1&&l<=cap0[h]&&l+raw[N-1][H-h]>=L&&l+split(N-1,H-h)>=L)opt.push([h,l]);
 }
 const a=near.makeCatalogue(cap0,opt,true),b=near.makeCatalogue(cap0,opt,false),eq=(x,y)=>JSON.stringify(x)===JSON.stringify(y);
 if(!eq(a.db.map(t=>t.es),b.db.map(t=>t.es))||!eq(a.groups,b.groups))throw Error("literal catalogue");
 const holes=a.groups.filter(g=>g.h%2).map(g=>g.h),zeroMax=Math.max(...a.groups.filter(x=>!(x.h%2)).map(x=>x.h)),oddMin=Math.min(...holes);
 const keys=holes.flatMap(h=>Array.from({length:4},(_,i)=>h+"/"+(i+1)));
 if(!eq(keys.sort(),Object.keys(expectedO3).sort()))throw Error("incomplete hole/multiplicity partition");
 const norm=new Map(),refl=new Map();
 for(const g of a.groups)for(const i of g.ids){const k=a.db[i].es.join(",");if(norm.has(k))throw Error("duplicate normalized template");norm.set(k,{i,g});}
 for(const g of a.groups)for(const i of g.ids){
  const rev=a.db[i].es.slice().reverse().map(s=>[...s.at(-1)+s.slice(0,-1)].reverse().join(""));
  const labels=new Map([...rev[0]].map((c,j)=>[c,"0123456"[j]]));
  const t=norm.get(rev.map(s=>[...s].map(c=>labels.get(c)).join("")).join(","));
  if(!t||t.g.h!==g.h||t.g.l!==g.l)throw Error("reflection changes shape");
  refl.set(i,t.i);
 }
 for(const [i,j] of refl)if(refl.get(j)!==i)throw Error("reflection is not involutive");
 const results=[];
 for(const k of requested?[requested]:keys){
  if(!keys.includes(k))throw Error("unknown shard");
  const [h,m]=k.split("/").map(Number),expected=expectedO3[k];
  const impossible=7*zeroMax+4*h<H||m*h+(4-m)*oddMin>H;
  if(impossible!==!expected)throw Error("arithmetic count");
  if(impossible){results.push({h,m,arithmetic:true});continue;}
  const select=c=>({db:c.db,groups:c.groups.filter(g=>!(g.h%2)||g.h<=h&&(m<4||g.h===h)).map(g=>({...g,d:g.h%2?(g.h===h?1:2):0}))});
  const q=Array(m).fill(1).concat(Array(4-m).fill(2)),x=central(select(a),target,q,P),y=central(select(b),target,q,P,{literal:true});
  const fields=t=>[t.depth,t.roots.length,t.nodes];
  if(x.limited||y.limited||x.full||y.full||!eq(x.roots,y.roots)||!eq(fields(x),expected)||!eq(fields(y),expected))throw Error("central splice regression "+k);
  results.push({h,m,nodes:x.nodes,roots:x.roots.length});
 }
 return results;
}
if(typeof require!=="undefined"&&require.main===module){
 const screen=require("./screen-defect17-complements.js"),sat=require("./verify-residual17-max-link-kernels.js"),near=require("./verify-residual17-near-max-kernel.js"),overlay=require("./verify-defect17-sequence-cap-overlay.js"),{central}=require("./verify-residual17-w102-ten-link-o6.js");
 if(!process.argv[2]||!process.argv[3])throw Error("usage: node verify-residual17-w102-ten-link-o3-quad.js capD.txt capD_r.txt [max-holes/multiplicity]");
 const D=screen.read(process.argv[2],"7a586e78788179679737c6ffa961eb1e7fb00abb"),RX=screen.read(process.argv[3],"11a13730ed6624e7c5708348976bcbb304bada02");
 const table=D.replace(/^R:.*$/m,RX.match(/^R:.*$/m)[0]),{combined}=overlay.deriveAll(table,D,screen,near,sat),{P}=screen.capRows(table);
 for(const [s,p]of Object.entries(combined))for(const [h,v]of Object.entries(p))P[s][h]=Math.min(P[s][h],+h+5*s+v);
 console.log(JSON.stringify(verifyQuadO3(D,P,near,central,process.argv[4])));
}
if(typeof module!=="undefined")module.exports={verifyQuadO3};