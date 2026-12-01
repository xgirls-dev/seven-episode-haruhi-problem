"use strict";
function oddCoverage(read,slugs){
 const types=Array.from({length:8},(_,i)=>["e"+(i+1),i+1,0]).concat(Array.from({length:7},(_,i)=>["o"+(i+2),i+2,1]));
 const wanted=new Set(), allEven=new Set(), canonical=q=>q.slice().sort().join("+");
 function run(i,d,odd,q){
  if(d===0){if(odd===0)allEven.add(canonical(q));else if(odd%2===0)wanted.add(canonical(q));return;}
  if(i===types.length)return;
  const [t,w,o]=types[i];for(let n=0;n*w<=d;n++)run(i+1,d-n*w,odd+n*o,q.concat(Array(n).fill(t)));
 }
 run(0,8,0,[]);
 if(wanted.size!==18||allEven.size!==22||slugs.length!==18)throw Error("typed quota count");
 const rows=[];
 for(const s of slugs){
  const r=read(s),q=canonical(Object.entries(r.quota).flatMap(([t,n])=>Array(n).fill(t)));
  if(!wanted.delete(q)||r.H!==38||r.truncated!==false||r.results.length!==2||
     JSON.stringify(r.results.map(x=>[x.retainedWeight,x.size,x.rows,x.complete,x.depth[x.size]]))!==
     JSON.stringify([[92,10,118,0,0],[98,11,123,0,0]]))throw Error("coverage mismatch: "+s);
  rows.push({quota:q,slug:s,visits:r.tested});
 }
 if(wanted.size)throw Error("uncovered odd quotas");
 return {holes:38,value:35,weights:[92,98],excluded:rows,remaining:[...allEven].sort()};
}
const fs=require("node:fs"),path=require("node:path");
const read=s=>JSON.parse(fs.readFileSync(path.join(__dirname,"residual17-w98-"+s+".json"),"utf8"));
const r=oddCoverage(read,["o2222","o44","o35","o26","e4-o22","e3-o23","e2-o33","e2-o24","e22-o22","e1-o34","e1-o25","e1-e3-o22","e1-e2-o23","e11-o33","e11-o24","e11-e2-o22","e111-o23","e1111-o22"]);
if(JSON.stringify(r)!==JSON.stringify(read("odd-coverage")))throw Error("ledger bytes differ");
console.log(JSON.stringify({weights:r.weights,excluded:r.excluded.length,remaining:r.remaining.length}));
