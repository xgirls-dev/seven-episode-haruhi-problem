"use strict";
const fs=require("node:fs"), assert=require("node:assert/strict");
const N=720;
const rotate=s=>s.slice(1)+s[0];
const normal=s=>{const i=s.indexOf("1");return s.slice(i)+s.slice(0,i)};
const O=s=>rotate(s.slice(0,6))+s[6];
const A=s=>s.slice(2,6)+s[1]+s[0]+s[6];
function* perms(s,p=""){
 if(!s){yield p;return}
 for(let i=0;i<s.length;i++)yield* perms(s.slice(0,i)+s.slice(i+1),p+s[i]);
}
const labels=[...perms("234567")].map(s=>"1"+s), id=new Map(labels.map((s,i)=>[s,i]));
const cls=s=>id.get(normal(s));
function catalogue(){
 const rings=new Map(),rotors=new Map(),seeds=new Map();
 for(const seed of perms("1234567")){
  let s=seed;
  const a=[];
  for(let i=0;i<6;i++){a.push(cls(s));s=O(s);}
  assert.equal(s,seed);
  a.sort((a,b)=>a-b);assert.equal(new Set(a).size,6);
  rings.set(a.join(),a);seeds.set(a.join(),seed);
  s=seed;
  const b=[];
  for(let j=0;j<5;j++){for(let i=0;i<5;i++){b.push(cls(s));s=O(s)}b.push(cls(s));s=A(s);}
  assert.equal(s,seed);
  b.sort((a,b)=>a-b);assert.equal(new Set(b).size,30);
  rotors.set(b.join(),b);seeds.set(b.join(),seed);
 }
 assert.equal(rings.size,840);
 return [[...rings.values()],[...rotors.values()],seeds];
}
const [rings,rotors,seeds]=catalogue();
class DSU{
 constructor(n){this.p=Int16Array.from({length:n},(_,i)=>i);this.size=n}
 find(i){while(this.p[i]!==i){this.p[i]=this.p[this.p[i]];i=this.p[i]}return i}
 merge(a,b){a=this.find(a);b=this.find(b);if(a!==b){this.p[b]=a;this.size--}}
 copy(){const o=new DSU(0);o.p=this.p.slice();o.size=this.size;return o}
}
function unite(d,g){for(const v of g)d.merge(g[0],v);}
function simple(d,g){return new Set(g.map(v=>d.find(v))).size===g.length}
function makeRoot(root){
 assert(root.length&&new Set(root).size===root.length&&root.every(i=>Number.isInteger(i)&&i>=0&&i<N));
 const d=new DSU(N);unite(d,root);return d;
}
function ordinaryParts(d){
 const graph=d.copy(), kept=rings.filter(g=>simple(d,g));
 for(const g of kept)unite(graph,g);
 const sizes=new Map();
 for(let i=0;i<N;i++)if(d.find(i)===i){const c=graph.find(i);sizes.set(c,1+(sizes.get(c)||0))}
 return {kept,graph,sizes};
}
function rotorFilter(d,parts){
 const {graph,sizes}=parts;
 return rotors.filter(g=>{
  if(!simple(d,g))return false;
  const n=new Map();
  for(const v of g){const c=graph.find(v);n.set(c,1+(n.get(c)||0))}
  for(const [i,k] of sizes){const a=n.get(i);if(!a||(k-a)%5)return false;}
  return true;
 });
}
function graphStep(d,catalogue){
 const all=Array.from({length:N+catalogue.length},()=>[]), ii=[],jj=[],gg=[];
 function add(u,v,g){
  const e=ii.length;ii.push(u);jj.push(v);gg.push(g);
  all[u].push(e);all[v].push(e);
 }
 let count=0,min=-1;
 for(let j=0;j<catalogue.length;j++){
  const g=catalogue[j];
  if(!simple(d,g))continue;
  count++;
  for(const v of g)add(d.find(v),N+j,j);
 }
 const root=d.find(0), tin=new Int16Array(all.length),low=new Int16Array(all.length),must=new Set();
 let time=0, seen=0;
 function search(u,edge){
  tin[u]=low[u]=++time;
  let below=+(u<N);seen+=below;
  for(const e of all[u]){
   if(e===edge)continue;
   const v=ii[e]^jj[e]^u;
   if(tin[v])low[u]=Math.min(low[u],tin[v]);
   else{
    const k=search(v,e);below+=k;low[u]=Math.min(low[u],low[v]);
    if(k>0&&low[v]>tin[u])must.add(gg[e]);
   }
  }
  return below;
 }
 search(root,-1);
 if(seen!==d.size||5*count<d.size-1)return null;
 for(let i=0;i<N;i++)if(d.find(i)===i&&(min===-1||all[i].length<all[min].length))min=i;
 return {force:[...must].map(i=>catalogue[i]),branch:all[min].map(e=>catalogue[gg[e]])};
}
function solveOrdinary(d,catalogue,limit=0){
 assert.equal((d.size-1)%5,0);
 let nodes=0,forced=0;
 function recurse(d,remaining){
  ++nodes;
  while(d.size>1){
   const s=graphStep(d,catalogue);
   if(s===null)return {status:"impossible"};
   if(s.force.length){
    for(const g of s.force){if(!simple(d,g))return {status:"impossible"};unite(d,g);remaining.push(g);forced++}
    continue;
   }
   if(nodes>limit)return {status:"undecided"};
   let uncertain=false;
   for(const g of s.branch){
    if(nodes>limit){uncertain=true;break}
    const dd=d.copy();unite(dd,g);
    const out=recurse(dd,[...remaining,g]);
    if(out.status==="covered")return out;
    if(out.status==="undecided")uncertain=true;
   }
   return {status:uncertain?"undecided":"impossible"};
  }
  return {status:"covered",rings:remaining};
 }
 return {...recurse(d.copy(),[]),nodes,forced};
}
function solve(root,K,limit=0){
 const d=makeRoot(root);
 if((d.size-1-29*K)<0||(d.size-1-29*K)%5)return {status:"impossible",reason:"cardinality"};
 const parts=ordinaryParts(d);
 if(!K){
  if(parts.sizes.size!==1)return {status:"impossible",reason:"ordinary components",components:parts.sizes.size};
  return solveOrdinary(d,parts.kept,limit);
 }
 assert.equal(K,1);
 const gg=rotorFilter(d,parts);
 let uncertain=0, forced=0,nodes=0;
 for(const g of gg){
  const dd=d.copy();unite(dd,g);
  const r=solveOrdinary(dd,parts.kept,limit);
  forced+=r.forced;nodes+=r.nodes;
  if(r.status==="covered")return {...r,rotor:g,eligible:gg.length,components:parts.sizes.size};
  if(r.status==="undecided")uncertain++;
 }
 return {status:uncertain?"undecided":"impossible",components:parts.sizes.size,eligible:gg.length,undecided:uncertain,forced,nodes};
}
function readProfile(word){
 const edges=new Map(), dist=new Map(), seen=new Set();
 for(let i=0,j=-1;i+6<=word.length;i++){
  const u=word.slice(i,i+6);
  if(new Set(u).size!==6)continue;
  if(j>=0){
   const p=word.slice(j,j+6),w=word.slice(j,j+7);
   if(i===j+1&&new Set(w).size===7){assert(!seen.has(w));seen.add(w)}
   else{assert(!edges.has(p));edges.set(p,u);dist.set(p,i-j)}
  }
  j=i;
 }
 assert.equal(seen.size,5040);
 const mask=[], pathEdges=[], used=new Set();
 const full=s=>s+[..."1234567"].find(c=>!s.includes(c));
 for(let x=word.slice(0,6);x!==undefined;x=edges.get(x)){
  assert(!used.has(x));used.add(x);mask.push(cls(full(x)));
  if(edges.has(x))pathEdges.push([x,edges.get(x),dist.get(x)]);
 }
 const originalRings=[];
 for(const x of edges.keys()){
  if(used.has(x))continue;
  let y=x;const a=[];
  do{assert(y!==undefined&&!used.has(y));used.add(y);a.push(cls(full(y)));assert.equal(edges.get(y),O(full(y)).slice(0,6));y=edges.get(y)}while(y!==x);
  assert.equal(a.length,6);
  originalRings.push(a);
 }
 return {mask,originalRings,pathEdges};
}
function verify(root,R,rotor){
 const d=makeRoot(root), ordinary=new Set(rings.map(r=>r.join()));
 for(const g of [...(rotor?[rotor]:[]),...R]){
  const key=g.slice().sort((a,b)=>a-b).join();
  assert(rotor===g?rotors.some(r=>r.join()===key):ordinary.has(key));
  assert(simple(d,g));
  unite(d,g);
 }
 assert.equal(d.size,1);
}

