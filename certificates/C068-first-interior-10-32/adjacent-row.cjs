"use strict";
const fs=require("node:fs"),a=require("node:assert/strict");
const records=JSON.parse(fs.readFileSync(process.argv[3]??"flow.json"));
function graph(d){
 const byStart=new Map(),afterEnd=new Map();
 for(const [e,q] of d.links){if(!afterEnd.has(e))afterEnd.set(e,[]);afterEnd.get(e).push(q);}
 d.rows.forEach(([q],i)=>{if(!byStart.has(q))byStart.set(q,[]);byStart.get(q).push(i);});
 const T=new Set(d.terminals),Q=new Set(d.roots),starts=[],ends=[],edges=[];
 for(const [i,row] of d.rows.entries()){
  if(Q.has(row[0]))starts.push(i);
  if(T.has(row[1]))ends.push(i);
  for(const q of afterEnd.get(row[1])??[])for(const j of byStart.get(q)??[]){
   if(!row.slice(2).some(x=>d.rows[j].slice(2).includes(x)))edges.push([i,j]);
  }
 }
 return {...d,starts,ends,edges};
}
const mode=process.argv[2];
if(mode==="build"){
 const out=records.map(graph);
 console.log(JSON.stringify(out.map(d=>({rows:d.rows.length,edges:d.edges.length,starts:d.starts.length,ends:d.ends.length}))));
 fs.writeFileSync(process.argv[4]??"rowgraph.json",JSON.stringify(out));
}else{
 a.equal(mode,"check");
 const proofs=JSON.parse(fs.readFileSync(process.argv[4]??"pair-proof.json")),pp=new Map(proofs.map(x=>[x.key,x]));
 a.equal(proofs.length,pp.size);
 const report=[];
 for(const original of records){
  if(!pp.has(original.key))continue;
  const d=graph(original),z=pp.get(d.key);pp.delete(d.key);
  a.equal(z.R,d.R);a.ok([z.P,z.S,z.T].every(Number.isSafeInteger)&&z.P>0);
  a.ok(z.V.length===d.rows.length&&z.V.every(Number.isSafeInteger));
  a.ok(z.W.length===d.classes.length&&z.W.every(Number.isSafeInteger));
  const W=new Map(d.classes.map((x,i)=>[x,z.W[i]]));
  const masses=d.rows.map(row=>row.slice(2).reduce((v,k)=>v+W.get(k),0));
  a.ok(masses.every(Number.isSafeInteger));
  for(const i of d.starts){const v=masses[i]+z.S-z.V[i];a.ok(Number.isSafeInteger(v)&&v<=z.P,"initial");}
  for(const [i,j] of d.edges){const v=masses[j]+z.V[i]-z.V[j];a.ok(Number.isSafeInteger(v)&&v<=z.P,"transition");}
  for(const i of d.ends){const v=z.V[i]+z.T;a.ok(Number.isSafeInteger(v)&&v<=0,"terminal");}
  const sum=z.W.reduce((v,w)=>v+w,z.S+z.T),threshold=d.R*z.P;
  a.ok(Number.isSafeInteger(sum)&&Number.isSafeInteger(threshold)&&sum>threshold,"row bound");
  report.push({key:d.key,count:d.count,rows:d.rows.length,edges:d.edges.length,margin:sum-threshold});
 }
 a.equal(pp.size,0);
 fs.writeFileSync(process.argv[5]??"adjacent-checked.json",JSON.stringify(report));
 console.log(JSON.stringify(report.map(({key,...x})=>x)));
}
