"use strict";
const assert=require("node:assert/strict"),fs=require("node:fs"),path=require("node:path"),crypto=require("node:crypto"),cp=require("node:child_process");
const data=require("./residual17-w102-nine-link-single-mark.json");
const [bits,literal,binary,selection]=process.argv.slice(2);
assert.ok(bits&&literal&&binary);
const chosen=selection===undefined?-1:Number(selection);
assert.ok(Number.isInteger(chosen)&&-1<=chosen&&chosen<10);
const clean=Object.fromEntries(Object.entries(process.env).filter(([k])=>!k.startsWith("HARUHI_FILL_")));
for(const p of ["LOAD_ROLES","BUCKETS","SCATTER","UNROLL","VECTOR","MEMO"])clean["HARUHI_FILL_"+p]="1";
assert.equal(data.roles.length,10);assert.equal(data.geometry.length,10);
let pair=0,align=0,disjoint=0,logical=0;
for(let i=0;i<10;i++){
 const [s,a0,b0,h]=data.roles[i],a=Number(a0),b=Number(b0);
 assert.equal(Number(s),i);assert.match(h,/^[0-9a-f]{64}$/);
 const x=fs.readFileSync(path.join(bits,i+".bin")),y=fs.readFileSync(path.join(literal,i+".bin"));
 assert.ok(a>0&&b>0);
 assert.equal(crypto.createHash("sha256").update(x).digest("hex"),h);assert.deepEqual(x,y);
 const row=data.geometry[i],total=i===9?a:b;
 assert.deepEqual(row.slice(0,3),[i,0,total]);assert.equal(row[4],row[3]*(i===9?1:5040));
 assert.ok(row.length===9&&row.every(v=>Number.isSafeInteger(v)&&v>=0)&&row[4]>=row[5]);
 if(chosen>=0&&chosen!==i)continue;
 for(const mode of ["bits","literal"]){
  const args=[path.resolve(bits,i+".bin"),"18","-500",String(i),"0",String(total)];
  if(mode==="literal")args.push(mode);
  const r=cp.spawnSync(path.resolve(binary),args,{encoding:"utf8",env:{...clean,...i<=4?{HARUHI_FILL_LEFT:"1"}:{}}});
  if(r.error)throw r.error;
  assert.equal(r.status,0,r.stdout+"\n"+r.stderr);assert.equal(r.stdout.trim(),row.join(" "));
 }
 pair+=row[3];align+=row[4];disjoint+=row[5];logical+=row[6];
 console.log(...row);
}
if(chosen===-1)assert.deepEqual([pair,align,disjoint,logical],[618166,3093344728,32053744,132104814804]);
console.log(JSON.stringify({tested:chosen===-1?10:1,pair,align,disjoint,logical}));
