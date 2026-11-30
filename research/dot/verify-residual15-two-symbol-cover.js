// A self-contained replay of the relaxed two-symbol giant-ring scan.
// Run with: node verify-residual15-two-symbol-cover.js
// It never treats a relaxation survivor as a ring witness.

const ps=[], idx=new Map();
function perm(s,t){if(!t){idx.set(s,ps.length);ps.push(s);return;}for(let i=0;i<t.length;i++)perm(s+t[i],t.slice(0,i)+t.slice(i+1));}
perm("","0123456");
const cls=ps.map(p=>idx.get(p.slice(p.indexOf('0'))+p.slice(0,p.indexOf('0')))), tau=ps.map(p=>idx.get(p.slice(1,6)+p[0]+p[6])), end=ps.map(p=>p[6]+p.slice(0,6)), sym=ps.map(p=>+p[6]), unt=[];
tau.forEach((q,i)=>unt[q]=i);
function wt(a,b){for(let i=1;i<=7;i++)if(a.slice(i)===b.slice(0,7-i))return i;}
const W=(a,b)=>wt(end[a],ps[b]), F=ps.map(()=>[]), B=ps.map(()=>[]), A=ps.map(()=>[]), I=ps.map(()=>[]);
for(let p=0;p<5040;p++){
 const s=end[p]; 
 for(let i=0;i<3;i++)for(let j=0;j<3;j++)if(i!==j){
  const q=idx.get(s.slice(3)+s[i]+s[j]+s[3-i-j]);
  if(W(p,q)===3&&cls[p]!==cls[q]){F[p].push(q);B[q].push(p);}
 }
 A[p].push(tau[p],...F[p]);for(const q of A[p])I[q].push(p);
}
const used=new Uint8Array(720), ep=[], suffix=[];
function plain(e,m,h){const n=ep.length;for(let l=1;l<=6;l++,e=tau[e]){
 if(used[cls[e]])break;used[cls[e]]=1;ep.push(e);
 const hh=h+6-l;if(hh>2)continue;
 if(m===9&&hh===2)suffix.push(ep.slice());
 if(m<9)for(const q of F[e])plain(q,m+1,hh);
 }while(ep.length>n)used[cls[ep.pop()]]=0;
}
plain(0,1,0);if(suffix.length!==1||suffix[0].length!==52||end[suffix[0].at(-1)]!=="6213540")throw Error("suffix");
const es=suffix[0], masks=new Map();for(const p of es)used[cls[p]]=1;
let total=0,shorter=0;
function free(y){
 let n=y.length,f=y[0],l=y[n-1],rot=W(l,f),e=y.map((q,j)=>j?W(y[j-1],q):0);
 if(e.some(v=>v>rot))return true;
 for(let i=1;i<n-1;i++)for(let j=i+1;j<n;j++){
 const u=W(l,y[i]),v=W(y[i-1],y[j]),z=W(y[j-1],f);
 if(e[i]+e[j]>Math.min(u+v,z+v,u+z))return true;
 }return false;
}
function kernel(p,r){const n=ep.length;for(let j=0;j<6&&!used[cls[p]];j++,p=unt[p]){used[cls[p]]=1;ep.push(p);}
 if(ep.length===n+6){
 if(r===5){++total;const y=ep.slice().reverse().concat(es);
 if(free(y))shorter++;
 else {const key=Array.from(used).join("");if(!masks.has(key))masks.set(key,{u:used.slice(), ys:[]});masks.get(key).ys.push(y);}
 }else for(const q of B[ep.at(-1)])if(!used[cls[q]])kernel(q,r+1);
 }while(ep.length>n)used[cls[ep.pop()]]=0;
}
for(let p=0;p<5040;p++)if(!used[cls[p]]&&W(p,es[0])===5)kernel(p,1);
if(total!==24||shorter!==2||masks.size!==11||[...masks.values()].some(m=>m.ys.length!==2))throw Error([total,shorter,masks.size]);
const phases=Array.from({length:720},()=>[]);cls.forEach((c,p)=>phases[c].push(p));

