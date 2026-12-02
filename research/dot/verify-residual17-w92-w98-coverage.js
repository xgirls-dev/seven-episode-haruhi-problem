"use strict";
function verifyW9298Coverage(entries,capText,overlay){
 const assert=(x,msg)=>{if(!x)throw Error(msg);};
 const same=(a,b)=>JSON.stringify(a)===JSON.stringify(b);
 const types=Array.from({length:8},(_,i)=>["e"+(i+1),i+1,0])
   .concat(Array.from({length:7},(_,i)=>["o"+(i+2),i+2,1]));
 const wanted=new Map();
 const key=q=>Object.entries(q).filter(([,n])=>n>0).sort(([a],[b])=>a<b?-1:a>b?1:0)
   .map(([t,n])=>t+"^"+n).join("+");
 function enumerate(i,d,odd,q){
  if(d===0){if(odd%2===0)wanted.set(key(q),odd);return;}
  if(i===types.length)return;
  const [t,w,o]=types[i];for(let n=0;n*w<=d;n++)enumerate(i+1,d-n*w,odd+n*o,{...q,[t]:n});
 }
 enumerate(0,8,0,{});
 assert(same([0,2,4].map(o=>[...wanted.values()].filter(x=>x===o).length),[22,17,1]),"typed quota count");
 const results=[];
 const checked=(r,q,n)=>{
  assert(key(r.quota)===q&&r.H===38&&r.truncated===false&&
   same(r.results.map(x=>[x.retainedWeight,x.size,x.rows,x.complete,x.depth[x.size]]),[[92,10,118,0,0],[98,11,123,0,0]]),"exhaustion mismatch "+n);
 };
 for(const [n,c] of Object.entries(entries).sort(([a],[b])=>a<b?-1:a>b?1:0)){
  const q=key(c.quota??c.inventory?.quota??{});
  const odd=wanted.get(q);
  assert(wanted.delete(q),"unexpected or duplicate quota "+n);
  if(c.shards){
   const a=c.shards.flatMap(s=>s.tokens).sort((a,b)=>a-b);
   assert(a.length>0&&new Set(a).size===a.length&&same(a,c.inventory.firstTokens),"missing or repeated shard token "+n);
   for(const s of c.shards){assert(s.tokens.length>0,"empty shard "+n);checked(s.result,q,n);}
  }else checked(c,q,n);
  results.push({file:n,quota:q,odd,groups:c.shards?.length??1});
 }
 assert(wanted.size===0,"missing typed quota");
 const raw=new Map(capText.trim().split(/\r?\n/).map(l=>{const [s,t]=l.split(":");return [Number(s),t.trim().split(/\s+/).map(Number)];}));
 assert(raw.get(0).length>=39&&raw.get(0).slice(0,39).every((r,h)=>Number.isInteger(r)&&r<=5+2*h),"constituent cap");
 const reduced=(s,h)=>{
  const orig=raw.get(s)?.[h]-h-5*s, c=overlay.combined[s]?.[h]??orig;
  assert(Number.isInteger(orig)&&Number.isInteger(c)&&c<=orig,"inherited cap "+s+"/"+h);
  return c;
 };
 const trims=[];
 for(let x=1;x<=5;x++){
  const h=38-x,minAtV35=34+x;
  // The stronger H37 and H36 caps are from their separately published descent proofs.
  const cap=x<=2?34:reduced(10,h);
  assert(minAtV35>cap,"nonfull 10-link endpoint not excluded");
  trims.push({x,h,cap,minAtV35});
 }
 const descent=[];
 for(let v=36;v<=43;v++){
  const shortfall=43-v;
  assert(shortfall>=0&&shortfall<8,"cannot force a multirow endpoint");
  descent.push({value:v,shortfall,to:v-1});
 }
 const nineLinkNonfull=[1,2,3,4,5].map(x=>({x,h:38-x,cap:reduced(9,38-x),minAtV36:35+x}));
 assert(nineLinkNonfull.some(x=>x.minAtV36<=x.cap),"unexpected additional nine-link descent");
 return {exact:{holes:38,value:35,weights:[92,98],quotas:results},trims,descent,w98Upper:34,nineLinkNonfull};
}
module.exports={verifyW9298Coverage};
if(require.main===module){
 const fs=require("node:fs"),path=require("node:path"),crypto=require("node:crypto");
 const local=n=>fs.readFileSync(path.join(__dirname,n));
 const input=fs.readFileSync(process.argv[2]),overlay=local("defect17-sequence-cap-overlay.json");
 const blob=b=>crypto.createHash("sha1").update("blob "+b.length).update(Buffer.from([0])).update(b).digest("hex");
 if(blob(input)!=="7a586e78788179679737c6ffa961eb1e7fb00abb"||blob(overlay)!=="5f762859d927b38abf37bce60ad3496db5334872")throw Error("pinned cap mismatch");
 const data={};for(const n of fs.readdirSync(__dirname))if(/^residual17-w98-[eo][1-8][eo0-9-]*\.json$/.test(n))data[n]=JSON.parse(local(n));
 const proof=verifyW9298Coverage(data,input.toString("utf8"),JSON.parse(overlay));
 if(JSON.stringify(proof)!==JSON.stringify(JSON.parse(local("residual17-w92-w98-coverage.json"))))throw Error("ledger mismatch");
 console.log(JSON.stringify({weights:proof.exact.weights,quotas:proof.exact.quotas.length,w98ValueCap:proof.w98Upper}));
}
