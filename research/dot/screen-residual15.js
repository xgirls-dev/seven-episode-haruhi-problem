"use strict";
const fs = require("node:fs");
const crypto = require("node:crypto");
const assert = require("node:assert/strict");
function census(table) {

const cap = Object.fromEntries(table.trim().split('\n').map(x=>{let [k,v]=x.split(':');return [k,v.trim().split(/\s+/).map(Number)]}))
const B=102, E=3, V=35, P=Array.from({length:18},()=>[])
for(let x=0;x<=B;x++)for(let s=0;x+6*s<=B;s++){
 let p=cap[s]?.[x]
 if(p===undefined){
  if(s){p=-Infinity;for(let i=0;i<s;i++)for(let d=0;d<=x;d++)p=Math.max(p,P[i][d]+P[s-1-i][x-d])}
  else {p=Infinity;for(let c=1;c<x-4;c++){let t=-Infinity;for(let d=c;d<c+5;d++)t=Math.max(t,P[0][d]+P[0][x-d]);p=Math.min(p,t)}}
 }
 P[s][x]=x+6*s<=96?Math.min(p,x+5*s+39):p
}
const kernel=[], extra=[], bins=Array.from({length:B+1},()=>[]);
for(let s=0;s<P.length;s++)for(let x=0;x<P[s].length;x++){const w=x+6*s,v=P[s][x]-x-5*s;bins[w].push([s,w,v,0,0,0,0]);kernel.push([s,w,v]);}
for(let x=8;x<B-6;x++)extra.push([-1,x,Math.min(P[0][x],cap.R[x])-x,1,0,6,7])
for(let [g,dv,dw,o] of [[0,11,13,1],...Array.from({length:E},(_,i)=>i+1).flatMap(g=>[[g,5+5*g,6+6*g,0],[g,11+5*g,13+6*g,1]])])
  for(let [s,w,v] of kernel)if(w+dw<=B)extra.push([s,w,v,o,g,dv,dw])
const X=extra.filter(p=>p[2]>p[5])
const best=Array.from({length:B+1},()=>Array(E+1).fill(-1e6))
for(let b=0;b<=B;b++)for(let e=0;e<=E;e++)best[b][e]=Math.max(-1e6,...bins[b].map(k=>k[2]),b?best[b-1][e]:-1e6)
for(let b=1;b<=B;b++)for(let e=0;e<=E;e++)for(let [l,w,v,o,g,dv,dw] of X)if(w+dw<=b&&g<=e)best[b][e]=Math.max(best[b][e],best[b-w-dw][e-g]+v-dv)
const rules=[[[7,7],0,50,84,1],[[7],1,46,89,1],[[5],2,52,82,2],[[4,4],1,56,77,2],[[3,3,3],0,60,72,2],[[2],3,58,75,3],[[1,1],2,62,70,3],[[0,0,0],1,66,65,2],[[0],4,64,68,4]]
const seen=[0,0,0,0], left=[0,0,0,0], high=[0,0,0,0], killed=[0,0,0,0], grid={}, extraBands={}, vals={}, chosen=[]
function limit(pieces,capv){
 let upper=capv;
 for(let m=1;m<(1<<pieces.length);m++){
  let w=0,c=0,o=0,nr=0, ls=[];
  for(let i=0;i<pieces.length;i++)if((m>>i)&1){let [l,a,b,h]=pieces[i];w+=a;c+=b;o+=h;if(l<0)nr++;else ls.push(l)}
  ls.sort((a,b)=>a-b)
  for(let [l,r,v0,w0,o0] of rules)
   if(nr===r&&ls.length===l.length&&w<=w0&&o<=o0&&ls.every((u,i)=>u<=l[i]))
     upper=Math.min(upper,v0-1+capv-c)
 }
 return upper
}
function possible(R,j){return j===0||(j===1&&R>=7)||(j===6&&R>=8)}
function rec(start,budget,avail,value){
 if(value+best[budget][avail]<V)return
 for(let b=0;b<=budget;b++)for(let k of bins[b]){
  let capv=value+k[2];if(capv<V)continue
  const e=E-avail, W=B-budget+b, R=B-W;seen[e]++
  const ps=[k,...chosen], upper=limit(ps,capv);
  if(upper<V)continue
  left[e]++
  if(W>=85 && W<=90){
    const band = extraBands[W+','+e] ??= Array(11).fill(0);
    for(let t=0;t<band.length;t++) if(upper >= 35+t) band[t]++;
  }
  if(W<91)continue
  high[e]++; const row=grid[W]??=Array(7).fill(0);row[0]++;
  for(let j=0;j<=upper-V;j++){
    row[1]++;
    if(possible(R,j)){row[2]++;row[3+(j===0?0:j===1?1:2)]++}
  }
  if(!Array.from({length:upper-V+1},(_,j)=>j).some(j=>possible(R,j)))killed[e]++;
  vals[e]=(vals[e]??0)+upper-V+1
 }
 for(let i=start;i<X.length;i++){
   const z=X[i],b=budget-z[1]-z[6],g=z[4],v=value+z[2]-z[5];
   if(b<0||g>avail||v+best[b][avail-g]<V)continue
   chosen.push(z);rec(i,b,avail-g,v);chosen.pop();
 }
}
rec(0,B,E,0)

return {seen,left,high,killed,grid,vals,extraBands}

}
function read(path, hash) {
  const raw = fs.readFileSync(path);
  const hdr = Buffer.from("blob " + raw.length + "\0");
  assert.equal(crypto.createHash("sha1").update(hdr).update(raw).digest("hex"), hash);
  return raw.toString("utf8");
}
const [, , dPath, rxPath] = process.argv;
if (!dPath || !rxPath) throw Error("usage: node screen-defect17-complements.js capD.txt capD_r.txt");
const d = read(dPath, "7a586e78788179679737c6ffa961eb1e7fb00abb");
const rx = read(rxPath, "11a13730ed6624e7c5708348976bcbb304bada02");
const exact = census(d.replace(/^R:.*$/m, rx.match(/^R:.*$/m)[0]));
assert.deepEqual(exact.left, [324157,517497,247090,24323]);
const expected = {
 "87,0":[4498,3446,2601,1791,481],
 "87,1":[6723,5060,3775,2686,1446],
 "87,2":[2531,1861,1335,924,587],
 "88,0":[5304,4158,3166,2170,573],
 "88,1":[8004,6230,4720,3439,1733],
 "88,2":[3038,2285,1714,1255,792],
 "88,3":[2,0,0,0,0]
};
const rows = Object.fromEntries(Object.entries(exact.extraBands).filter(([key])=>/^8[78],/.test(key)));
assert.deepEqual(rows,Object.fromEntries(Object.entries(expected).map(([k,v])=>[k,v.concat([0,0,0,0,0,0])])));
console.log(JSON.stringify(expected));
