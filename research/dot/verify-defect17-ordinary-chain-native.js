"use strict";
const fs=require("node:fs"),path=require("node:path"),cp=require("node:child_process"),assert=require("node:assert/strict"),crypto=require("node:crypto");
const screen=require("./screen-defect17-complements.js");
const [d,grid,bin,output]=process.argv.slice(2);assert.ok(d&&grid&&bin&&output);
const D=screen.read(d,"7a586e78788179679737c6ffa961eb1e7fb00abb");
const cap=D.split("\n").find(l=>l.startsWith("0:")).slice(2).trim().split(/\s+/).map(Number);
assert.ok(cap.every(Number.isSafeInteger));
const raw=fs.readFileSync(grid);
assert.equal(crypto.createHash("sha256").update(raw).digest("hex"),"9e8566acdd54810ee1efb2bf4cc710a7163033b755bb5ecbb185f536aa603cd8");
const groups=new Map();
for(const l of raw.toString("utf8").trimEnd().split("\n").slice(12)){
 const [h0,d0,...body]=l.split(" "),h=Number(h0),R=5+2*h-Number(d0),k=h+" "+R;
 assert.ok(h>=0&&Number.isInteger(h)&&Number.isInteger(R)&&R>0&&R<=cap[h]);
 if(!groups.has(k))groups.set(k,[]);
 groups.get(k).push(k+" "+body.join(" "));
}
assert.equal(groups.size,118);
const expected=[...groups.values()].flat();
assert.equal(expected.length,25125);
fs.mkdirSync(output,{recursive:true});
const q=path.resolve(output,"queries.txt"),c=path.resolve(output,"cap.txt");
fs.writeFileSync(q,groups.size+"\n"+[...groups.keys()].join("\n")+"\n");
fs.writeFileSync(c,cap.length+" "+cap.join(" ")+"\n");
for(const m of ["window","literal"]){
 const t=cp.spawnSync(path.resolve(bin),[c,m,"0",q],{encoding:"utf8",maxBuffer:64<<20});
 if(t.error)throw t.error;assert.equal(t.status,0,t.stderr);
 assert.equal(t.stdout,expected.join("\n")+"\n");
 const x=t.stderr.trim().split("\n");
 assert.equal(x.length,groups.size);
 let i=0;
 for(const [k,z]of groups){
  const [tag,h,R,found,visits,done]=x[i++].split(" ");
  assert.equal(tag,"QUERY");assert.equal(h+" "+R,k);assert.equal(+found,z.length);
  assert.ok(Number.isSafeInteger(+visits)&&+visits>=+found);assert.equal(done,"COMPLETE");
 }
}
console.log(JSON.stringify({types:groups.size,paths:expected.length,modes:2}));
