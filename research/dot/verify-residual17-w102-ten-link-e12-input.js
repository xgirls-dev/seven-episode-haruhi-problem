"use strict";

const A="0123456",H=42,N=10;
const cls=p=>{const z=p.indexOf("0");return p.slice(z)+p.slice(0,z);};
const rename=(w,p)=>[...w].map(c=>p[+c]).join("");
const encode=p=>[...p].reduce((a,c)=>7*a+Number(c),0);
function perm(p,s,cb){
 if(!s){cb(p);return;}
 for(let j=0;j<s.length;j++)perm(p+s[j],s.slice(0,j)+s.slice(j+1),cb);
}

function makeInput(D,P,near){
 const c0=D.trim().split(/\r?\n/).find(s=>s.startsWith("0:")).split(":")[1].trim().split(/\s+/).map(Number);
 const opts=[];for(let h=0;h<=H;h+=2)if(5+2*h<=c0[h])opts.push([h,5+2*h]);
 const id=new Map();perm("0","123456",w=>id.set(w,id.size));
 const B=Array.from({length:720},(_,i)=>1n<<BigInt(i));
 const runsFor=literal=>{
  const {db,groups}=near.makeCatalogue(c0,opts,!literal),moves=new Map(),poses=new Map();
  const templates=groups.flatMap(g=>g.ids.map(i=>[i,g.h])),marks=new Uint8Array(720),prefix=[0],classes=[];
  const runs=Array.from({length:N+1},()=>[]);
  function next(e){
   if(!moves.has(e)){const a=[];perm(e.slice(4),e.slice(0,4),p=>a.push(p));moves.set(e,a);}
   return moves.get(e);
  }
  function pose(i,p){
   const k=i+":"+p;if(poses.has(k))return poses.get(k);
   const x=db[i],cs=x.es.map(w=>id.get(cls(rename(w,p)))),mask=cs.reduce((m,c)=>m|B[c],0n),end=rename(x.exit,p);
   const q={cs,mask,end};poses.set(k,q);return q;
  }
  function walk(k,h,end,used){
   const covered=literal?[...marks].flatMap((v,j)=>v?[j]:[]):classes.slice().sort((a,b)=>a-b);
   if(covered.length!==6*(5*k+2*h)-h)throw Error("bad run accounting");
   runs[k].push([encode(end),prefix.slice(),covered]);
   if(k===N)return;
   for(const [i,dh] of templates){
    const y=h+dh;if(y>H||prefix.some((x,j)=>5*(k+1-j)+2*(y-x)>(P[k-j]?.[y-x]??-Infinity)))continue;
    for(const p of k?next(end):[A]){
     const q=pose(i,p);if(literal?q.cs.some(j=>marks[j]):Boolean(used&q.mask))continue;
     if(literal)for(const j of q.cs)marks[j]=1;else classes.push(...q.cs);
     prefix.push(y);walk(k+1,y,q.end,literal?0n:used|q.mask);prefix.pop();
     if(literal)for(const j of q.cs)marks[j]=0;else classes.length-=q.cs.length;
    }
   }
  }
  walk(0,0,"",0n);return runs;
 };
 const x=runsFor(false),y=runsFor(true);
 if(JSON.stringify(x)!==JSON.stringify(y))throw Error("run geometries disagree");
 const grid=x.map(r=>r.length);
 if(JSON.stringify(grid)!==JSON.stringify([1,3,18,75,256,613,1293,2292,3172,4408,3776]))throw Error("run counts");
 const values=[],add=t=>values.push(Number.isSafeInteger(t)?t:-99999);
 for(let h=0;h<=H;h++)add(c0[h]);
 for(let j=0;j<=N;j++)for(let h=0;h<=H;h++)add(P[j]?.[h]);
 for(const g of x){add(g.length);for(const [end,p,b]of g){add(end);add(p.length);add(b.length);p.forEach(add);b.forEach(add);}}
 const data=Buffer.allocUnsafe(4*values.length);values.forEach((v,i)=>data.writeInt32LE(v,4*i));
 return {grid,data};
}
if(require.main===module){
 const fs=require("node:fs"),crypto=require("node:crypto");
 const screen=require("./screen-defect17-complements.js"),sat=require("./verify-residual17-max-link-kernels.js"),near=require("./verify-residual17-near-max-kernel.js"),overlay=require("./verify-defect17-sequence-cap-overlay.js");
 if(!process.argv[2]||!process.argv[3]||!process.argv[4])throw Error("usage: node verify-residual17-w102-ten-link-e12-input.js capD.txt capD_r.txt output.bin");
 const D=screen.read(process.argv[2],"7a586e78788179679737c6ffa961eb1e7fb00abb"),RX=screen.read(process.argv[3],"11a13730ed6624e7c5708348976bcbb304bada02");
 const table=D.replace(/^R:.*$/m,RX.match(/^R:.*$/m)[0]),{combined}=overlay.deriveAll(table,D,screen,near,sat),{P}=screen.capRows(table);
 for(const [s,p]of Object.entries(combined))for(const [h,v]of Object.entries(p))P[s][h]=Math.min(P[s][h],+h+5*s+v);
 const {grid,data}=makeInput(D,P,near);
 fs.writeFileSync(process.argv[4],data);
 console.log(JSON.stringify({grid,sha256:crypto.createHash("sha256").update(data).digest("hex")}));
}
module.exports={makeInput};
