"use strict";
const A=require("node:assert/strict");
module.exports=()=>{
 const {bank,pair,key}=require("./read-defect17-cached-pair-matrix.js")(),sharp=require("./read-defect17-triple-bank-sharp.js")(),m=require("./defect17-quadruple-bank-683.json");
 A.equal(sharp.maximum,558);A.equal(require("./defect17-quadruple-bank-692.json").upper,692);A.equal(m.upper,683);A.deepEqual(m.band,[684,692]);
 const orig=require("./defect17-capped-support-expanded.json").support.neg,adj=require("./defect17-complement-adjacency.json");
 const antecedent=new Set([...orig,...[102,101,100,99,98,97,96].flatMap(w=>adj[w].plans.map(x=>x.parts.flat()))].map(key));
 const bad=new Set(orig.filter(p=>p.length===3).map(key)),prior=require("./defect17-ordinary-triple-repairs.json");
 let z=0;
 for(const p of prior.plans){
  if(p.kind==="repair"){A.ok(antecedent.has(key(p.ids)));bad.add(key(p.ids));}
  else if(prior.results[z].split(" ")[9]==="-1")bad.add(key(p.ids));
  z+=p.groups.length;
 }
 A.equal(z,prior.results.length);
 const pairPos=[[0,1],[0,2],[0,3],[1,2],[1,3],[2,3]],tripPos=[[0,1,2],[0,1,3],[0,2,3],[1,2,3]];
 const expected=new Set();let loadCount=0,pairCount=0;
 for(let a=0;a<bank.length;a++)for(let b=a;b<bank.length;b++)for(let c=b;c<bank.length;c++)for(let d=c;d<bank.length;d++){
  const p=[bank[a],bank[b],bank[c],bank[d]],ids=p.map(u=>u.id),load=p.reduce((t,u)=>t+u.size,0);
  if(load<m.band[0]||load>m.band[1])continue;
  loadCount++;
  if(!pairPos.every(u=>pair.get(key(u.map(i=>ids[i])))))continue;
  pairCount++;
  if(tripPos.some(u=>u.reduce((t,i)=>t+p[i].size,0)>sharp.maximum||bad.has(key(u.map(i=>ids[i])))))continue;
  expected.add(key(ids));
 }
 A.deepEqual([loadCount,pairCount,expected.size],m.population);
 A.deepEqual(m.shards,["defect17-quadruple-bank-683-1.json","defect17-quadruple-bank-683-2.json"]);
 const rows=m.shards.flatMap(name=>require("./"+name)),by=new Map(bank.map(x=>[x.id,x]));
 A.equal(rows.length,expected.size);
 const chosen=[],results=[],neg=[],counts=[0,0,0];
 for(const [i,[ids,order,line]]of rows.entries()){
  A.ok(expected.delete(key(ids)));A.deepEqual(order.slice().sort(),[0,1,2,3]);
  const role=order.map(j=>by.get(ids[j])),load=role.reduce((n,u)=>n+u.size,0),s=line.split(" ");
  A.deepEqual(s.slice(0,3),["CASE",String(i),String(load)]);A.equal(s.length,19);
  A.equal(+s[3],5040*role[0].n*role[1].n);A.equal(+s[6],5040*role[2].n*role[3].n);
  A.ok(+s[3]>=+s[4]&&+s[4]>=+s[5]&&+s[5]>0&&+s[6]>=+s[7]&&+s[7]>=+s[8]&&+s[8]>0);
  A.equal(+s[11],0);A.deepEqual(s.slice(12),Array(7).fill("-1"));for(let j=0;j<3;j++)counts[j]+=+s[9+j];
  chosen.push({i,ids,order,load,role});results.push(line);neg.push(ids);
 }
 A.equal(expected.size,0);A.deepEqual(counts,m.counters);
 return {...m,chosen,results,neg};
};
