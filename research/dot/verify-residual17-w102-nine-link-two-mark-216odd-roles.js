"use strict";
const assert=require("node:assert/strict"),fs=require("node:fs"),crypto=require("node:crypto");
const prev=require("./verify-defect17-exact-shortfall.js"),budget=require("./defect17-shortfall-budget34.json").overlay["4"];
const [grid,capFile,rxFile,out,mode]=process.argv.slice(2);
assert.ok(mode==="bits"||mode==="literal");
const raw=fs.readFileSync(grid);
assert.equal(crypto.createHash("sha256").update(raw).digest("hex"),"9e8566acdd54810ee1efb2bf4cc710a7163033b755bb5ecbb185f536aa603cd8");
const {scope}=prev.prepare(capFile,rxFile);
const rows=Array.from({length:11},(_,s)=>Array.from({length:49},(_,h)=>scope.P[s]?.[h]??-99999));
for(const [s,h,a,b]of budget.drops)if(s<=10&&h<=48){assert.equal(rows[s][h],a);rows[s][h]=b;}
const text=raw.toString("utf8").trimEnd().split("\n").slice(12);
const zero=[];
for(const line of text){
 const [hs,ds,e,ns,...seq]=line.split(" ");
 const h=+hs,d=+ds,n=+ns;if(!((!d&&!(h%2))||(d===2&&h%2===1)))continue;
 assert.equal(n,30+11*h-6*d);assert.equal(n,seq.length);
 zero.push({h,d,e,seq});
}
assert.deepEqual(zero.filter(z=>!z.d).map(z=>z.h),[0,2,4]);assert.equal(zero.length,12);
const all=[];function build(p,s){if(!s){all.push(p);return;}for(let i=0;i<s.length;i++)build(p+s[i],s.slice(0,i)+s.slice(i+1));}
build("","0123456");
const norm=s=>s.slice(s.indexOf("0"))+s.slice(0,s.indexOf("0")),A=all.filter(s=>s[0]==="0"),id=new Map(A.map((s,i)=>[s,i]));
const map=(s,p)=>[...s].map(k=>p[+k]).join("");
const powers=A.map((_,i)=>1n<<BigInt(i));
const by=Array.from({length:10},()=>[]);
const f=new Map();
for(const p of all){
 const t=p.slice(0,3);
 if(!f.has(t))f.set(t,[]);
 f.get(t).push(p);
}
const embeds=new Map();
for(const t of zero)embeds.set(t,new Map(all.map(p=>{
 const seq=t.seq.map(q=>id.get(norm(map(q,p))));assert.equal(new Set(seq).size,seq.length);
 return [p,{e:map(t.e,p),seq,mask:seq.reduce((a,c)=>a|powers[c],0n)}];
})));
const occupied=new Uint8Array(720);
function emit(k,e,hh,dd,mask){
 by[k].push({e,hh,dd,bits:mask});
 if(k===9)return;
 for(const t of zero){
 const H=hh.at(-1)+t.h,D=dd.at(-1)+t.d;
 if(D>2||H>48)continue;
 let valid=true;
 for(let j=0;j<=k;j++)if(5*(k+1-j)+2*(H-hh[j])-D+dd[j]>rows[k-j][H-hh[j]]){valid=false;break;}
 if(!valid)continue;
 for(const a of k?f.get(e.slice(4)):["0123456"]){
  const q=embeds.get(t).get(a);
  if(mode==="literal"?q.seq.some(i=>occupied[i]):(q.mask&mask)!==0n)continue;
  if(mode==="literal")for(const c of q.seq)occupied[c]=1;
  emit(k+1,q.e,[...hh,H],[...dd,D],mask|q.mask);
  if(mode==="literal")for(const c of q.seq)occupied[c]=0;
 }
 }
}
emit(0,"0123456",[0],[0],0n);
const enc=s=>[...s].reduce((a,c)=>7*a+ +c,0);
fs.mkdirSync(out,{recursive:true});
for(let s=0;s<=9;s++){
 const r=9-s,vals=[0x524f4c31,s,16,-502,by[s].length,by[r].length,...rows[0],...rows.flat()];
 for(const n of [s,r]){
  vals.push(by[n].length);
  for(const z of by[n]){
   vals.push(enc(z.e),z.hh.length,30*n+11*z.hh.at(-1)-6*z.dd.at(-1),...z.hh,...z.dd);
   for(let k=0;k<24;k++)vals.push(Number((z.bits>>BigInt(32*k))&0xffffffffn));
  }
 }
 const b=Buffer.alloc(vals.length*4);for(let j=0;j<vals.length;j++)b.writeUInt32LE(vals[j]>>>0,j*4);
 fs.writeFileSync(out+"/"+s+".bin",b);
 console.log(s,by[s].length,by[r].length,crypto.createHash("sha256").update(b).digest("hex"));
}
