// U47 first-bridge partition symmetry and immediate-blocking audit.
// Reports possible transfers; does not modify the exact ledger.
// Usage: node audit-weight-nine-eight-joins-u47-first-equivalence.cjs census47.txt ledger.tsv
"use strict";
const fs=require("node:fs");
const crypto=require("node:crypto");
function rootData(row) {
  const {d,e,q,rank,spelling}=row;
  const rot=s=>{const i=s.indexOf(0);return s.slice(i).concat(s.slice(0,i)).join("")};
  let s=[0,1,2,3,4,5,6], m=new Set([rot(s)]);
  const add=()=>{let c=rot(s);if(m.has(c))throw Error("repeated class");m.add(c)};
  if(!/^[0-5]([ABq][0-5])*$/.test(spelling))throw Error("bad spelling");
  let D=0,E=5,Q=0;
  for(const op of spelling){if(op==="A"){s=[s[2],s[3],s[4],s[5],s[1],s[0],s[6]];add();}else if(op==="B"){s=[s[2],s[3],s[4],s[5],s[1],s[6],s[0]];add();}else if(op==="q"){s=s.slice(1).concat(s[0]);Q++;E++;}else{let l=+op;D+=5-l;E+=2*(5-l)-1;for(let k=0;k<l;k++){s=[s[1],s[2],s[3],s[4],s[5],s[0],s[6]];add();}}}
  if(D!==d||E!==e||Q!==q||m.size!==30+11*d-6*e+5*q)throw Error("profile mismatch");
  let inv=[];s.forEach((x,i)=>inv[x]=i);
  let occupied=[...m].map(x=>rot([...x].map(a=>inv[+a]))).sort();
  return {s,m,occupied};
}
function findGroups(census,ledger,signature) {
  const groups=new Map(), roots=new Map(), records=new Map(), seenOffsets=new Set();
  for(const line of census.trim().split("\n")) {
    if(!line.startsWith("root ")||line.startsWith("root census "))continue;
    const a=line.trim().split(/\s+/);
    if(a.length!==8||a[0]!=="root")throw Error("census row");
    const [ordinal,offset,d,e,q,rank]=a.slice(1,7).map(Number);
    if(![ordinal,offset,d,e,q,rank].every(Number.isSafeInteger)||ordinal!==roots.size||seenOffsets.has(offset))throw Error("census ordering");
    const row={ordinal,offset,d,e,q,rank,spelling:a[7]};
    roots.set(ordinal,row);seenOffsets.add(offset);
    const key=signature(row);const g=groups.get(key)||[];g.push(row);groups.set(key,g);
  }
  const lines=ledger.trim().split("\n");
  if(lines.shift()!=="start_ordinal\tbank_offset\tdepth_1\tdepth_2\tdepth_3\tdepth_4\tdepth_5\tdepth_6\tdepth_7\tdepth_8\tdepth_9")throw Error("ledger header");
  for(const line of lines){
    const a=line.split("\t").map(Number),row=roots.get(a[0]);
    if(a.length!==11||!a.every(x=>Number.isSafeInteger(x)&&x>=0)||!row||row.offset!==a[1]||records.has(a[0])||a[2]!==1||a[10]!==0)throw Error("bad ledger row");
    records.set(a[0],a);
  }
  let nontrivial=0,validated=0,available=[];
  for(const g of groups.values()){
    if(g.length<2)continue;nontrivial++;
    const done=g.filter(r=>records.has(r.ordinal)),missing=g.filter(r=>!records.has(r.ordinal));
    if(done.length){
      const v=records.get(done[0].ordinal).slice(2).join(",");
      if(done.some(r=>records.get(r.ordinal).slice(2).join(",")!==v))throw Error("inconsistent equivalent counters");
      if(done.length>1)validated++;
      if(missing.length)available.push({covered:done.map(r=>r.ordinal),missing:missing.map(r=>r.ordinal),profile:[g[0].d,g[0].e,g[0].q,g[0].rank]});
    }
  }
  return {roots:roots.size,exact:records.size,distinct:groups.size,nontrivial,validated,available};
}