const n=5040, N=720, active=new Uint8Array(n), work=new Uint8Array(n), mi=new Int16Array(N), mo=new Int16Array(N), pi=new Int16Array(N), po=new Int16Array(N);
const Al=Array.from({length:n},()=>[]), Il=Array.from({length:n},()=>[]);
function scc(b,vs){
 work.fill(0);const st=[b];work[b]=1;
 while(st.length){const p=st.pop();for(const q of A[p])if(active[q]&&!(work[q]&1)){work[q]|=1;st.push(q);}}
 st.push(b);work[b]|=2;
 while(st.length){const p=st.pop();for(const q of I[p])if(active[q]&&work[q]===1){work[q]=3;st.push(q);}}
}
function update(x,src,dst){const t=x[src]; if(t===-1)x[src]=dst; else if(t!==dst)x[src]=-2;}
// A unique predecessor or successor class must use that same class
// on both ends of the join; delete arcs that conflict with that fact.
function propagate(vs){
 for(const p of vs){Al[p].length=0;Il[p].length=0;}
 for(const p of vs)for(const q of A[p])if(active[q]){Al[p].push(q);Il[q].push(p);}
 let dead=0;
 for(;;){
  mi.fill(-1);mo.fill(-1);pi.fill(-1);po.fill(-1);
  let changed=false;
  for(const p of vs)if(active[p]){
   const c=cls[p];let a=-1,b=-1;
   for(const q of Al[p]){const k=cls[q];if(active[q]&&(po[k]<0||po[k]===c)&&(pi[c]<0||pi[c]===k)){a=a===-1||a===k?k:-2;}}
   for(const q of Il[p]){const k=cls[q];if(active[q]&&(pi[k]<0||pi[k]===c)&&(po[c]<0||po[c]===k)){b=b===-1||b===k?k:-2;}}
   if(a===-1||b===-1||(a>=0&&a===b)){active[p]=0;changed=true;dead++;}
  }
  // Aggregate mandatory neighboring classes from live phases.
  for(const p of vs)if(active[p]){
   const c=cls[p];let a=-1,b=-1;
   for(const q of Al[p])if(active[q]){const k=cls[q];a=a===-1||a===k?k:-2;}
   for(const q of Il[p])if(active[q]){const k=cls[q];b=b===-1||b===k?k:-2;}
   if(a!==-1)update(mo,c,a);if(b!==-1)update(mi,c,b);
  }
   for(let c=0;c<N;c++){
   if(mo[c]===-1||mi[c]===-1){if(phases[c].some(p=>work[p]===3))return -1;continue;}
   if(mo[c]>=0){const d=mo[c];if(po[d]>=0&&po[d]!==c)return -1;po[d]=c;}
   if(mi[c]>=0){const d=mi[c];if(pi[d]>=0&&pi[d]!==c)return -1;pi[d]=c;}
  }
  for(const p of vs)if(active[p]){
   const c=cls[p];
   for(let k=Al[p].length-1;k>=0;k--){const q=Al[p][k],d=cls[q];if(!active[q]||(po[d]>=0&&po[d]!==c)||(pi[c]>=0&&pi[c]!==d)){
    Al[p][k]=Al[p].at(-1);Al[p].pop();
    const j=Il[q].indexOf(p);if(j<0)throw Error("arc");Il[q][j]=Il[q].at(-1);Il[q].pop();changed=true;
   }}
  }
  if(!changed)return dead;
 }
}
function scan(m){
 const u=m.u;let row=0,min=1000,max=0, match=0, post=0, degree=0,reach=0,pruned=0,kept=0,shrunk=0,no=0;
 for(let j=0;j<7;j++)for(let k=j+1;k<7;k++){
  const b0=ps.map((p,q)=>!u[cls[q]]&&(sym[q]===j||sym[q]===k)?1:0), v0=[];
  b0.forEach((d,p)=>{if(d)v0.push(p);});
  for(let b=0;b<n;b++)if(u[cls[b]]){
   active.set(b0);active[b]=1;
   if(!A[b].some(q=>active[q])||!I[b].some(q=>active[q])){degree++;continue;}
   scc(b,v0);
   let fail=false;for(let c=0;c<N;c++)if(!u[c]&&!phases[c].some(p=>work[p]===3)){fail=true;break;}
   if(fail){reach++;continue;}
   const vs=[b];
   for(const p of v0)if(work[p]===3)vs.push(p);else active[p]=0;
   if(!matching(vs,u,b,false)){match++;continue;} const r=propagate(vs);if(r<0)pruned++;else if(!matching(vs,u,b,true)){post++;}else{const v=runCover(vs,b,true);min=Math.min(min,v); max=Math.max(max,v);if(v>120){row++;continue;} kept++;if(r)shrunk++;else no++;}
  }
 }
 return {row,min,max,degree,reach,match,pruned,post,kept,shrunk,no};
}

