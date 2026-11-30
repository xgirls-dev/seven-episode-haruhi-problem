"use strict";
const ABC="0123456";const cls=p=>{const x=p.indexOf("0");return p.slice(x)+p.slice(0,x);};const rename=(e,p)=>[...e].map(c=>p[+c]).join("");
function permutations(p,t,cb){if(!t){cb(p);return;}for(let j=0;j<t.length;j++)permutations(p+t[j],t.slice(0,j)+t.slice(j+1),cb);}
function weight(a,b){for(let j=1;j<=7;j++)if(a.slice(j)===b.slice(0,7-j))return j;}
function successors(a,w){const out=[];permutations(a.slice(w),a.slice(0,w),p=>{if(weight(a,p)!==w)throw Error("bad seam");out.push(p);});return out;}

function central({db,groups},{H,L,N},initial,rows,{ms=Infinity,mirror=true,literal=false,tripleRoles=false,earliest=false,mirrorFrame=false,anchorCut=false,quotient=false}={}){
 const A="0123456",maps=new Map(),mask=new Map(),R=new Map(),F=new Map(),C=new Map(),joints=new Map(),pc=new Map(),sc=new Map();
 if(quotient)groups=groups.map(g=>{
  const keep=new Set(),ids=g.ids.filter(i=>{
   const t=db[i],classes=t.es.map(cls).sort();if(t.es[0]!==A||new Set(classes).size!==6*g.l-g.h)throw Error("nonliteral quotient input");
   const signature=t.exit+":"+classes.join(",");if(keep.has(signature))return false;keep.add(signature);return true;
  });return {...g,ids};
 });
 const classes=[],rank=new Map();permutations("0","123456",p=>{rank.set(p,classes.length);classes.push(p);});
 const indices=db.map(t=>t.es.map(w=>rank.get(cls(w)))),ones=classes.map((_,i)=>1n<<BigInt(i));
 const types=Math.max(0,...initial),gap=Array(types+1).fill(null),shifts=Array.from({length:types+1},(_,i)=>3*Math.max(0,i-1)),rad=2**(3*types);
 if(types>8)throw Error("quota encoding");
 gap[0]=0;
 for(const g of groups){const w=5+2*g.h-g.l;if(gap[g.d]!==null&&gap[g.d]!==w)throw Error("quota weight");gap[g.d]=w;}
 if(!initial.includes(1)||new Set(initial).size!==types||initial.some(d=>initial.filter(x=>x===d).length>7))throw Error("invalid quotas");
 if(anchorCut&&!mirror)throw Error("anchor cutoff requires reversal");
 if(mirrorFrame&&(!earliest||!mirror))throw Error("frame needs earliest and reversal");
 let anchorIndex=0;
 const q0=initial.reduce((s,i)=>s+(1<<shifts[i]),0);
 const has=(q,d)=>d===0||((q>>shifts[d])&7)>0,pay=(q,d)=>d===0?q:q-(1<<shifts[d]);
 function row(k,h,q){let z=5*k+2*h;for(let d=1;d<=types;d++)z-=((q>>shifts[d])&7)*(gap[d]??0);return z;}
 function cap(k,h,r){return k===0?h===0&&r===0:h>=0&&r<=rows[k-1]?.[h];}
 function possible(k,h,q){
  if(!cap(k,h,row(k,h,q)))return false;
  if(!k)return h===0&&q===0;
  const key=(k*(H+1)+h)*rad+q;
  if(!pc.has(key))pc.set(key,groups.some(g=>has(q,g.d)&&possible(k-1,h-g.h,pay(q,g.d))));
  return pc.get(key);
 }
 function subquotas(q){
  if(C.has(q))return C.get(q);
  let a=[0];for(let i=1;i<=types;i++){const old=a,n=(q>>shifts[i])&7,b=1<<shifts[i];a=[];for(const s of old)for(let j=0;j<=n;j++)a.push(s+j*b);}
  C.set(q,a);return a;
 }
 function sides(u,v,h,q){
  if(h<0||mirrorFrame&&((q>>shifts[1])&7)>Math.max(0,v-anchorIndex))return false;if(!u)return possible(v,h,q);if(!v)return (!earliest||!has(q,1))&&possible(u,h,q);
  const key=((u*(N+1)+v)*(H+1)+h)*rad+q;
  if(sc.has(key))return sc.get(key);
  for(const a of subquotas(q))if(!earliest||!has(a,1))for(let x=0;x<=h;x++)if(possible(u,x,a)&&possible(v,h-x,q-a)){sc.set(key,true);return true;}
  sc.set(key,false);return false;
 }
 function shape(i,p){
  const key=i+":"+p;if(mask.has(key))return mask.get(key);
  if(!maps.has(p))maps.set(p,Uint16Array.from(classes,w=>rank.get(cls(rename(w,p)))));
  const m=maps.get(p);let b;if(literal)b=Uint16Array.from(indices[i],x=>m[x]);else{b=0n;for(const x of indices[i])b|=ones[m[x]];}
  if(mask.size>180000)mask.clear();mask.set(key,b);return b;
 }
 function inverseRename(w,a){const p=[];for(let i=0;i<7;i++)p[+w[i]]=a[i];return p.join("");}
 if(row(N,H,q0)!==L)throw Error("wrong target resources");
 const predecessors=[];permutations("",A.slice(3),p=>{const a=p+A.slice(0,3);if(weight(a,A)===4)predecessors.push(a);});
 function compatible(dir,a,i){
  const key=dir+":"+a+":"+i;if(joints.has(key))return joints.get(key);
  const target=shape(a,A),mark=literal?new Set(target):null;let options;
  if(dir<0)options=predecessors.map(p=>inverseRename(db[i].exit,p));
  else {if(!R.has(db[a].exit))R.set(db[a].exit,successors(db[a].exit,4));options=R.get(db[a].exit);}
  options=options.filter(p=>{const b=shape(i,p);return literal?b.every(x=>!mark.has(x)):(target&b)===0n;});joints.set(key,options);return options;
 }
 let roles=null;
 if(tripleRoles){
  if(N<3)throw Error("triple bound requires at least three chains");
   roles=new Uint8Array(db.length);
   for(const g of groups){
    if(!has(q0,g.d))continue;
    const q=pay(q0,g.d);
    for(const middle of g.ids){
     const left=[],right=[];
     for(const k of groups)if(has(q,k.d)&&cap(2,g.h+k.h,g.l+k.l)){
      for(const i of k.ids){
       for(const p of compatible(-1,middle,i)){const b=shape(i,p);left.push({i,k,b,mark:literal?new Set(b):null});}
       for(const p of compatible(1,middle,i))right.push({i,k,b:shape(i,p)});
      }
     }
     for(const a of left)for(const b of right){
      if(!has(pay(q,a.k.d),b.k.d)||Number(!g.d)+Number(!a.k.d)+Number(!b.k.d)>N-initial.length)continue;
      if(((roles[a.i]&1)&&(roles[middle]&2)&&(roles[b.i]&4))||!cap(3,g.h+a.k.h+b.k.h,g.l+a.k.l+b.k.l))continue;
      if(literal?b.b.some(i=>a.mark.has(i)):Boolean(a.b&b.b))continue;
      roles[a.i]|=1;roles[middle]|=2;roles[b.i]|=4;
     }
    }
   }
  groups=groups.map(g=>({...g,ids:g.ids.filter(i=>roles[i])})).filter(g=>g.ids.length);
 }
 const posFits=(i,k)=>!roles||Boolean(roles[i]&(k===0?1:k===N-1?4:2));
 const list=[],depth=Array(N+1).fill(0),roots=[],t0=Date.now();let full=0,nodes=0,limited=false;const usedLiteral=new Uint8Array(720);
 function interval(g,left){
  let h=g.h,r=g.l;
  if(!cap(1,h,r))return false;
  for(let k=0;k<list.length;k++){const x=list[left?k:list.length-1-k];h+=x.h;r+=x.l;if(!cap(k+2,h,r))return false;}
  return true;
 }
 function go(u,v,h,r,q,li,lp,ri,rp,used){
  if(++nodes%4096===0&&Date.now()-t0>ms)limited=true;
  if(limited)return;
  depth[list.length]++;
  if(!u&&!v){if(q||h||r)throw Error("bad terminal");full++;return;}
  const left=u>0&&(v===0||u<=v),nextU=u-(left?1:0),nextV=v-(left?0:1),dir=left?-1:1;
  const i0=left?li:ri,p0=left?lp:rp;
  for(const g of groups){
   if((earliest&&left&&g.d===1)||!has(q,g.d)||g.h>h||g.l>r||!interval(g,left))continue;
   if((left?u:v)===1&&!cap(N-1,H-g.h,L-g.l))continue;
   const q2=pay(q,g.d);if(!sides(nextU,nextV,h-g.h,q2))continue;
   for(const i of g.ids)if(posFits(i,left?u-1:N-v))for(const z of compatible(dir,i0,i)){
    const p=rename(z,p0),b=shape(i,p);
    if(literal){if(b.some(i=>usedLiteral[i]))continue;for(const i of b)usedLiteral[i]=1;}else if(b&used)continue;
    if(left)list.unshift(g);else list.push(g);
    go(nextU,nextV,h-g.h,r-g.l,q2,left?i:li,left?p:lp,left?ri:i,left?rp:p,literal?0n:used|b);
    if(literal)for(const i of b)usedLiteral[i]=0;
    if(left)list.shift();else list.pop();
    if(limited)return;
   }
  }
 }
 for(const g of groups)if(g.d===1)for(let u=0;u<(mirror?(anchorCut?Math.floor((N-initial.filter(t=>t===1).length)/2)+1:Math.ceil(N/2)):N);u++){
  anchorIndex=u;const v=N-1-u,q=pay(q0,1);
  if((!u||!v)&&!cap(N-1,H-g.h,L-g.l))continue;
  if(!sides(u,v,H-g.h,q))continue;
  for(const i of g.ids){
   if(!posFits(i,u))continue;
   roots.push([i,u]);list.push(g);const b=shape(i,A);if(literal)for(const i of b)usedLiteral[i]=1;
    go(u,v,H-g.h,L-g.l,q,i,A,i,A,literal?0n:b);
    if(literal)for(const i of b)usedLiteral[i]=0;list.pop();
   if(limited)return {full,nodes,roots,depth,limited,ms:Date.now()-t0};
  }
 }
 return {full,nodes,roots,depth,limited,ms:Date.now()-t0};
}
const expectedO6={
  "1": [
    [
      0,
      5,
      230,
      1028,
      1324,
      275,
      26,
      0,
      0,
      0,
      0,
      0
    ],
    5,
    2888
  ],
  "3": [
    [
      0,
      174,
      5307,
      27177,
      31041,
      7792,
      331,
      4,
      0,
      0,
      0,
      0
    ],
    174,
    71826
  ],
  "5": [
    [
      0,
      894,
      19258,
      124661,
      184895,
      47174,
      2780,
      130,
      38,
      0,
      0,
      0
    ],
    894,
    379830
  ],
  "7": [
    [
      0,
      2208,
      38124,
      223344,
      476967,
      204547,
      25951,
      992,
      152,
      0,
      0,
      0
    ],
    2208,
    972285
  ],
  "9": [
    [
      0,
      3354,
      43572,
      239076,
      701325,
      507323,
      72066,
      2094,
      78,
      0,
      0,
      0
    ],
    3354,
    1568888
  ],
  "11": [
    [
      0,
      3816,
      39510,
      196103,
      546523,
      582201,
      127782,
      4256,
      88,
      0,
      0,
      0
    ],
    3816,
    1500279
  ],
  "13": [
    [
      0,
      3156,
      27696,
      114769,
      295454,
      478988,
      146294,
      3998,
      325,
      0,
      0,
      0
    ],
    3156,
    1070680
  ],
  "15": [
    [
      0,
      1980,
      11904,
      46123,
      114996,
      185643,
      114664,
      5234,
      374,
      0,
      0,
      0
    ],
    1980,
    480918
  ],
  "17": [
    [
      0,
      1068,
      6498,
      20628,
      43504,
      71366,
      64604,
      6160,
      136,
      0,
      0,
      0
    ],
    1068,
    213964
  ],
  "19": [
    [
      0,
      372,
      1266,
      2940,
      6488,
      8976,
      8064,
      1040,
      224,
      0,
      0,
      0
    ],
    372,
    29370
  ],
  "21": [
    [
      0,
      84,
      168,
      432,
      880,
      1632,
      2896,
      2752,
      384,
      0,
      0,
      0
    ],
    84,
    9228
  ]
};
function verifyCentralO6(D,P,near,label){
 const cap0=D.trim().split(/\r?\n/).find(x=>x.startsWith("0:")).split(":")[1].trim().split(/\s+/).map(Number);
 const H=42,L=127,N=11,target={H,L,N};
 const v=(k,h)=>k===0?(h===0?0:-Infinity):(P[k-1]?.[h]??-Infinity);
 const split=(k,h)=>{let out=-Infinity;for(let a=0;a<=k;a++)for(let x=0;x<=h;x++)out=Math.max(out,v(a,x)+v(k-a,h-x));return out;};
 const raw=Array.from({length:N},()=>Array(H+1).fill(-Infinity));raw[0][0]=0;
 for(let k=1;k<N;k++)for(let h=0;h<=H;h++)for(let x=0;x<=h;x++)raw[k][h]=Math.max(raw[k][h],raw[k-1][h-x]+cap0[x]);
 const gap=(h,r)=>5+2*h-r,opts=[];
 for(let h=0;h<=H;h++)for(const d of (h%2?[2,6]:[0])){
  const l=5+2*h-d;if(l>=1&&l<=cap0[h]&&l+raw[N-1][H-h]>=L&&l+split(N-1,H-h)>=L)opts.push([h,l]);
 }
 const a=near.makeCatalogue(cap0,opts,true),b=near.makeCatalogue(cap0,opts,false),eq=(x,y)=>JSON.stringify(x)===JSON.stringify(y);
 if(!eq(a.db.map(t=>t.es),b.db.map(t=>t.es))||!eq(a.groups,b.groups))throw Error("literal catalogue");
 const holes=a.groups.filter(g=>gap(g.h,g.l)===6).map(g=>g.h);
 if(!eq(holes,Object.keys(expectedO6).map(Number)))throw Error("hole partition");
 const marks=new Map(),reverseMap=new Map();
 for(const g of a.groups)for(const i of g.ids){
  const key=a.db[i].es.join(",");if(marks.has(key))throw Error("duplicate template");marks.set(key,{i,g});
 }
 for(const g of a.groups)for(const i of g.ids){
  const rev=a.db[i].es.slice().reverse().map(w=>[...w.at(-1)+w.slice(0,-1)].reverse().join(""));
  const p=new Map([...rev[0]].map((c,j)=>[c,ABC[j]]));
  const t=marks.get(rev.map(w=>[...w].map(c=>p.get(c)).join("")).join(","));
  if(!t||t.g.h!==g.h||t.g.l!==g.l)throw Error("reflection changes resources");
  reverseMap.set(i,t.i);
 }
 for(const [i,j] of reverseMap)if(reverseMap.get(j)!==i)throw Error("reflection is not involutive");
 const res=[];
 for(const h of label===undefined?holes:[+label]){
  const expected=expectedO6[h];if(!expected)throw Error("unknown hole shard");
  const select=x=>({...x,groups:x.groups.filter(g=>gap(g.h,g.l)!==6||g.h===h).map(g=>({...g,d:gap(g.h,g.l)===6?1:g.h%2?2:0}))});
  const A=select(a),B=select(b),q=[1,2,2,2];
  const x=central(A,target,q,P),y=central(B,target,q,P,{literal:true}),fields=z=>[z.depth,z.roots.length,z.nodes];
  if(x.limited||y.limited||x.full||y.full||!eq(x.roots,y.roots)||!eq(fields(x),expected)||!eq(fields(y),expected))throw Error("central splice regression h"+h);
  res.push({hole:h,depth:x.depth,roots:x.roots.length,nodes:x.nodes});
 }
 return res;
}
if(typeof require!=="undefined"&&require.main===module){
 const screen=require("./screen-defect17-complements.js"),sat=require("./verify-residual17-max-link-kernels.js"),near=require("./verify-residual17-near-max-kernel.js"),overlay=require("./verify-defect17-sequence-cap-overlay.js");
 if(!process.argv[2]||!process.argv[3])throw Error("usage: node verify-residual17-w102-ten-link-o6.js capD.txt capD_r.txt [anchor holes]");
 const D=screen.read(process.argv[2],"7a586e78788179679737c6ffa961eb1e7fb00abb"),RX=screen.read(process.argv[3],"11a13730ed6624e7c5708348976bcbb304bada02");
 const table=D.replace(/^R:.*$/m,RX.match(/^R:.*$/m)[0]),{combined}=overlay.deriveAll(table,D,screen,near,sat),{P}=screen.capRows(table);
 for(const [s,p]of Object.entries(combined))for(const [h,v]of Object.entries(p))P[s][h]=Math.min(P[s][h],+h+5*s+v);
 console.log(JSON.stringify(verifyCentralO6(D,P,near,process.argv[4])));
}
if(typeof module!=="undefined")module.exports={central,verifyCentralO6};