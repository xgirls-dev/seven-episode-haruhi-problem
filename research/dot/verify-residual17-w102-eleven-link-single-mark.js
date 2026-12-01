"use strict";
const fs=require("node:fs"),crypto=require("node:crypto"),assert=require("node:assert/strict");
const [grid,capFile,ds,mode,loArg="0",hiArg="12"]=process.argv.slice(2);
const d=+ds,lo=+loArg,hi=+hiArg;
assert.equal(d,6);assert.ok(mode==="bits"||mode==="literal");
assert.ok(Number.isInteger(lo)&&Number.isInteger(hi)&&0<=lo&&lo<=hi&&hi<=12);
const raw=fs.readFileSync(grid);
assert.equal(crypto.createHash("sha256").update(raw).digest("hex"),"9e8566acdd54810ee1efb2bf4cc710a7163033b755bb5ecbb185f536aa603cd8");
const lines=raw.toString("utf8").trimEnd().split("\n");
assert.equal(lines.length,25125+12);
const perms=[];
function generate(a,b){if(!b.length){perms.push(a);return;}for(let i=0;i<b.length;i++)generate(a+b[i],b.slice(0,i)+b.slice(i+1));}
generate("","0123456");
const cls=s=>s.slice(s.indexOf("0"))+s.slice(0,s.indexOf("0"));
const C=perms.filter(p=>p[0]==="0"),CId=new Map(C.map((p,i)=>[p,i]));
const PId=new Map(perms.map((p,i)=>[p,i]));
const rename=(s,p)=>Array.from(s,c=>p[+c]).join("");
const inverse=p=>Array.from(p,(_,i)=>p.indexOf(String(i))).join("");
const pow=C.map((_,i)=>1n<<BigInt(i)),full=(1n<<720n)-1n;
const maps=perms.map(p=>Uint16Array.from(C,q=>CId.get(cls(rename(q,p)))));
const suffixLink=perms.map(e=>perms.flatMap((p,k)=>p.slice(0,3)===e.slice(4)?[k]:[]));
assert.ok(suffixLink.every(x=>x.length===24));
const types=[];
for(const row of lines.slice(12)){
 const [h0,z0,exit,n,...seq]=row.split(" "),h=+h0,z=+z0;
 if((z!==0&&z!==d)||h%2)continue;
 const footprint=seq.map(q=>CId.get(cls(q)));
 assert.equal(seq[0],"0123456");
 assert.equal(footprint.length,+n);
 assert.equal(+n,30+11*h-6*z);
 assert.equal(new Set(footprint).size,footprint.length);
 types.push({h,z,exit,footprint});
}
const zero=types.filter(t=>!t.z),special=types.filter(t=>t.z);
assert.deepEqual(zero.map(t=>t.h),[0,2,4]);assert.equal(special.length,2648);
const bits=a=>{let m=0n;for(const c of a)m|=pow[c];return m;};
const by=Array.from({length:12},()=>[]);
const placed=(t,id)=>{const p=perms[id],a=t.footprint.map(i=>maps[id][i]);return {...t,footprint:a,exit:rename(t.exit,p),mask:bits(a)};};
const Z=zero.map(t=>perms.map((_,j)=>placed(t,j)));
const visit=(k,h,mask,a,e)=>{
 by[k].push({h,mask,a,e});
 if(k===11)return;
 for(const all of Z)for(const id of k?suffixLink[PId.get(e)]:[0]){
  const t=all[id];
  if(mode==="bits"?mask&t.mask:t.footprint.some(c=>a.includes(c)))continue;
  visit(k+1,h+t.h,mask|t.mask,a.concat(t.footprint),t.exit);
 }
};
visit(0,0,0n,[],"");
const hist=by.map(v=>{const o={};for(const r of v)o[r.h]=(o[r.h]??0)+1;return o;});
const rawcap=fs.readFileSync(capFile);
const hdr=Buffer.from("blob "+rawcap.length+"\0");
assert.equal(crypto.createHash("sha1").update(hdr).update(rawcap).digest("hex"),"7a586e78788179679737c6ffa961eb1e7fb00abb");
const sat=require("./verify-residual17-max-link-kernels.js").check(rawcap.toString("utf8"));
assert.deepEqual(hist,sat.prefixHistogram.slice(0,12));
const emb=special.map(t=>placed(t,0));
const translations=suffixLink[0];
const in456=special.flatMap(t=>translations.map(i=>placed(t,i)));
const fix=perms.flatMap((p,i)=>p.startsWith("012")?[i]:[]);assert.equal(fix.length,24);
const canonicalTriples=new Map();
for(const p of perms)if(!canonicalTriples.has(p.slice(0,3)))canonicalTriples.set(p.slice(0,3),PId.get(inverse(p)));
const key=classes=>mode==="bits"?bits(classes).toString(16):[...classes].sort((a,b)=>a-b).join(",");
const ib=new Map();
for(let right=0;right<=11;right++){
 const bucket=new Map();
 for(const r of by[right]){
  if(!bucket.has(r.h))bucket.set(r.h,new Set());
  const target=bucket.get(r.h);
  for(const id of fix)target.add(key(r.a.map(c=>maps[id][c])));
 }
 ib.set(right,bucket);
}
function transform(data,perm){return bits(data.map(c=>maps[perm][c]));}
let control=0,negative=0;
for(const frameId of [0,7,729,1024,2105,5039]){
 const p=perms[frameId],root=by[1][0];
 const actual=root.a.map(c=>maps[frameId][c]);
 const normal=canonicalTriples.get(p.slice(0,3)),indexed=ib.get(1).get(root.h);
 const canon=actual.map(c=>maps[normal][c]);
 assert.ok(indexed.has(key(canon)));control++;
 const owned=new Set(canon);
 let rejected=false;
 for(let k=0;k<720&&!rejected;k++)if(!owned.has(k)){
  const fake=canon.slice();fake[0]=k;
  if(!indexed.has(key(fake)))rejected=true;
 }
 assert.ok(rejected);negative++;
}
console.log("CONTROLS",control,negative);
function transformedMask(mask,perm){let z=0n;const map=maps[perm];for(let j=0;j<720;j++)if(mask&pow[j])z|=pow[map[j]];return z;}
for(let left=lo;left<hi;left++){
 const right=11-left,ix=ib.get(right);
 let tried=0,clear=0,hit=0;
 for(const x of by[left]){
  const inv=left?PId.get(inverse(x.e)):0;
  const L=transform(x.a,inv);
  const ls=mode==="literal"?new Set(x.a.map(c=>maps[inv][c])):null;
  for(const p of left?in456:emb){
   const h=36-x.h-p.h;
   if(!ix.has(h))continue;
   tried++;
   if(mode==="bits"?L&p.mask:p.footprint.some(c=>ls.has(c)))continue;
   clear++;
   const R=full^(L|p.mask),need=30*right+11*h;
   let M=0n;
   const frame=canonicalTriples.get(p.exit.slice(4));
   assert.notEqual(frame,undefined);
   if(mode==="bits")M=transformedMask(R,frame).toString(16);
   else{
    const occ=new Set([...ls,...p.footprint]),rem=[];
    for(let c=0;c<720;c++)if(!occ.has(c))rem.push(c);
    assert.equal(rem.length,need);
    M=key(rem.map(c=>maps[frame][c]));
   }
   if(ix.get(h).has(M)){hit++;console.log("MATCH",d,left,x.h,p.h,h);}
  }
 }
 const expected=[[6, 6, 0], [3432, 16, 0], [77232, 75, 0], [1229160, 1088, 0], [4818528, 2552, 0], [14051232, 4219, 0], [34146048, 4902, 0], [23113536, 192, 0], [34499712, 88, 0], [8766144, 0, 0], [898176, 0, 0], [4608, 0, 0]];
 assert.deepEqual([tried,clear,hit],expected[left]);
 console.log("SPLIT",d,left,right,tried,clear,hit);
}
