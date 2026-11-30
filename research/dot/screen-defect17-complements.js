"use strict";
const fs = require("node:fs");
const crypto = require("node:crypto");
const assert = require("node:assert/strict");
function capRows(table) {

const cap = Object.fromEntries(table.trim().split('\n').map(x=>{let [k,v]=x.split(':');return [k,v.trim().split(/\s+/).map(Number)]}))
const B=102, P=Array.from({length:18},()=>[])
for(let x=0;x<=B;x++)for(let s=0;x+6*s<=B;s++){
 let p=cap[s]?.[x]
 if(p===undefined){
  if(s){p=-Infinity;for(let i=0;i<s;i++)for(let d=0;d<=x;d++)p=Math.max(p,P[i][d]+P[s-1-i][x-d])}
  else {p=Infinity;for(let c=1;c<x-4;c++){let t=-Infinity;for(let d=c;d<c+5;d++)t=Math.max(t,P[0][d]+P[0][x-d]);p=Math.min(p,t)}}
 }
 P[s][x]=x+6*s<=96?Math.min(p,x+5*s+39):p
}
return {cap,P};
}

function census(table,overlay={},hitting=null,observe=null){
const prior=[0,0,0,0],priorHigh=[0,0,0,0],byHitting={};
const B=102,E=3,V=35,{cap,P}=capRows(table);
for(const [k,levels] of Object.entries(overlay))for(const [h,v] of Object.entries(levels)){
 if(!Number.isSafeInteger(v)||P[k]?.[h]===undefined)throw Error("invalid overlay cell");
 P[k][h]=Math.min(P[k][h],Number(h)+5*Number(k)+v);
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
const seen=[0,0,0,0], left=[0,0,0,0], high=[0,0,0,0], killed=[0,0,0,0], grid={}, vals={}, chosen=[]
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
  const ps=[k,...chosen], oldUpper=limit(ps,capv);
  if(oldUpper<V)continue;
  let upper=oldUpper;
  if(hitting!==null){
   prior[e]++;if(W>=91)priorHigh[e]++;
   const d=hitting(ps);
   if(!Number.isSafeInteger(d)||d<0)throw Error("invalid joint attainment lower bound");
   upper=Math.min(oldUpper,capv-d);
   if(d)byHitting[d]=(byHitting[d]??0)+1;
  }
  if(upper<V)continue
  if(observe&&W>=89&&capv===V)observe(ps,W,e);
  left[e]++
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

return {seen,left,high,killed,grid,vals,...(hitting===null?{}:{prior,priorHigh,byHitting})}

}
function read(path, hash) {
  const raw = fs.readFileSync(path);
  const hdr = Buffer.from("blob " + raw.length + "\0");
  assert.equal(crypto.createHash("sha1").update(hdr).update(raw).digest("hex"), hash);
  return raw.toString("utf8");
}
if(require.main===module){
const [, , dPath, rxPath] = process.argv;
if (!dPath || !rxPath) throw Error("usage: node screen-defect17-complements.js capD.txt capD_r.txt");
const d = read(dPath, "7a586e78788179679737c6ffa961eb1e7fb00abb");
const rx = read(rxPath, "11a13730ed6624e7c5708348976bcbb304bada02");
const base = census(d);
assert.deepEqual(base, {"seen":[404809,674001,356259,58175],"left":[404809,611140,273014,24323],"high":[349736,540285,251418,24304],"killed":[0,0,0,0],"grid":{"91":[31578,98145,56684,31578,25106,0,0],"92":[37149,116872,67012,37149,29863,0,0],"93":[44036,139107,80037,44036,36001,0,0],"94":[52931,165616,95131,52931,42200,0,0],"95":[62229,196211,112252,62229,50023,0,0],"96":[73840,233286,73840,73840,0,0,0],"97":[89030,328268,89030,89030,0,0,0],"98":[105769,447072,105769,105769,0,0,0],"99":[125885,549459,125885,125885,0,0,0],"100":[150230,657405,150230,150230,0,0,0],"101":[179840,785272,179840,179840,0,0,0],"102":[213226,936884,213226,213226,0,0,0]},"vals":{"0":1461384,"1":2187224,"2":945746,"3":59243}});
console.log("D", JSON.stringify(base));
const exact = census(d.replace(/^R:.*$/m, rx.match(/^R:.*$/m)[0]));
assert.deepEqual(exact, {"seen":[324157,571924,322682,58130],"left":[324157,517497,247090,24323],"high":[279610,454791,225585,24304],"killed":[0,0,0,0],"grid":{"91":[27999,86225,50206,27999,22207,0,0],"92":[32716,102601,59136,32716,26420,0,0],"93":[38607,122135,70479,38607,31872,0,0],"94":[46108,144812,83157,46108,37049,0,0],"95":[53751,170745,97401,53751,43650,0,0],"96":[63240,201448,63240,63240,0,0,0],"97":[75491,281407,75491,75491,0,0,0],"98":[89129,383989,89129,89129,0,0,0],"99":[105507,471665,105507,105507,0,0,0],"100":[125082,561014,125082,125082,0,0,0],"101":[149406,667354,149406,149406,0,0,0],"102":[177254,793140,177254,177254,0,0,0]},"vals":{"0":1177152,"1":1877517,"2":872623,"3":59243}});
console.log("RX", JSON.stringify(exact));

}
module.exports={census,capRows,read};
