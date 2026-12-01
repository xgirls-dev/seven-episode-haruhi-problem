"use strict";
const fs=require("node:fs"),cp=require("node:child_process"),path=require("node:path"),assert=require("node:assert/strict");
const two=require("./verify-defect17-two-link-packing.js");
const [specfile,num,lossText,chain,capfile]=process.argv.slice(2),id=Number(num),loss=Number(lossText??"0");
assert.ok(specfile&&chain&&capfile&&Number.isSafeInteger(id)&&id>=0&&id<256&&Number.isSafeInteger(loss)&&loss>=0&&loss<=2);
const {D,P}=JSON.parse(fs.readFileSync(specfile)),s=id>>6,h=id&63,tmp=path.resolve(path.dirname(specfile),"native-role-query-"+process.pid+".txt");
const cache=new Map();
try{
 function make(mode,opts){
  const key=mode+":"+JSON.stringify(opts);
  if(cache.has(key))return cache.get(key);
  fs.writeFileSync(tmp,opts.length+"\n"+opts.map(x=>x.join(" ")).join("\n")+"\n");
  const r=cp.spawnSync(path.resolve(chain),[path.resolve(capfile),mode,"0",tmp],{encoding:"utf8",maxBuffer:64<<20});
  if(r.error||r.status!==0||r.stderr.includes("BOUNDED"))throw Error("role generation limit");
  const reports=r.stderr.trim().split("\n");
  const db=r.stdout.trim().split("\n").filter(Boolean).map(l=>{
   const [h,r,exit,n,...es]=l.split(" ");assert.equal(es.length,+n);assert.ok(es.length===6*r-h);return {exit,es};
  });
  assert.equal(reports.length,opts.length);assert.equal(reports.reduce((n,z)=>n+Number(z.split(" ")[3]),0),db.length);
  const x={db};cache.set(key,x);return x;
 }
 const B=two.twoLinkCatalogues(D,P,{makeCatalogue:(_c,o)=>make("window",o)}),L=two.twoLinkCatalogues(D,P,{makeCatalogue:(_c,o)=>make("literal",o)});
 const cap=B.capAt(s,h),target=cap-loss;assert.ok(target>0);
 const a=B.at(s,h,target),b=L.at(s,h,target);
 assert.deepEqual(a,b);
 const all=[];function rec(p,t){if(!t){all.push(p);return;}for(let i=0;i<t.length;i++)rec(p+t[i],t.slice(0,i)+t.slice(i+1));};rec("0","123456");
 const idx=new Map(all.map((v,i)=>[v,i]));assert.equal(idx.size,720);
 const size=6*a.R-h;assert.ok(size>0&&size<=720);assert.ok(a.rows.length<=1200);
 const body=a.rows.map(q=>q.map(w=>{assert.ok(idx.has(w));return idx.get(w);}).sort((x,y)=>x-y).join(" ")).sort();
 console.log(JSON.stringify({id,cap,loss,rows:a.R,raw:a.raw,size,n:body.length,body}));
}catch(e){console.error(String(e));process.exitCode=2;}
finally{if(fs.existsSync(tmp))fs.unlinkSync(tmp);}
