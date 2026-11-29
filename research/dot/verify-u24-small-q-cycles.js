"use strict";
// In the winding-free O/q cycle grammar every q is non-tight,
// so there are no adjacent full strands. At deficit d there
// are at most d short and at most d full strands.
const a=require("node:assert/strict");
const base="1234567", O=s=>s.slice(1,6)+s[0]+s[6], q=s=>s.slice(1)+s[0];
for(let d=1;d<=4;d++){
 let count=0,closed=0;
 for(let k=1;k<=2*d;k++){
  const walk=(p,u)=>{
   if(p.length===k){
    if(u!==d||p.some((l,i)=>l===5&&p[(i+1)%k]===5))return;
    let s=base;
    for(const l of p){for(let i=0;i<l;i++)s=O(s);s=q(s)}
    count++;closed+=+(s===base);return;
   }
   for(let l=0;l<=5;l++)if(u+5-l<=d)walk([...p,l],u+5-l);
  };
  walk([],0);
 }
 a.equal(count,3**d);a.equal(closed,0);
 console.log(d,count,closed);
}
