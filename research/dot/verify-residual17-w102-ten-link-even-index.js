"use strict";
const assert=require("node:assert/strict"),fs=require("node:fs");
if(process.argv.length!==3)throw Error("Usage: node CHECK.js ALL_EVEN_INDEX.md");
const text=fs.readFileSync(process.argv[2],"utf8");
const totalDebt=5*11+2*42-127;
assert.equal(totalDebt,12);
function* compositions(n,ceiling,remaining){
 if(n===0){yield [];return;}
 if(remaining===0)return;
 for(let x=Math.min(n,ceiling);x>0;x--)for(const tail of compositions(n-x,x,remaining-1))yield [x,...tail];
}
const catalogue=[...compositions(totalDebt,totalDebt,11)].map(x=>x.join(" + "));
assert.equal(catalogue.length,76);
assert.equal(new Set(catalogue).size,catalogue.length);
const number={six:6,seven:7,eight:8};
const unresolved=[];
for(const l of text.split("\n")){
 const m=l.match(/^- \*\*Maximum (six|seven|eight):\*\* (.+)\.$/);
 if(!m)continue;
 for(const s of m[2].split("; ")){
  assert.ok(catalogue.includes(s),"unrecognized open quota "+s);
  assert.equal(Number(s.split(" + ")[0]),number[m[1]]);
  unresolved.push(s);
 }
}
assert.equal(new Set(unresolved).size,unresolved.length);
const seen=new Set();
for(const l of text.split("\n")){
 const m=l.match(/^\| (\d+) \| (\d+) \| (\d+) \| (.*) \|$/);
 if(!m)continue;
 const [d,a,b]=m.slice(1,4).map(Number);
 assert.ok(!seen.has(d));seen.add(d);
 const count=catalogue.filter(x=>x===String(d)||x.startsWith(d+" + ")).length;
 const pending=unresolved.filter(x=>x===String(d)||x.startsWith(d+" + ")).length;
 assert.equal(a,count);assert.equal(b,a-pending);
 assert.ok(/\[[^\]]+\]\([^)]+\.md\)/.test(m[4]));
}
assert.deepEqual([...seen].sort((a,b)=>a-b),[2,3,4,5,6,7,8,9,10,11,12]);
const closed=76-unresolved.length;
assert.ok(text.includes("**"+closed+" of the 76 quotas"));
assert.ok(text.includes("| **Total** | **76** | **"+closed+"** | |"));
console.log(closed+"/76 excluded in the all-even lane; "+unresolved.length+" explicitly open");
