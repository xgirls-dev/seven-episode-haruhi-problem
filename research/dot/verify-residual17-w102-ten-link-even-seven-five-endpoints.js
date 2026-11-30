"use strict";
const assert=require("node:assert/strict"),fs=require("node:fs"),path=require("node:path"),cp=require("node:child_process"),crypto=require("node:crypto");
const [grid,zero,binary]=process.argv.slice(2);
if(!grid||!zero||!binary)throw Error("usage: node VERIFY.js seven-five-grid.txt zero-nine.bin endpoints-binary");
const sha=p=>crypto.createHash("sha256").update(fs.readFileSync(p)).digest("hex");
assert.equal(sha(grid),"c6d5c6ff5f6bb734cf5f38626a2d69019fe2e6917ef3afc9a8cbde47a399014e");
assert.equal(sha(zero),"dddd29e8db6427be3019db8592a2af319bea0b01433db80f810eb9980a475a61");
for(const mode of ["bits","literal"]){
 const r=cp.spawnSync(path.resolve(binary),[grid,zero,"0","4408",mode],{encoding:"utf8"});
 if(r.error)throw r.error;
 assert.equal(r.status,0,r.stdout+"\n"+r.stderr);
 assert.equal(r.stdout.trim(),"0 4408 30352 369498048 1360 0");
}
console.log("both marked endpoints excluded");
