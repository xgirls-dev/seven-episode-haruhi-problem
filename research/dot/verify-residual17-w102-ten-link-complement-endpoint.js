"use strict";

// Defer the high-shortfall chain. Reversal puts an endpoint occurrence last.
const A="0123456",H=42,R=127,zeroChains=10;
const canonical=p=>{const j=p.indexOf("0");return p.slice(j)+p.slice(0,j);};
const inverse=p=>p.at(-1)+p.slice(0,-1);
const tau=p=>p.slice(1,-1)+p[0]+p.at(-1);
const rename=(w,p)=>[...w].map(x=>p[+x]).join("");
function permutations(p,s,fn){
 if(!s){fn(p);return;}
 for(let j=0;j<s.length;j++)permutations(p+s[j],s.slice(0,j)+s.slice(j+1),fn);
}
function verifyEndpoint(D,P,near,shortfall=11,step=1,lowOdd=false){
 const outside=12-shortfall;
 if(!Number.isInteger(shortfall)||shortfall<1||shortfall>12||!Number.isInteger(step)||step<1||outside%step||lowOdd&&outside!==step)throw Error("bad shortfall parameters");
 const c0=D.trim().split(/\r?\n/).find(x=>x.startsWith("0:")).split(":")[1].trim().split(/\s+/).map(Number);
 const options=[];
 if(lowOdd){for(let h=0;h<=H;h++){const d=(h%2)*step;if(5+2*h-d<=c0[h])options.push([h,5+2*h-d]);}}
 else for(let d=0;d<=(outside?step:0);d+=step)for(let h=0;h<=H;h+=2)if(5+2*h-d<=c0[h])options.push([h,5+2*h-d]);
 const ps=[],rank=new Map(),id=new Map();
 permutations("",A,p=>{rank.set(p,ps.length);ps.push(p);if(p.startsWith("0"))id.set(p,id.size);});
 const cls=ps.map(p=>id.get(canonical(p))),next=ps.map(p=>rank.get(tau(p))),inv=ps.map(p=>rank.get(inverse(p)));
 const seam=w=>ps.map(p=>{const q=[];permutations(p.slice(w),p.slice(0,w),s=>q.push(rank.get(s)));return q;});
 const j3=seam(3),j4=seam(4),bit=Array.from({length:720},(_,i)=>1n<<BigInt(i));
 function walk(literal){
  const {db,groups}=near.makeCatalogue(c0,options,!literal),templates=groups.flatMap(g=>g.ids.map(i=>[i,g.h,5+2*g.h-g.l]));
  const marks=new Uint8Array(720),H0=[0],D0=[0],HC=[0],prefixDepth=Array(11).fill(0),counts={eligible:0,missingNodes:0,maximum:0,full:0};
  const geometry=new Map(),cap=(k,h,r)=>h>=0&&r<=(P[k-1]?.[h]??-Infinity);
  function g(i,p){
   const k=i+":"+p;if(geometry.has(k))return geometry.get(k);
   const q=db[i],word=ps[p],indices=q.es.map(w=>id.get(canonical(rename(w,word)))),mask=indices.reduce((a,b)=>a|bit[b],0n);
   const x={indices,mask,exit:rank.get(rename(q.exit,word))};geometry.set(k,x);return x;
  }
  function fill(exit,H1,L1,covered){
   const old=counts.missingNodes;
   function enter(start,h,r,used){
    counts.missingNodes++;let p=start,list=[],local=used,at=L1-r+1;
    for(let t=1;t<=6;t++,p=next[p]){
     const k=cls[p];if(literal?marks[k]:Boolean(local&bit[k]))break;
     if(literal){list.push(k);marks[k]=1;}else local|=bit[k];
     const hr=h-(6-t),lr=r-1;
     if(hr<0||hr>5*lr||lr>(c0[hr]??-Infinity))continue;
     const prefix=H1-hr;
     if(HC.some((h,i)=>at-i>(c0[prefix-h]??-Infinity)))continue;
     if(!lr){if(hr===0&&t===6-h)counts.full++;continue;}
     HC.push(prefix);
     for(const q of j3[inv[p]])if(literal?!marks[cls[q]]:!(local&bit[cls[q]]))enter(q,hr,lr,local);
     HC.pop();
    }
    if(literal)for(const k of list)marks[k]=0;
   }
   for(const p of j4[exit])if(literal?!marks[cls[p]]:!(covered&bit[cls[p]]))enter(p,H1,L1,covered);
   counts.maximum=Math.max(counts.maximum,counts.missingNodes-old);
  }
  function run(k,h,d,exit,used){
   prefixDepth[k]++;
   if(k===zeroChains){
    if(d!==outside)return;
    const H1=H-h,L1=R-(5*k+2*h-d);
    if(L1!==5+2*H1-shortfall)throw Error("bad resources");
    if(L1<=0||L1>(c0[H1]??-Infinity)||H0.some((u,j)=>!cap(k-j+1,H-u,R-(5*j+2*u-D0[j]))))return;
    counts.eligible++;fill(exit,H1,L1,used);return;
   }
   for(const [i,dh,dd] of templates){
    const z=d+dd;if(z>outside||dd!==0&&dd!==step)continue;
    const y=h+dh;
    if(y>H||H0.some((u,j)=>!cap(k+1-j,y-u,5*(k+1-j)+2*(y-u)-(z-D0[j]))))continue;
    for(const p of k?j4[exit]:[rank.get(A)]){
     const s=g(i,p);if(literal?s.indices.some(x=>marks[x]):Boolean(s.mask&used))continue;
     if(literal)for(const x of s.indices)marks[x]=1;
     H0.push(y);D0.push(z);run(k+1,y,z,s.exit,literal?0n:used|s.mask);H0.pop();D0.pop();
     if(literal)for(const x of s.indices)marks[x]=0;
    }
   }
  }
  run(0,0,0,rank.get(A),0n);
  return {templates:templates.length,prefixDepth,...counts};
 }
 const x=walk(false),y=walk(true);
 if(JSON.stringify(x)!==JSON.stringify(y)||x.full)throw Error("endpoint replays disagree or found a completion");
 return x;
}
if(require.main===module){
 const screen=require("./screen-defect17-complements.js"),sat=require("./verify-residual17-max-link-kernels.js"),near=require("./verify-residual17-near-max-kernel.js"),overlay=require("./verify-defect17-sequence-cap-overlay.js");
 const [dPath,rPath,gap,step,parity]=process.argv.slice(2);
 if(!dPath||!rPath||!gap||!step||parity!==undefined&&parity!=="odd")throw Error("usage: node ENDPOINT.js capD.txt capD_r.txt gap low-step [odd]");
 const D=screen.read(dPath,"7a586e78788179679737c6ffa961eb1e7fb00abb"),RX=screen.read(rPath,"11a13730ed6624e7c5708348976bcbb304bada02");
 const table=D.replace(/^R:.*$/m,RX.match(/^R:.*$/m)[0]),{combined}=overlay.deriveAll(table,D,screen,near,sat),{P}=screen.capRows(table);
 for(const [s,p]of Object.entries(combined))for(const [h,v]of Object.entries(p))P[s][h]=Math.min(P[s][h],+h+5*s+v);
 console.log(JSON.stringify(verifyEndpoint(D,P,near,+gap,+step,parity==="odd")));
}
module.exports={verifyEndpoint};
