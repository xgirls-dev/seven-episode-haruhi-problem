const f=require('fs'),a=require('assert/strict'),raw=f.readFileSync('results.ndjson','utf8'),u=require('./input.json'),lines=raw.split('\n'),tail=lines.pop();
const r=lines.map(t=>JSON.parse(t));
a.ok(r.length<=u.length&&r.every((z,i)=>z.key===u[i].key&&z.R===u[i].R));
f.writeFileSync('results-f.json',JSON.stringify(r));
console.log(JSON.stringify({n:r.length,unfinishedTailBytes:Buffer.byteLength(tail),first:r[0]?.key.slice(-4),last:r.at(-1)?.key.slice(-4),fallback:r.filter(x=>x.lane==='maximize').length,solverSec:r.reduce((s,x)=>s+x.solverSec,0)}));