const ca=Array.from({length:720},()=>[]), u2v=new Int16Array(720), v2u=new Int16Array(720), dist=new Int16Array(720), qqq=new Int16Array(720), req=[];
// A single ring implies a perfect bipartite matching of classes.
function matching(vs,u,b,post){
 req.length=0;
 for(let c=0;c<720;c++)if(!u[c]||c===cls[b]){req.push(c);ca[c].length=0;}
 for(const p of vs)if(active[p]){const e=ca[cls[p]];for(const q of (post?Al[p]:A[p]))if(active[q]&&!e.includes(cls[q]))e.push(cls[q]);}
 u2v.fill(-1);v2u.fill(-1);
 // Cheap maximal matching before the alternating-path search.
 let mag=0;
 for(const c of req){const x=ca[c].find(d=>v2u[d]===-1);if(x!==undefined){u2v[c]=x;v2u[x]=c;mag++;}}
 function dfs(c){
  for(const d of ca[c]){const e=v2u[d];
   if(e===-1||(dist[e]===dist[c]+1&&dfs(e))){u2v[c]=d;v2u[d]=c;return true;}
  }
  dist[c]=-1;return false;
 }
 while(mag<req.length){
  dist.fill(-1);let lo=0,hi=0,exit=false;
  for(const c of req)if(u2v[c]===-1){dist[c]=0;qqq[hi++]=c;}
  while(lo<hi){const c=qqq[lo++];for(const d of ca[c]){const e=v2u[d];if(e===-1)exit=true;else if(dist[e]===-1){dist[e]=dist[c]+1;qqq[hi++]=e;}}}
  if(!exit)return false;
  let step=0;for(const c of req)if(u2v[c]===-1&&dfs(c))step++;
  if(!step)throw Error("augment");
  mag+=step;
 }
 return true;
}

const orb=new Int16Array(5040), todo=new Uint8Array(5040), O0=new Int16Array(720), O1=new Int16Array(720), need=new Uint8Array(500), ra=Array.from({length:500},()=>[]), vm=new Int16Array(500), taken=new Int32Array(500);let stamp=0;
// Each path or cycle of available tau edges is a potential row segment.
 // An actual row cannot cross from one segment to another.
function runCover(vs,b,post){
 for(const p of vs)todo[p]=active[p];
 const color=sym[vs[1]]; let id=0;
 function link(p,q){return active[q]&&(!post||Al[p].includes(q));}
 for(const p of vs)if(todo[p]){
  todo[p]=0;orb[p]=id;let q=tau[p], prev=p;
  while(todo[q]&&link(prev,q)){todo[q]=0;orb[q]=id;prev=q;q=tau[q];}
  q=unt[p];let nex=p;
  while(todo[q]&&link(q,nex)){todo[q]=0;orb[q]=id;nex=q;q=unt[q];}
  id++;
 }
 if(id>500)throw Error("rows cap");
 O0.fill(-1);O1.fill(-1);need.fill(0);vm.fill(-1);
 for(let i=0;i<id;i++)ra[i].length=0;
 for(const p of vs)if(active[p]){
  const c=cls[p],target=sym[p]===color?O0:O1;if(target[c]!==-1)throw Error("phase");target[c]=orb[p];
 }
 for(let c=0;c<720;c++){
  let i=O0[c],j=O1[c];if(i<0&&j>=0)need[j]=1;if(i>=0&&j<0)need[i]=1;
 }
 let out=0;
 for(let i=0;i<id;i++)out+=need[i];
 for(let c=0;c<720;c++){
  let i=O0[c],j=O1[c];if(i>=0&&j>=0&&!need[i]&&!need[j])ra[i].push(j);
 }
 function dfs(i){for(const j of ra[i])if(taken[j]!==stamp){taken[j]=stamp;if(vm[j]===-1||dfs(vm[j])){vm[j]=i;return true;}}return false;}
 for(let i=0;i<id;i++)if(ra[i].length){stamp++;if(dfs(i))out++;}
 // Audit the lower-bound certificate directly: each matched class needs
 // a different, non-mandatory segment, beyond the mandatory segments.
 const left=new Set();let witness=0;
 for(let j=0;j<id;j++)if(vm[j]!==-1){
  const i=vm[j];
  if(need[i]||need[j]||left.has(i)||!ra[i].includes(j))throw Error("invalid cover witness");
  left.add(i);witness++;
 }
 if(witness+need.slice(0,id).reduce((a,b)=>a+b,0)!==out)throw Error("cover count");
 return out;
}

const summary={degree:0,reach:0,match:0,pruned:0,post:0,row:0,kept:0};
for(const [i,m] of [...masks.values()].entries()){
 const a=scan(m);
 for(const k of Object.keys(summary))summary[k]+=a[k];
 if(a.degree+a.reach+a.match+a.pruned+a.post+a.row+a.kept!==21*574)throw Error("incomplete scan");
 console.log(i+1,JSON.stringify(a));
}
console.log("total",JSON.stringify(summary));
if(summary.kept+summary.match+summary.pruned+summary.post+summary.row!==11651)throw Error("SCC regression");
if(JSON.stringify(summary)!=="{\"degree\":98302,\"reach\":22641,\"match\":505,\"pruned\":1099,\"post\":8,\"row\":5409,\"kept\":4630}")throw Error("audit tally");
