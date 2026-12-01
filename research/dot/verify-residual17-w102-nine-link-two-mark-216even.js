"use strict";
const assert=require("node:assert/strict"),fs=require("node:fs"),path=require("node:path"),crypto=require("node:crypto"),cp=require("node:child_process");
const manifest=require("./residual17-w102-nine-link-two-mark-216even.json");
const [rawBits,rawLiteral,binary,reduced,selection]=process.argv.slice(2);
assert.ok(rawBits&&rawLiteral&&binary&&reduced);
const chosen=selection===undefined?-1:Number(selection);
assert.ok(Number.isInteger(chosen)&&-1<=chosen&&chosen<10);
fs.mkdirSync(reduced,{recursive:true});
const clean=Object.fromEntries(Object.entries(process.env).filter(([k])=>!k.startsWith("HARUHI_FILL_")&&k!=="HARUHI_NINE_MATCH_ONLY"));
const sum=[0,0,0,0];
const file=(dir,s)=>path.resolve(dir,s+".bin");
const sha=x=>crypto.createHash("sha256").update(x).digest("hex");
function run(inFile,s,n,mode,env){
 const args=[inFile,"16","-503",String(s),"0",String(n)];
 if(mode==="literal")args.push(mode);
 const r=cp.spawnSync(path.resolve(binary),args,{encoding:"utf8",env});
 if(r.error)throw r.error;
 assert.equal(r.status,0,r.stdout+"\n"+r.stderr);
 return r.stdout.trim();
}
for(let i=0;i<10;i++){
 const m=manifest[i];assert.equal(m.split,i);
 const raw=fs.readFileSync(file(rawBits,i)),other=fs.readFileSync(file(rawLiteral,i));
 assert.deepEqual(raw,other);assert.equal(sha(raw),m.rawSha);
 assert.deepEqual(m.counts.slice(0,1),[i]);assert.equal(m.counts.length,5);
 const n=i===9?m.counts[2]:m.counts[4],row=m.geometry;
 assert.equal(row.length,9);assert.deepEqual(row.slice(0,3),[i,0,n]);
 assert.equal(row[4],row[3]*(i===9?1:5040));assert.ok(row[5]<=row[4]);
 if(chosen>=0&&chosen!==i)continue;
 for(const owner of ["bits","literal"]){
  const out=file(reduced,i)+"."+owner;
  const env={...clean,HARUHI_FILL_LOAD_ROLES:"1",HARUHI_FILL_BOUNDARY_ROLE:"1",HARUHI_FILL_QUOTIENT_COUNTS:"1",HARUHI_FILL_EXPORT_ROLES:out};
  const totals=run(file(owner==="bits"?rawBits:rawLiteral,i),i,0,owner,env);
  assert.equal(totals,m.counts.join(" "));
  assert.equal(sha(fs.readFileSync(out)),m.reducedSha);
 }
 assert.deepEqual(fs.readFileSync(file(reduced,i)+".bits"),fs.readFileSync(file(reduced,i)+".literal"));
 const env={...clean,...i<=4?{HARUHI_FILL_LEFT:"1"}:{}};
 for(const x of ["LOAD_ROLES","BUCKETS","SCATTER","UNROLL","VECTOR","MEMO"])env["HARUHI_FILL_"+x]="1";
 for(const owner of ["bits","literal"])assert.equal(run(file(reduced,i)+"."+owner,i,n,owner,env),row.join(" "));
 for(let j=0;j<4;j++)sum[j]+=row[3+j];
 console.log(...row);
}
console.log(JSON.stringify({splits:chosen<0?10:1,pairs:sum[0],alignments:sum[1],disjoint:sum[2],logical:sum[3]}));
