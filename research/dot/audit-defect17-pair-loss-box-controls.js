"use strict";
const assert=require("node:assert/strict");
const {mixedShortfallOnly}=require("./verify-defect17-one-link-packing.js");
const d0={neg:[],R:[]},c=Array(64).fill(5),scope={cap:[c],table:""};
let seed=18741;
const rnd=n=>((seed=(Math.imul(seed,1664525)+1013904223)>>>0)%n);
const truth=(ids,flags,types,ds,boxes)=>{
 let best=1e6;const x=Array(ids.length).fill(0);
 const fit=()=>{
  let ok=true;
  for(let i=0;i<x.length;i++)if(!flags[i]&&types[i])for(let j=0;j<x.length;j++)if(i!==j&&!flags[j]&&types[j]){
   for(const [a,b,v]of ds)if(ids[i]===a&&ids[j]===b&&x[i]+x[j]<v)ok=false;
   for(const [a,b,u,v]of boxes)if(ids[i]===a&&ids[j]===b&&x[i]<=u&&x[j]<=v)ok=false;
  }
  return ok;
 };
 function loop(k,n){
  if(n>=best)return;
  if(k===x.length){if(fit())best=n;return;}
  for(let i=0;i<=4;i++){x[k]=i;loop(k+1,n+i);}
 }
 loop(0,0);return best;
};
function check(ids,flags,types,d,bb){
 const extra={caps:{0:5,1:5,2:5,3:5},neg:[],demands:[],demands3:[],demands4:[],lossBoxes:bb};
 for(const [a,b,v]of d)extra[{2:"demands",3:"demands3",4:"demands4"}[v]].push([a,b]);
 const p=ids.map((id,i)=>[0,id,(types[i]?5:4)-id,+flags[i]]);
 const sc={census:(x,y,fun)=>({left:fun(p),high:0})};
 assert.equal(mixedShortfallOnly(scope,d0,d0,d0,[],extra,{},sc).profiles,truth(ids,flags,types,d,bb));
}
check([0,1],[false,false],[true,true],[[0,1,2]],[[0,1,2,0],[0,1,1,1],[0,1,0,2]]);
check([0,1,2],[false,false,false],[true,true,true],[[0,1,2],[0,2,2],[1,2,2]],[[0,1,1,1],[1,2,1,1]]);
for(let i=0;i<320;i++){
 const n=2+rnd(4),ids=Array.from({length:n},()=>rnd(4)),b=Array.from({length:n},()=>rnd(5)===0),t=Array.from({length:n},()=>rnd(6)>0);
 const d=[],boxes=[];
 for(let j=0;j<12;j++){
  const a=rnd(4),v=(a+1+rnd(3))%4;
  if(rnd(2))d.push([a,v,2+rnd(3)]);
  else{const q=rnd(3);boxes.push([a,v,q,2-q]);}
 }
 check(ids,b,t,d,boxes);
}
console.log("322 exact small controls agree, including nonconvex asymmetric boxes, repeated roles and borrowed exceptions.");
