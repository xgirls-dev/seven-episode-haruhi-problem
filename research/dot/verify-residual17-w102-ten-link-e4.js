"use strict";
const expectedE4={
  "0": [
    [
      0,
      6,
      317,
      2476,
      2728,
      430,
      4,
      0,
      0,
      0,
      0,
      0
    ],
    6,
    5961
  ],
  "2": [
    [
      0,
      48,
      1572,
      17169,
      37674,
      17200,
      2192,
      64,
      0,
      0,
      0,
      0
    ],
    48,
    75919
  ],
  "4": [
    [
      0,
      126,
      3096,
      30105,
      84114,
      38730,
      3446,
      177,
      0,
      0,
      0,
      0
    ],
    126,
    159794
  ],
  "6": [
    [
      0,
      246,
      4554,
      37945,
      139304,
      108813,
      18556,
      530,
      68,
      0,
      0,
      0
    ],
    246,
    310016
  ],
  "8": [
    [
      0,
      276,
      4110,
      26708,
      101082,
      122471,
      32785,
      1709,
      252,
      0,
      0,
      0
    ],
    276,
    289393
  ],
  "10": [
    [
      0,
      264,
      3228,
      17242,
      61702,
      103185,
      42958,
      2316,
      48,
      0,
      0,
      0
    ],
    264,
    230943
  ],
  "12": [
    [
      0,
      168,
      1842,
      6822,
      18902,
      41023,
      22536,
      1216,
      24,
      0,
      0,
      0
    ],
    168,
    92533
  ],
  "14": [
    [
      0,
      126,
      804,
      2526,
      5306,
      9318,
      5956,
      380,
      0,
      0,
      0,
      0
    ],
    126,
    24416
  ],
  "16": [
    [
      0,
      78,
      414,
      1571,
      4472,
      8490,
      8784,
      816,
      288,
      0,
      0,
      0
    ],
    78,
    24913
  ]
};
function verifyCentralE4(D,P,near,central,label){
 const cap0=D.trim().split(/\r?\n/).find(x=>x.startsWith("0:")).split(":")[1].trim().split(/\s+/).map(Number);
 const H=42,L=127,N=11,target={H,L,N};
 const v=(k,h)=>k===0?(h===0?0:-Infinity):(P[k-1]?.[h]??-Infinity);
 const split=(k,h)=>{let out=-Infinity;for(let a=0;a<=k;a++)for(let x=0;x<=h;x++)out=Math.max(out,v(a,x)+v(k-a,h-x));return out;};
 const raw=Array.from({length:N},()=>Array(H+1).fill(-Infinity));raw[0][0]=0;
 for(let k=1;k<N;k++)for(let h=0;h<=H;h++)for(let x=0;x<=h;x++)raw[k][h]=Math.max(raw[k][h],raw[k-1][h-x]+cap0[x]);
 const gap=(h,r)=>5+2*h-r,opts=[];
 for(let h=0;h<=H;h++)for(const d of (h%2?[2]:[0,4])){
  const l=5+2*h-d;if(l>=1&&l<=cap0[h]&&l+raw[N-1][H-h]>=L&&l+split(N-1,H-h)>=L)opts.push([h,l]);
 }
 const a=near.makeCatalogue(cap0,opts,true),b=near.makeCatalogue(cap0,opts,false),eq=(x,y)=>JSON.stringify(x)===JSON.stringify(y);
 if(!eq(a.db.map(t=>t.es),b.db.map(t=>t.es))||!eq(a.groups,b.groups))throw Error("literal catalogue");
 const holes=a.groups.filter(g=>gap(g.h,g.l)===4).map(g=>g.h);
 if(!eq(holes,Object.keys(expectedE4).map(Number)))throw Error("hole partition");
 const marks=new Map(),reverseMap=new Map();
 for(const g of a.groups)for(const i of g.ids){
  const key=a.db[i].es.join(",");if(marks.has(key))throw Error("duplicate template");marks.set(key,{i,g});
 }
 for(const g of a.groups)for(const i of g.ids){
  const rev=a.db[i].es.slice().reverse().map(w=>[...w.at(-1)+w.slice(0,-1)].reverse().join(""));
  const p=new Map([...rev[0]].map((c,j)=>[c,"0123456"[j]]));
  const t=marks.get(rev.map(w=>[...w].map(c=>p.get(c)).join("")).join(","));
  if(!t||t.g.h!==g.h||t.g.l!==g.l)throw Error("reflection changes resources");
  reverseMap.set(i,t.i);
 }
 for(const [i,j] of reverseMap)if(reverseMap.get(j)!==i)throw Error("reflection is not involutive");
 const res=[];
 for(const h of label===undefined?holes:[+label]){
  const expected=expectedE4[h];if(!expected)throw Error("unknown hole shard");
  const select=x=>({...x,groups:x.groups.filter(g=>gap(g.h,g.l)!==4||g.h===h).map(g=>({...g,d:gap(g.h,g.l)===4?1:g.h%2?2:0}))});
  const A=select(a),B=select(b),q=[1,2,2,2,2];
  const x=central(A,target,q,P),y=central(B,target,q,P,{literal:true}),fields=z=>[z.depth,z.roots.length,z.nodes];
  if(x.limited||y.limited||x.full||y.full||!eq(x.roots,y.roots)||!eq(fields(x),expected)||!eq(fields(y),expected))throw Error("central splice regression h"+h);
  res.push({hole:h,depth:x.depth,roots:x.roots.length,nodes:x.nodes});
 }
 return res;
}
if(typeof require!=="undefined"&&require.main===module){
 const screen=require("./screen-defect17-complements.js"),sat=require("./verify-residual17-max-link-kernels.js"),near=require("./verify-residual17-near-max-kernel.js"),overlay=require("./verify-defect17-sequence-cap-overlay.js");
 const {central}=require("./verify-residual17-w102-ten-link-o6.js");
 if(!process.argv[2]||!process.argv[3])throw Error("usage: node verify-residual17-w102-ten-link-e4.js capD.txt capD_r.txt [anchor holes]");
 const D=screen.read(process.argv[2],"7a586e78788179679737c6ffa961eb1e7fb00abb"),RX=screen.read(process.argv[3],"11a13730ed6624e7c5708348976bcbb304bada02");
 const table=D.replace(/^R:.*$/m,RX.match(/^R:.*$/m)[0]),{combined}=overlay.deriveAll(table,D,screen,near,sat),{P}=screen.capRows(table);
 for(const [s,p]of Object.entries(combined))for(const [h,v]of Object.entries(p))P[s][h]=Math.min(P[s][h],+h+5*s+v);
 console.log(JSON.stringify(verifyCentralE4(D,P,near,central,process.argv[4])));
}
if(typeof module!=="undefined")module.exports={verifyCentralE4};