const rot=s=>{const i=s.indexOf(0);return s.slice(i).concat(s.slice(0,i)).join("")};
function permutations(a){if(!a.length)return [[]];return a.flatMap((x,i)=>permutations(a.slice(0,i).concat(a.slice(i+1))).map(p=>[x,...p]));}
const states=permutations([0,1,2,3,4,5,6]), prefixes=new Map();
for(let id=0;id<states.length;id++){let t=states[id];for(let j of [3,4]){let key=j+":"+t.slice(0,6-j).join("");let list=prefixes.get(key)||[];list.push([id,t]);prefixes.set(key,list);}}
function firstKeys(row){
 const {s,m}=rootData(row);let out=[];
 for(let j of [3,4]){
  const candidates=prefixes.get(j+":"+s.slice(j,6).join(""));
  let k=0;
  for(let [id,t] of candidates){
   const w=s.slice(0,6).concat(t.slice(6-j,6));
   let valid=true;for(let a=1;a<j;a++)if(new Set(w.slice(a,a+6)).size===6){valid=false;break;}
   if(!valid)continue;
   const blocked=m.has(rot(t));
   let signature=null;
   if(!blocked){
    let inv=[];t.forEach((x,i)=>inv[x]=i);
    let occupied=[...m].map(c=>rot([...c].map(x=>inv[+x]))).sort();
    signature=JSON.stringify([row.d,row.e,row.q,row.rank,j,occupied]);
   }
   out.push({root:row.ordinal,j,k,id,blocked,signature});k++;
  }
  if(k!==(j===3?8:44))throw Error("bridge count");
 }
 return out;
}
const raw=fs.readFileSync(process.argv[2]),expected="f8086d283d44e72589b82057c973b296b5809d52a9f074701326e9f2c3ce72e1";
if(crypto.createHash("sha256").update(raw).digest("hex")!==expected)throw Error("census hash");
const all=[];
for(let line of raw.toString().trimEnd().split("\n")){if(!/^root [0-9]/.test(line))continue;const a=line.split(/\s+/);let [ordinal,offset,d,e,q,rank]=a.slice(1,7).map(Number);if(ordinal!==all.length)throw Error("root order");all.push({ordinal,offset,d,e,q,rank,spelling:a[7]});}
if(all.length!==9444)throw Error("census total");
const ledger=fs.readFileSync(process.argv[3],"utf8");
const audited=findGroups(raw.toString("utf8"),ledger,row=>JSON.stringify([row.d,row.e,row.q,row.rank,rootData(row).occupied]));
if(audited.roots!==9444)throw Error("invalid ledger census");
const done=new Set(ledger.trimEnd().split("\n").slice(1).map(l=>Number(l.split("\t")[0])));
const pending=all.filter(r=>!done.has(r.ordinal)), profiles=new Set(pending.map(r=>[r.d,r.e,r.q,r.rank].join(",")));
const targets=new Map(), pendingKeys=[];
for(let row of pending){const keys=firstKeys(row); pendingKeys.push(...keys);for(let k of keys)if(!k.blocked&&!targets.has(k.signature))targets.set(k.signature,[]);}
let matchedCovered=0;for(let row of all){if(!done.has(row.ordinal)||!profiles.has([row.d,row.e,row.q,row.rank].join(",")))continue;for(let k of firstKeys(row)){if(!k.blocked&&targets.has(k.signature)){const g=targets.get(k.signature);if(!g.length)matchedCovered++;g.push([k.root,k.j,k.k,k.id]);}}}
const pendingGroups=new Map();
for(let k of pendingKeys)if(!k.blocked){const g=pendingGroups.get(k.signature)||[];g.push([k.root,k.j,k.k,k.id]);pendingGroups.set(k.signature,g);}
const shared=[...pendingGroups.values()].filter(g=>g.length>1);
const crossRoot=shared.filter(g=>new Set(g.map(k=>k[0])).size>1);
const report=[];for(let row of pending){let keys=pendingKeys.filter(k=>k.root===row.ordinal);let blocked=keys.filter(k=>k.blocked).length,matched=keys.filter(k=>!k.blocked&&targets.get(k.signature).length).length;report.push({root:row.ordinal,blocked,matched,open:52-blocked-matched,links:keys.filter(k=>!k.blocked&&targets.get(k.signature).length).map(k=>[k.j,k.k,targets.get(k.signature)[0]])});}
console.log(JSON.stringify({pending:pending.length,profiles:profiles.size,targets:targets.size,matchedCovered,duplicateUnblocked:shared.reduce((a,g)=>a+g.length-1,0),sharedGroups:shared.length,crossRootGroups:crossRoot.length,shared,blocked:report.reduce((s,r)=>s+r.blocked,0),matched:report.reduce((s,r)=>s+r.matched,0),fullyCovered:report.filter(r=>r.open===0).map(r=>r.root),report},null,2));
