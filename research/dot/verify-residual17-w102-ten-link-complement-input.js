"use strict";

const A="0123456",H=42,N=10;
const cls=p=>{const z=p.indexOf("0");return p.slice(z)+p.slice(0,z);};
const rename=(w,p)=>[...w].map(c=>p[+c]).join("");
const encode=p=>[...p].reduce((a,c)=>7*a+Number(c),0);
function perm(p,s,cb){
 if(!s){cb(p);return;}
 for(let j=0;j<s.length;j++)perm(p+s[j],s.slice(0,j)+s.slice(j+1),cb);
}

function makeInput(D,P,near,gap=11,step=1,literal=false,lowOdd=false){
 const outside=12-gap;
 if(!Number.isInteger(gap)||gap<1||gap>12||!Number.isInteger(step)||step<1||outside%step||lowOdd&&outside!==step)throw Error("bad shortfall parameters");
 const c0=D.trim().split(/\r?\n/).find(s=>s.startsWith("0:")).split(":")[1].trim().split(/\s+/).map(Number);
 const opts=[];
 for(let h=0;h<=H;h+=lowOdd?1:2){
  const first=lowOdd?(h%2)*step:0,last=lowOdd?first:outside?step:0;
  for(let d=first;d<=last;d+=step)if(5+2*h-d<=c0[h])opts.push([h,5+2*h-d]);
 }
 const id=new Map();perm("0","123456",w=>id.set(w,id.size));
 const B=Array.from({length:720},(_,i)=>1n<<BigInt(i));
 const runsFor=literal=>{
  const {db,groups}=near.makeCatalogue(c0,opts,!literal),moves=new Map(),poses=new Map();
  const templates=groups.flatMap(g=>g.ids.map(i=>[i,g.h,5+2*g.h-g.l])),marks=new Uint8Array(720),prefix=[0],debts=[0],classes=[];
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
  function walk(k,h,d,end,used){
   const covered=literal?[...marks].flatMap((v,j)=>v?[j]:[]):classes.slice().sort((a,b)=>a-b);
   if(covered.length!==6*(5*k+2*h-d)-h)throw Error("bad run accounting");
   runs[k].push([encode(end),prefix.slice(),debts.slice(),covered]);
   if(k===N)return;
   for(const [i,dh,dd] of templates){
    const z=d+dd;if(z>outside||dd!==0&&dd!==step)continue;
    const y=h+dh;if(y>H||prefix.some((x,j)=>5*(k+1-j)+2*(y-x)-(z-debts[j])>(P[k-j]?.[y-x]??-Infinity)))continue;
    for(const p of k?next(end):[A]){
     const q=pose(i,p);if(literal?q.cs.some(j=>marks[j]):Boolean(used&q.mask))continue;
     if(literal)for(const j of q.cs)marks[j]=1;else classes.push(...q.cs);
     prefix.push(y);debts.push(z);walk(k+1,y,z,q.end,literal?0n:used|q.mask);prefix.pop();debts.pop();
     if(literal)for(const j of q.cs)marks[j]=0;else classes.length-=q.cs.length;
    }
   }
  }
  walk(0,0,0,"",0n);return runs;
 };
 const x=runsFor(literal);
 const grid=x.map(r=>r.length);

 let length=(N+2)*(H+1)+x.length;
 for(const g of x)for(const [,p,d,b]of g)length+=3+p.length+d.length+b.length;
 const data=Buffer.allocUnsafe(4*length);let j=0;
 const add=v=>{data.writeInt32LE(Number.isSafeInteger(v)?v:-99999,4*j++);};
 for(let h=0;h<=H;h++)add(c0[h]);
 for(let k=0;k<=N;k++)for(let h=0;h<=H;h++)add(P[k]?.[h]);
 for(const g of x){add(g.length);for(const [end,p,d,b]of g){add(end);add(p.length);add(b.length);p.forEach(add);d.forEach(add);b.forEach(add);}}
 if(j!==length)throw Error("binary length");
 return {grid,data};
}
if(require.main===module){
 const fs=require("node:fs"),crypto=require("node:crypto");
 const screen=require("./screen-defect17-complements.js"),sat=require("./verify-residual17-max-link-kernels.js"),near=require("./verify-residual17-near-max-kernel.js"),overlay=require("./verify-defect17-sequence-cap-overlay.js");
 const [dPath,rPath,out,gap,step,mode,parity]=process.argv.slice(2);
 if(!dPath||!rPath||!out||!gap||!step||!["bits","literal"].includes(mode)||parity!==undefined&&parity!=="odd")throw Error("usage: node INPUT.js capD.txt capD_r.txt output.bin gap low-step bits|literal [odd]");
 const D=screen.read(dPath,"7a586e78788179679737c6ffa961eb1e7fb00abb"),RX=screen.read(rPath,"11a13730ed6624e7c5708348976bcbb304bada02");
 const table=D.replace(/^R:.*$/m,RX.match(/^R:.*$/m)[0]),{combined}=overlay.deriveAll(table,D,screen,near,sat),{P}=screen.capRows(table);
 for(const [s,p]of Object.entries(combined))for(const [h,v]of Object.entries(p))P[s][h]=Math.min(P[s][h],+h+5*s+v);
 const {grid,data}=makeInput(D,P,near,+gap,+step,mode==="literal",parity==="odd");
 fs.writeFileSync(out,data);
 console.log(JSON.stringify({grid,sha256:crypto.createHash("sha256").update(data).digest("hex")}));
}
module.exports={makeInput};
