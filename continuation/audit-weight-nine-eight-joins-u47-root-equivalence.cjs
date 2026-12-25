// U47 cross-root normalized endpoint signature audit.
// Reports possible transfers; does not modify the exact ledger.
// Usage: node audit-weight-nine-eight-joins-u47-root-equivalence.cjs census47.txt ledger.tsv
"use strict";
const fs=require("node:fs");
const crypto=require("node:crypto");
function rootSignature(row) {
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
  return JSON.stringify([d,e,q,rank,occupied]);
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
const expected="f8086d283d44e72589b82057c973b296b5809d52a9f074701326e9f2c3ce72e1";
if(process.argv.length!==4)throw Error("usage: census ledger");
const raw=fs.readFileSync(process.argv[2]);
if(crypto.createHash("sha256").update(raw).digest("hex")!==expected)throw Error("census hash");
const result=findGroups(raw.toString("utf8"),fs.readFileSync(process.argv[3],"utf8"),rootSignature);
if(result.roots!==9444)throw Error("wrong census size");
console.log(JSON.stringify(result,null,2));