const seven=(x)=>x+[..."1234567"].find(c=>!x.includes(c));
function corridorCatalogue(){
 const raw="123456", chars="1234567", d=[],to=[];
 for(let n=3;n<=6;n++){
  const start=d.length;
  for(let j=0;j<7**n;j++){
   let i=j,z=raw;
   for(let k=0;k<n;k++,i=Math.floor(i/7))z+=chars[i%7];
   const y=z.slice(n);
   if(new Set(y).size!==6)continue;
   let ok=true;
   for(let k=1;k<n;k++)if(new Set(z.slice(k,k+6)).size===6||raw.slice(k)===y.slice(0,6-k)){ok=false;break}
   if(ok){d.push(n);to.push([...y].map(x=>Number(x)-1))}
  }
  assert.equal(d.length-start,[8,44,296,1440][n-3]);
 }
 d.push(1,2);to.push([1,2,3,4,5,6],[2,3,4,5,1,6]);
 return {d,to};
}
let corridor;
function pathFrom(trace,start="1234567"){
 corridor??=corridorCatalogue();
 let s=start;
 const edges=[], ids=new Set([cls(s)]);
 function step(t,d){edges.push([s.slice(0,6),t.slice(0,6),d]);ids.add(cls(t));s=t;}
 for(const [k,w] of trace){
  if(k>=0)step(seven(corridor.to[k].map(i=>s[i]).join("")),corridor.d[k]);
  for(let i=0;i<w.length;i++){
   for(let j=0;j<Number(w[i]);j++)step(O(s),1);
   if(i+1<w.length)step(A(s),2);
  }
 }
 return {edges,ids:[...ids],tail:s};
}
function makePath(edges,ordinary,rotor){
 const graph=new Map();
 function arc(a,b,d){
  assert.equal(a.slice(d),b.slice(0,6-d)); 
  if(!graph.has(a))graph.set(a,[]);
  graph.get(a).push([b,b.slice(6-d)]);
 }
 for(const p of perms("1234567"))arc(p.slice(0,6),rotate(p).slice(0,6),1);
 for(const e of edges)arc(...e);
 const add=(r,a)=>{
  const key=r.slice().sort((x,y)=>x-y).join(), start=seeds.get(key);
  assert(start);
  let s=start;
  for(let i=0;i<(a?5:1);i++){
   for(let j=0;j<(a?5:6);j++){const t=O(s);arc(s.slice(0,6),t.slice(0,6),1);s=t;}
   if(a){const t=A(s);arc(s.slice(0,6),t.slice(0,6),2);s=t;}
  }
  assert.equal(s,start);
 };
 for(const g of ordinary)add(g,false);
 if(rotor){if(Array.isArray(rotor[0]))for(const g of rotor)add(g,true);else add(rotor,true);}
 const init=edges[0][0], trail=[[init,""]], out=[];
 let count=0;
 while(trail.length){
  const [v]=trail[trail.length-1],e=graph.get(v)?.pop();
  if(e){trail.push(e);count++;}else out.push(trail.pop()[1]);
 }
 assert([...graph.values()].every(a=>!a.length));
 let w=init+out.reverse().join("");
 const found=new Set();
 for(let i=0;i+7<=w.length;i++){
  const s=w.slice(i,i+7);if(new Set(s).size===7)found.add(s);
 }
 assert.equal(found.size,5040);
 return w;
}
function selfTest(file){
 const {mask,originalRings,pathEdges}=readProfile(fs.readFileSync(file,"utf8").trim());
 assert.equal(makePath(pathEdges,originalRings).length,5905);
 verify(mask,originalRings);
 assert.equal(mask.length,390);assert.equal(originalRings.length,66);
 // Contract valid subforests. Each residual forest must remain feasible.
 const seen=new Set(mask), selected=[];
 while(seen.size<N){
  const g=originalRings.find(r=>r.filter(v=>seen.has(v)).length===1);
  assert(g);g.forEach(v=>seen.add(v));selected.push(g);
 }
 for(const k of [35,45,55,60,65]){
  const p=[...new Set([...mask,...selected.slice(0,k).flat()])];
  const out=solve(p,0,3000);
  assert.equal(out.status,"covered");
  verify(p,out.rings);
 }
 // Create independent positive K=1 controls from an explicitly grown forest.
 const rotor=rotors[0], core=new Set(rotor), support=[];
 for(let k=0;k<=7;k++){
  const root=[rotor[0],...labels.map((_,i)=>i).filter(i=>!core.has(i))];
  verify(root,support,rotor);
  const out=solve(root,1,1000);
  assert.equal(out.status,"covered");
  verify(root,out.rings,out.rotor);
  const g=rings.find(r=>r.filter(v=>core.has(v)).length===1);
  assert(g);g.forEach(v=>core.add(v));support.push(g);
 }
 // Two disjoint rotors, with known trees of zero to four rings.
 const a2=rotors[0],b2=rotors.find(g=>g.every(v=>!a2.includes(v)));
 assert(b2);
 const used2=new Set([...a2,...b2]);
 for(let k=0;k<=4;k++){
  const root=[a2[0],b2[0],...labels.map((_,i)=>i).filter(i=>!used2.has(i))];
  const answer=solveTwo(root,1000);
  assert.equal(answer.status,"covered");assert.equal(answer.rings.length,k);
  const g=rings.find(r=>r.filter(v=>used2.has(v)).length===1);
  assert(g);g.forEach(v=>used2.add(v));
 }
 // Three- and four-rotor positives with independently grown trees.
 for(const K of [3,4]){
  const chosen=[],used=new Set();
  while(chosen.length<K){
   const g=rotors.find(x=>x.every(v=>!used.has(v)));
   assert(g);chosen.push(g);g.forEach(v=>used.add(v));
  }
  for(let h=0;h<=3;h++){
   const root=[...chosen.map(g=>g[0]),...labels.map((_,i)=>i).filter(i=>!used.has(i))];
   const out=solveMany(root,K,1000);
   assert.equal(out.status,"covered");assert.equal(out.rings.length,h);
   const g=rings.find(x=>x.filter(v=>used.has(v)).length===1);
   assert(g);g.forEach(v=>used.add(v));
  }
 }
 // Compare the new propagation to the old union-only filter.
 // These are synthetic class masks, not candidate superpermutations.
 const here=new Set(mask),outside=labels.map((_,i)=>i).filter(i=>!here.has(i));
 let unionFail=0, forcedFail=0;
 for(let i=0;i<400;i++){
  const p=mask.slice(); p[i%p.length]=outside[(i*73+19)%outside.length];
  const start=new Set(p), all=new Set(p);
  for(const g of rings)if(g.filter(v=>start.has(v)).length<2)g.forEach(v=>all.add(v));
  if(all.size<N){unionFail++;continue}
  if(solve(p,0,0).status==="impossible")forcedFail++;
 }
 assert.deepEqual([unionFail,forcedFail],[253,102]);
 // Test the zero-deficit, zero-slack chain run exhaustively.
 let traces=[[[-1,"55555"]]];
 const extensions=[], footprintCounts=[], exitCounts=[];
 for(let n=1;n<=4;n++){
  const next=[];
  for(const t of traces)for(let k=0;k<8;k++){
   const p=[...t,[k,"55555"]];
   if(pathFrom(p).ids.length===30*(n+1))next.push(p);
  }
  extensions.push(next.length);
  footprintCounts.push(new Set(next.map(t=>pathFrom(t).ids.sort((a,b)=>a-b).join())).size);
  const exits=new Set(next.map(t=>pathFrom(t).tail));
  exitCounts.push(exits.size);
  if(next.length){
   function rep(switchLast){
    return [[-1,"55555"],...Array.from({length:n},(_,i)=>[switchLast&&i===n-1?6:0,"55555"])];
   }
   const check=[rep(false),rep(true)];
   for(const t of check)assert(next.some(p=>JSON.stringify(p)===JSON.stringify(t)));
   assert.deepEqual(new Set(check.map(t=>pathFrom(t).tail)),exits);
  }
  traces=next;
 }
 assert.deepEqual(extensions,[2,4,8,0]);
 assert.deepEqual(footprintCounts,[1,1,1,0]);
 assert.deepEqual(exitCounts,[2,2,2,0]);

 const hall=[];
 for(let n=1;n<=5;n++){
  let s="1234567",step=0, repeat=0;
  const seen=new Set([cls(s)]);
  for(const op of "oooooq"+"ooooq".repeat(n)+"ooooo"){
   step++;
   if(op==="q"){s=rotate(s);continue;}
   s=O(s);
   if(seen.has(cls(s))){repeat=step;break;}
   seen.add(cls(s));
  }
  hall.push(repeat);
 }
 assert.deepEqual(hall,[16,21,26,31,35]);
 assert.equal(pathFrom([[-1,"5"],[1788,"5"]]).ids.length,10);
 assert.equal(pathFrom([[-1,"4"],[1789,"4"]]).ids.length,9);
 console.log({rings:rings.length,rotors:rotors.length,unionFail,forcedFail,extensions,hall});

}
function solveTwo(root,limit=0){
 const d=makeRoot(root);
 if(d.size-1<58||(d.size-1-58)%5)return {status:"impossible",reason:"cardinality"};
 const parts=ordinaryParts(d),has=new Set(parts.kept.flat()),required=[];
 const rr=d.find(root[0]);
 for(let i=0;i<N;i++)if(d.find(i)===i&&i!==rr&&!has.has(i))required.push(i);
 // Each outside class on no eligible ordinary ring must be
 // supplied by one of the two actual rotors.
 const pos=new Map(required.map((v,i)=>[v,1n<<BigInt(i)])),all=(1n<<BigInt(required.length))-1n;
 const candidates=rotors.filter(g=>simple(d,g)).map(g=>[g,g.reduce((b,v)=>b|(pos.get(v)||0n),0n)]);
 if(candidates.reduce((a,[,b])=>a|b,0n)!==all)return {status:"impossible",reason:"uncovered class"};
 let pairs=0,undecided=0;
 for(let i=0;i<candidates.length;i++){
  const [a,pa]=candidates[i],dd=d.copy();unite(dd,a);
  for(let j=i+1;j<candidates.length;j++){
   const [b,pb]=candidates[j];if((pa|pb)!==all||!simple(dd,b))continue;
   const end=dd.copy();unite(end,b);pairs++;
   const ext=ordinaryParts(end);
   if(ext.sizes.size!==1)continue;
   const sol=solveOrdinary(end,ext.kept,limit);
   if(sol.status==="covered")return {...sol,rotors:[a,b],pairs};
   if(sol.status==="undecided")undecided++;
  }
 }
 return {status:undecided?"undecided":"impossible",reason:undecided?"tree search":"rotor pair obstruction",pairs,undecided};
}
function solveMany(root,K,limit=0){
 if(K===2)return solveTwo(root,limit);
 if(K<2)return solve(root,K,limit);
 assert(K===3||K===4);
 const d=makeRoot(root), parts=ordinaryParts(d);
 if(d.size-1<29*K||(d.size-1-29*K)%5)return {status:"impossible",reason:"cardinality"};
 const has=new Set(parts.kept.flat()),required=[];
 const rr=d.find(root[0]);
 for(let i=0;i<N;i++)if(d.find(i)===i&&i!==rr&&!has.has(i))required.push(i);
 const pos=new Map(required.map((v,i)=>[v,1n<<BigInt(i)])),all=(1n<<BigInt(required.length))-1n;
 const candidates=rotors.filter(g=>simple(d,g)).map(g=>[g,g.reduce((b,v)=>b|(pos.get(v)||0n),0n)]);
 if(candidates.reduce((a,[,b])=>a|b,0n)!==all)return {status:"impossible",reason:"uncovered class"};
 const cache=new Set();
 let count=0, stale=false;
 const dfs=(D,used,seen)=>{
  if(++count>50000){stale=true;return null;}
  const key=used.slice().sort((a,b)=>a-b).join(":");
  if(cache.has(key))return null;
  cache.add(key);
  if(used.length===K){
   if(seen!==all)return null;
   const ext=ordinaryParts(D);
   if(ext.sizes.size!==1)return null;
   const sol=solveOrdinary(D,ext.kept,limit);
   if(sol.status==="covered")return {...sol,rotors:used.map(i=>candidates[i][0])};
   if(sol.status==="undecided")stale=true;
   return null;
  }
  const possible=[];
  for(let i=0;i<candidates.length;i++){
   if(used.includes(i)||!simple(D,candidates[i][0]))continue;
   possible.push(i);
  }
  const union=possible.reduce((a,i)=>a|candidates[i][1],seen);
  if(union!==all)return null;
  let options=possible;
  for(const [,bit] of pos)if(!(bit&seen)){
   const a=possible.filter(i=>candidates[i][1]&bit);
   if(a.length<options.length)options=a;
  }
  for(const i of options){
   if(count>50000)break;
   const [g,c]=candidates[i],T=D.copy();unite(T,g);
   const res=dfs(T,[...used,i],seen|c);
   if(res)return res;
  }
  return null;
 };
 return dfs(d,[],0n)||{status:stale?"undecided":"impossible",reason:stale?"tree search":"rotor tuple obstruction",nodes:count};
}
module.exports={solve,solveTwo,solveMany,verify,readProfile,labels,rings,rotors,pathFrom,makePath,corridorCatalogue};
if(require.main===module&&process.argv[2]==="--self-test"){
 selfTest(process.argv[3]);
}else if(require.main===module&&process.argv[2]==="--profiles"){
 const input=fs.readFileSync(process.argv[3],"utf8").trim().split("\n").filter(Boolean);
 const limit=Number(process.argv[4]||0), seen=new Set(), counts={impossible:0,undecided:0,covered:0};
 for(const line of input){
  const [ks,hex,route]=line.split(":");
  if(seen.has(ks+":"+hex))continue;
  seen.add(ks+":"+hex);
  const mask=BigInt("0x"+hex),root=labels.map((_,i)=>i).filter(i=>((mask>>BigInt(i))&1n)!==0n),K=Number(ks);
  const trace=route.split(";").filter(Boolean).map(x=>{const [k,w]=x.split(",");return [Number(k),w]});
  const {edges,ids}=pathFrom(trace);
  assert.deepEqual(new Set(ids),new Set(root));
  const r=solve(root,K,limit);
  counts[r.status]++;
  if(r.status==="covered"){
   verify(root,r.rings,r.rotor);
   const w=makePath(edges,r.rings,r.rotor);assert.equal(w.length,5904);
   console.log(w);break;
  }
 }
 console.error({input:input.length,unique:seen.size,...counts});
}else if(require.main===module){
 const profile=JSON.parse(fs.readFileSync(process.argv[2],"utf8"));
 const K=Number(process.argv[3]||0),limit=Number(process.argv[4]||0);
 const result=solve(profile,K,limit);
 console.log(JSON.stringify({...result,rings:result.rings?.length,rotor:result.rotor?.map(i=>labels[i])}));
}
