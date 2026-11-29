"use strict";
// Exact bounded controls for the zero-rotor branch.
function exact0(root,rings,limit=250000){
 const N=720,miss=new Uint8Array(N).fill(1),col=Array.from({length:N},()=>[]),rows=[],by=[],ds=Int16Array.from({length:N},(_,i)=>i),size=new Int16Array(N).fill(1);
 for(const c of root){miss[c]=0;ds[c]=root[0];}size[root[0]]=root.length;
 for(let i=0;i<rings.length;i++){const g=rings[i],hits=g.filter(c=>!miss[c]);by[i]=[];if(hits.length>1)continue;
  for(const p of hits.length?hits:g){const c=g.filter(v=>v!==p),id=rows.length;by[i].push(id);rows.push({i,c});for(const v of c)col[v].push(id);}
 }
 const active=new Uint8Array(rows.length).fill(1),counts=Int16Array.from(col,g=>g.length),trail=[],ua=[],ub=[],sel=[];let visits=0,cap=false;
 const find=i=>{while(ds[i]!==i)i=ds[i];return i;};
 function join(a,b){a=find(a);b=find(b);if(a===b)throw Error("cycle");if(size[a]<size[b])[a,b]=[b,a];ds[b]=a;size[a]+=size[b];ua.push(a);ub.push(b);}
 function del(i){if(active[i]){active[i]=0;trail.push(i);for(const v of rows[i].c)counts[v]--;}}
 function recover(t,u){while(trail.length>t){const i=trail.pop();active[i]=1;for(const v of rows[i].c)counts[v]++;}while(ua.length>u){const a=ua.pop(),b=ub.pop();ds[b]=b;size[a]-=size[b];}}
 const rr=new Int16Array(6);
 function go(n){
  if(++visits>limit){cap=true;return false;}
  if(!n)return size[find(root[0])]===N;
  let c=-1,m=32767;for(let j=0;j<N;j++)if(miss[j]&&counts[j]<m){m=counts[j];c=j;if(!m)return false;}
  if(c<0)throw Error("missing cardinality");
  for(const id of col[c])if(active[id]){
   const {i,c}=rows[id],g=rings[i];let m=0;
   for(const v of g){const a=find(v);let k=0;while(k<m&&rr[k]!==a)k++;if(k<m)break;rr[m++]=a;}
   if(m!==6)continue;
   const t=trail.length,u=ua.length;
   for(let j=1;j<6;j++)join(g[0],g[j]);
   for(const r of by[i])del(r);
   for(const v of c){if(!miss[v])throw Error("already covered");for(const r of col[v])del(r);miss[v]=0;}
   sel.push(i);if(go(n-5))return true;sel.pop();
   for(const v of c)miss[v]=1;recover(t,u);
   if(cap)return false;
  }
  return false;
 }
 const ok=go(N-root.length);return {status:ok?"covered":cap?"undecided":"impossible",visits,selected:ok?sel:[]};
}
function setup(api,rows,ex,max=3){
 const aa=require("node:assert/strict");
 const {pathFrom,rings,labels,corridorCatalogue,makePath}=api;
const states=[];function perm(x,t=""){if(!x){states.push(t);return;}for(let i=0;i<x.length;i++)perm(x.slice(0,i)+x.slice(i+1),t+x[i]);}perm("1234567");
const sid=new Map(states.map((s,i)=>[s,i])),ci=new Map(labels.map((s,i)=>[s,i])),normal=s=>{const k=s.indexOf("1");return s.slice(k)+s.slice(0,k);};
const numeric=states.map(s=>Uint8Array.from(s,x=>Number(x)-1)),code=p=>{let v=0;for(let j=0;j<6;j++)v=7*v+p[j];return v;};
const codeId=new Uint16Array(117649);numeric.forEach((p,i)=>codeId[code(p)]=i);
const cls=Uint16Array.from(states,s=>ci.get(normal(s))),to=corridorCatalogue().to.slice(0,8);
const rel=(p,t)=>{const a=numeric[p],b=numeric[t];let r=0;for(let j=0;j<6;j++)r=7*r+a[b[j]];return codeId[r];};
const L=new Uint16Array(5040*720),I=new Uint16Array(5040),T=new Uint16Array(5040*8),ref=labels.map(s=>sid.get(s));
for(let i=0;i<5040;i++){const a=numeric[i],v=new Uint8Array(7);for(let j=0;j<7;j++)v[a[j]]=j;I[i]=codeId[code(v)];
 for(let c=0;c<720;c++)L[i*720+c]=cls[rel(i,ref[c])];
 for(let k=0;k<8;k++){let q=0;for(let j=0;j<6;j++)q=7*q+a[to[k][j]];T[i*8+k]=codeId[q];}
}
const put=(m,v)=>m[v>>>5]|=1<<(v&31),b=Array.from({length:25},()=>Array.from({length:10},()=>[])),sh=[];
for(const row of rows){const [ds,ms,w]=row.split(" "),d=+ds,m=+ms;const r=pathFrom([[-1,w]]),x=new Uint32Array(23);for(const i of r.ids)put(x,i);
 const y={d,m,w,x,ids:r.ids,tail:sid.get(r.tail)};b[d][m].push(y);sh.push(y);}
const E=Array.from({length:max+1},()=>Array.from({length:25},()=>Array.from({length:10},()=>[])));
for(let u=0;u<=24;u++)for(let m=0;m<=9;m++)E[1][u][m]=b[u][m];
for(let n=2;n<=max;n++)for(let u=0;u<=24;u++)for(let m=0;m<=9;m++)
 E[n][u][m]=sh.filter(x=>x.d<=u&&x.m<=m&&E[n-1][u-x.d][m-x.m].length);
function hex(occ){let h=0n;for(let i=22;i>=0;i--)h=(h<<32n)|BigInt(occ[i]);return h;}
const incident=Array.from({length:720},()=>[]);
for(const ir of rings){const g=Uint16Array.from(ir);for(const v of g)incident[v].push(g);}
function supportable(h){
 const occ=new Uint32Array(23);
 for(let i=0;i<23;i++){occ[i]=Number(h&0xffffffffn);h>>=32n;}
 function has(v){return (occ[v>>>5]>>>(v&31))&1;}
 for(let v=0;v<720;v++)if(!has(v)){
  let yes=false;
  for(const g of incident[v]){
   let n=0;for(const w of g){n+=has(w);if(n>1)break;}
   if(n<=1){yes=true;break;}
  }
  if(!yes)return false;
 }
 return true;
}
return function run(D,cap=250000,canonical=false,minStart=0,maxStart=24){
 const seen=new Map(),route=[];let tries=0,traces=0;
 function recurse(occ,pts,tail,ru,rm,n,minD){
  for(let k=0;k<8;k++){
   const next=T[tail*8+k],r=I[next]*720,f=next*720,t=new Uint32Array(23);
   for(const v of pts)put(t,L[r+v]);
   for(const y of E[n][ru][rm]){
    if(canonical&&(n===1?y.d<minD:ru-y.d<minD))continue;
    tries++;let i=0;while(i<23&&!(y.x[i]&t[i]))i++;if(i!==23)continue;
    const z=occ.slice(),lst=n>1?pts.slice():null;
    for(const v of y.ids){const w=L[f+v];put(z,w);if(lst)lst.push(w);}
    route.push([k,y.w]);
    if(n===1){const h=hex(z);traces++;if(!seen.has(h))seen.set(h,route.slice());}
    else recurse(z,lst,rel(next,y.tail),ru-y.d,rm-y.m,n-1,minD);
    route.pop();
   }
  }
 }
 for(const x of sh){
   if(x.d<minStart||x.d>maxStart||(canonical&&2*x.d>24))continue;
   if(!E[D][24-x.d][9-x.m].length)continue;
   route.push([-1,x.w]);recurse(x.x,x.ids,x.tail,24-x.d,9-x.m,D,x.d);route.pop();
 }
 let support=0,reject=0,undecided=0,cover=0,max=0,visits=0;
 const deferred=[],supported=[];
 for(const [h,t] of seen){
  if(!supportable(h))continue;
  support++;
  const r=pathFrom(t),hh=r.ids.reduce((m,i)=>m|(1n<<BigInt(i)),0n);aa.equal(h,hh);aa.equal(r.ids.length,240+30*D);
  const ans=ex(r.ids,rings,cap);visits+=ans.visits;max=Math.max(max,ans.visits);
  supported.push([h.toString(16),ans.status]);
  if(ans.status==="impossible")reject++;
  else if(ans.status==="undecided"){undecided++;deferred.push([h.toString(16),t]);}
  else {cover++;const w=makePath(r.edges,ans.selected.map(i=>rings[i]));throw Error("Candidate of length "+w.length+": "+w);}
 }
 return {D,tries,traces,profiles:seen.size,support,reject,undecided,cover,max,visits,supported,deferred};
};
}

