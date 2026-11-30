"use strict";

// Match the complete arithmetic partition against the checked geometric shards.
const standalone = {
 "verify-residual17-w102-ten-link-o6.js": ["o6","o2","o2","o2"],
 "verify-residual17-w102-ten-link-o3-quad.js": ["o3","o3","o3","o3"],
 "verify-residual17-w102-ten-link-e4.js": ["e4","o2","o2","o2","o2"]
};
const key = a => a.slice().sort().join("+");

function partitions(sum,min=1){
 if(!sum)return [[]];
 const out=[];
 for(let i=min;i<=sum;i++)for(const p of partitions(sum-i,i))out.push([i,...p]);
 return out;
}
function expectedQuotas(){
 const out=new Set();
 function odd(need,min,left,word){
  if(!need){
   for(const e of partitions(left))out.add(key([...word,...e.map(x=>"e"+x)]));
   return;
  }
  for(let i=min;i*need<=left;i++)odd(need-1,i,left-i,[...word,"o"+i]);
 }
 odd(4,2,12,[]);
 if(out.size!==20)throw Error("arithmetic quota count");
 return out;
}
function verifyCoverage(verified){
 const rows=new Map(),expected=expectedQuotas();
 const add=(family,entry)=>{const k=key(family);if(!expected.has(k))throw Error("unexpected quota "+k);(rows.get(k)??rows.set(k,[]).get(k)).push(entry);};
 for(const [name,family] of Object.entries(standalone))add(family,{name});
 for(const [name,v] of Object.entries(verified))add(v.family,{name,...v});
 for(const k of expected){
  const r=rows.get(k);
  if(r?.length===1){
   if(r[0].anchorMin!==undefined||r[0].ceilingByTag!==undefined)throw Error("partial quota "+k);
  }else if(r?.length===2&&k===key(["e1","e1","o2","o2","o2","o4"])){
   const hi=r.find(v=>v.name==="o4-e1s-high"),lo=r.find(v=>v.name==="o4-e1s-low");
   if(!(hi&&lo&&hi.tag==="o4"&&hi.anchorMin===9&&!hi.ceilingByTag&&lo.anchorMin===undefined&&Object.keys(lo.ceilingByTag??{}).length===1&&lo.ceilingByTag.o4===7))
    throw Error("bad split at 7/9 odd holes");
  }else throw Error("missing or duplicate quota "+k);
 }
 return [...rows].sort(([a],[b])=>a.localeCompare(b)).map(([quota,parts])=>({quota,parts:parts.map(p=>p.name)}));
}

if(require.main===module){
 const path=require("node:path"),cp=require("node:child_process");
 const generic="verify-residual17-w102-ten-link-four-odd.js";
 const {verified}=require("./"+generic);
 if(!verified)throw Error("shared replay must expose its manifest");
 const coverage=verifyCoverage(verified),args=process.argv.slice(2);
 if(args.length&&!(args.length===3&&args[0]==="--replay"))throw Error("usage: node "+path.basename(__filename)+" [--replay capD.txt capD_r.txt]");
 console.log(JSON.stringify(coverage));
 if(args.length)for(const name of [...Object.keys(standalone),generic]){
  const r=cp.spawnSync(process.execPath,[path.join(__dirname,name),...args.slice(1)],{stdio:"inherit"});
  if(r.error)throw r.error;
  if(r.status!==0)throw Error("replay failed: "+name);
 }
}
module.exports={verifyCoverage,expectedQuotas};