const fs=require("node:fs"),assert=require("node:assert/strict"),api=require("./verify-u22-ring.js");
const rows=fs.readFileSync(process.argv[2],"utf8").trim().split("\n").sort();
assert.equal(rows.length,43779);
const bank=rows.join("\n")+"\n";let digest=2166136261;
for(let i=0;i<bank.length;i++)digest=Math.imul(digest^bank.charCodeAt(i),16777619)>>>0;
assert.equal(digest,2882643434);
const index=Number(process.argv[3]??0);
assert(Number.isInteger(index)&&index>=0&&index<=6);
if(index===6){
 const {pathFrom,rings}=api,full=(1n<<720n)-1n,mask=g=>g.reduce((m,i)=>m|(1n<<BigInt(i)),0n);
 const ringMasks=rings.map(mask),done=new Set();
 let support=0,visits=0,max=0;
 for(const row of rows)if(row.startsWith("24 9 ")){
  const {ids,edges}=pathFrom([[-1,row.slice(5)]]);assert.equal(ids.length,240);assert.equal(edges.length+1,240);
  const h=mask(ids);if(done.has(h))continue;done.add(h);
  let u=h;for(const r of ringMasks){const a=r&h;if(!(a&(a-1n)))u|=r;}
  if(u!==full)continue;support++;
  const x=exact0(ids,rings,250000);assert.equal(x.status,"impossible");
  visits+=x.visits;max=Math.max(max,x.visits);
 }
 assert.equal(done.size,474);assert.equal(support,98);
 console.log(JSON.stringify({D:0,profiles:done.size,support,rejected:support,visits,max}));
}else{
const run=setup(api,rows,exact0,3);
const checks=[
 [3,true,0,3,135976744,119545,101311,371],[3,true,4,5,59681768,49591,40318,185],
 [3,true,6,7,29604416,25080,19556,94],[3,true,8,12,25872192,23102,15230,74],
 [1,true,0,12,680632,5338,5328,307],[2,false,0,24,32525248,85985,77052,1445],
];
const [D,canonical,lo,hi,tries,traces,profiles,support]=checks[index];
const r=run(D,250000,canonical,lo,hi);
assert.deepEqual([r.tries,r.traces,r.profiles,r.support,r.reject,r.cover,r.undecided],[tries,traces,profiles,support,support,0,0]);
console.log(JSON.stringify({D,canonical,lo,hi,tries,traces,profiles,support,rejected:r.reject,visits:r.visits}));

}
