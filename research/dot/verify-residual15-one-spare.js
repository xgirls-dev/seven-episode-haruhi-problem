// Exhaustive one-spare-row audit of the surviving two-symbol giant-ring cases.
// Run with: node verify-residual15-one-spare.js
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
   if(!matching(vs,u,b,false)){match++;continue;} const r=propagate(vs);if(r<0)pruned++;else if(!matching(vs,u,b,true)){post++;}else{const v=runCover(vs,b,true);min=Math.min(min,v); max=Math.max(max,v);if(v>120){row++;continue;} kept++;emit(m,j,k,b,v,vs);if(r)shrunk++;else no++;}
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


const start=Array.from({length:5040},()=>[]);
const liveClass=new Uint8Array(720), aok=new Uint8Array(5040), edgesOut=Array.from({length:5040},()=>[]);
function disj(r,s){
 for(const a of r.cs)for(const b of s.cs)if(a===b)return false;
 return true;
}
function coverGroups(){
 const group=new Int16Array(500);group.fill(-1);
 const keys=[];
 for(let i=0;i<500;i++)if(need[i]){group[i]=keys.length;keys.push([]);}
 for(let j=0;j<500;j++)if(vm[j]>=0){group[j]=group[vm[j]]=keys.length;keys.push([]);}
 for(let c=0;c<720;c++){
  const i=O0[c],j=O1[c];
  if(i>=0&&j<0)keys[group[i]].push(c);
  if(j>=0&&i<0)keys[group[j]].push(c);
  if(i>=0&&j>=0&&group[i]>=0&&group[i]===group[j])keys[group[i]].push(c);
 }
 if(keys.some(a=>!a.length||a.length>6))throw Error("group keys");
 return {group,keys};
}
function localBurden(rows,data){
 const {group,keys}=data;
 const masks=keys.map(()=>new Set());
 for(const r of rows)if(r.alive){
  r.group=group[orb[r.p]];r.key=0;
  if(r.group>=0){
   const kk=keys[r.group];
   for(let i=0;i<kk.length;i++)if(r.cs.includes(kk[i]))r.key|=1<<i;
   if(r.key)masks[r.group].add(r.key);
  }
 }
 let total=0;
 const tabs=masks.map((ms,i)=>{
  const n=1<<keys[i].length,d=new Uint8Array(n);d.fill(127);d[0]=0;
  for(let k=1;k<n;k++)for(const m of ms){const j=k&~m;if(j!==k&&d[j]+1<d[k])d[k]=d[j]+1;}
  total+=d[n-1];return d;
 });
 return {total,tabs};
}
function graphRows(vs,groups){
 for(const a of start)a.length=0;
 for(const p of vs)edgesOut[p].length=0;
 const rows=[];
 for(const p of vs)if(active[p]) {
  const seq=[], cs=[];
  for(let q=p;active[q]&&seq.length<6&&!cs.includes(cls[q]);q=tau[q]){
   seq.push(q);cs.push(cls[q]);
   if(Il[p].some(a=>active[a]&&tau[a]!==p&&!cs.includes(cls[a]))&&
      Al[q].some(a=>active[a]&&tau[q]!==a&&!cs.includes(cls[a]))){
    const r={p,q,cs:cs.slice(),seq:seq.slice(),in:[],out:[],alive:true};
    rows.push(r);start[p].push(r);
   }
   if(!Al[q].includes(tau[q]))break;
  }
 }
 for(const r of rows)
  for(const q of Al[r.q])if(q!==tau[r.q]&&active[q])
   for(const s of start[q])if(disj(r,s)){
    r.out.push(s);s.in.push(r);
   }
 let drop=0, first=true, budgetReason=0, localLower=0;
 for(;;){
  const stack=[];
  for(const r of rows)if(r.alive){
   r.ni=r.in.filter(q=>q.alive).length;r.no=r.out.filter(q=>q.alive).length;
   if(!r.ni||!r.no)stack.push(r);
  }
  while(stack.length){
   const r=stack.pop();if(!r.alive)continue;r.alive=false;drop++;
   for(const q of r.in)if(q.alive&&--q.no===0)stack.push(q);
   for(const q of r.out)if(q.alive&&--q.ni===0)stack.push(q);
  }
  const local=localBurden(rows,groups);
  localLower=local.total;
  if(local.total>120){budgetReason=first?4:5;break;}
  let changed=false;
  for(const r of rows)if(r.alive){
   const tab=local.tabs[r.group], full=tab?tab.length-1:0;
   const extra=tab?(1+tab[full&~r.key]-tab[full]):1;
   if(local.total+extra>120){r.alive=false;drop++;changed=true;}
  }
  if(!changed)break;
  first=false;
 }
 if(budgetReason)return {fail:true,code:budgetReason,rows,drop,localLower};
 liveClass.fill(0);aok.fill(0);
 for(const r of rows)if(r.alive){
  for(let i=0;i<r.seq.length;i++){
   const p=r.seq[i];liveClass[cls[p]]=1;aok[p]=1;
   if(i+1<r.seq.length&&!edgesOut[p].includes(r.seq[i+1]))edgesOut[p].push(r.seq[i+1]);
  }
  for(const s of r.out)if(s.alive&&!edgesOut[r.q].includes(s.p))edgesOut[r.q].push(s.p);
 }
 if(liveClass.reduce((x,y)=>x+y,0)!==639)return {fail:true, code:1,rows,drop,localLower};
 return {fail:false, rows, drop,localLower};
}
function step(vs,groups){
 const g=graphRows(vs,groups);
 if(g.fail)return {reason:g.code,drop:g.drop,localLower:g.localLower};
 let dead=0, arcs=0;
 for(const p of vs)if(active[p]){
  if(!aok[p]){active[p]=0;dead++;}
  for(let i=Al[p].length-1;i>=0;i--){
   const q=Al[p][i];if(edgesOut[p].includes(q))continue;
   Al[p][i]=Al[p].at(-1);Al[p].pop();const j=Il[q].indexOf(p);if(j<0)throw Error("arc list");
   Il[q][j]=Il[q].at(-1);Il[q].pop();arcs++;
  }
 }
 return {reason:0,dead,arcs,drop:g.drop,localLower:g.localLower,rows:g.rows};
}

let slackSeen=0,slackDead=0,branchSum=0,branchTest=0, hardTests=0,hardDead=0,hardNodes=0, exactLatest=[];

function exactOneDecision(rows,quota,grouping,limit=20000){
 // Works only when every retained group has quota one. The alternative
 // group -1 is included exactly once when chosen as the spare group.
 if(quota.some(k=>k!==1))return {status:"not-applicable",nodes:0};
 const base=rows,rid=new Map(base.map((r,i)=>[r,i]));
 const n=base.length, nc=720, ng=quota.length+1;
 const by=Array.from({length:nc+ng},()=>[]);
 const inc=Array.from({length:n},()=>[]),out=Array.from({length:n},()=>[]);
 const cols=base.map(r=>[...r.cs,nc+(r.group<0?quota.length:r.group)]);
 for(let i=0;i<n;i++){
  for(const c of cols[i])by[c].push(i);
  for(const q of base[i].out)if(rid.has(q)&&(!grouping||grouping(base[i],q))){
   const j=rid.get(q);inc[j].push(i);out[i].push(j);
  }
 }
 const required=by.map((ls,i)=>i).filter(c=>by[c].length>0);
 let nodes=0;
 function go(s){
  if(++nodes>limit)return "unknown";
  function select(i){
   if(!s[i])return false;
   if(s[i]===2)return true;
   for(const c of cols[i])for(const j of by[c])if(j!==i){
    if(s[j]===2)return false;s[j]=0;
   }
   s[i]=2;return true;
  }
  let small;
  for(;;){
   let changed=false;small=null;
   for(let i=0;i<n;i++)if(s[i]){
    const a=inc[i].filter(j=>s[j]),b=out[i].filter(j=>s[j]);
    if(!a.length||!b.length){
     if(s[i]===2)return "unsat";
     s[i]=0;changed=true;continue;
    }
    if(s[i]===2)for(const ar of [a,b]){
     if(ar.some(j=>s[j]===2))continue;
     if(ar.length===1){if(!select(ar[0]))return "unsat";changed=true;}
     else if(!small||ar.length<small.length)small=ar;
    }
   }
   for(const c of required){
    const a=by[c].filter(i=>s[i]);
    if(!a.length)return "unsat";
    if(a.some(i=>s[i]===2))continue;
    if(a.length===1){if(!select(a[0]))return "unsat";changed=true;}
    else if(!small||a.length<small.length)small=a;
   }
   if(!changed)break;
  }
  if(!small)return "sat-cover";
  for(const i of small){
   if(!s[i])continue;
   const a=s.slice();a[i]=2;
   for(const c of cols[i])for(const j of by[c])if(j!==i){if(a[j]===2)throw Error("branch overrides chosen");a[j]=0;}
   const y=go(a);
   if(y!=="unsat")return y;
  }
  return "unsat";
 }
 return {status:go(new Uint8Array(n).fill(1)),nodes};
}

function slackAudit(rows,groups,budget=120,nclass=639){
 const base=rows.filter(r=>r.alive),local=localBurden(base,groups);
 if(local.total!==budget-1)throw Error("expected exactly one spare row");
 const bds=local.tabs.map(d=>d[d.length-1]);
 const codes=new Set(bds.map((_,i)=>i));
 for(const r of base){
  const d=local.tabs[r.group],full=d?d.length-1:0;
  r.extra=d?1+d[full&~r.key]-d[full]:1;
  if(r.group<0)codes.add(-1);
 }
 const n=base.length;
 for(let i=0;i<n;i++)base[i].idx=i;
 const alive=new Uint8Array(n),din=new Int16Array(n),dout=new Int16Array(n),counts=new Int16Array(720);
 let rec=0;
 for(const code of codes){
  rec++;
  for(const r of base)alive[r.idx]=r.extra===0||r.extra===1&&r.group===code;
  function edge(r,s){
   if(r.group!==s.group)return true;
   if(r.group<0)return false;
   const d=local.tabs[r.group], full=d.length-1;
   return 2+d[full&~(r.key|s.key)]<=bds[r.group]+(r.group===code);
  }
  let found=false;
  for(;;){
  const q=[];
  for(const r of base)if(alive[r.idx]){
   din[r.idx]=r.in.reduce((a,s)=>a+(s.alive&&alive[s.idx]&&edge(s,r)?1:0),0);
   dout[r.idx]=r.out.reduce((a,s)=>a+(s.alive&&alive[s.idx]&&edge(r,s)?1:0),0);
   if(!din[r.idx]||!dout[r.idx])q.push(r);
  }
  while(q.length){
   const r=q.pop();if(!alive[r.idx])continue;
   alive[r.idx]=0;
   for(const s of r.in)if(s.alive&&alive[s.idx]&&edge(s,r)&&--dout[s.idx]===0)q.push(s);
   for(const s of r.out)if(s.alive&&alive[s.idx]&&edge(r,s)&&--din[s.idx]===0)q.push(s);
  }

  counts.fill(0);
  const cand=base.filter(r=>alive[r.idx]);
  const ng=bds.length+1, non=ng-1;
  const groupRows=Array.from({length:ng},()=>[]);
  const groupMap=new Int16Array(720);groupMap.fill(-2);
  const force=Array.from({length:ng},()=>[]);
  const forbidden=new Int16Array(720);forbidden.fill(-1);
  for(const r of cand){
   const g=r.group<0?non:r.group;groupRows[g].push(r);
   for(const c of r.cs){
    counts[c]++;
    if(groupMap[c]===-2)groupMap[c]=g;
    else if(groupMap[c]!==g)groupMap[c]=-1;
   }
  }
  if(counts.reduce((a,b)=>a+(b>0),0)!==nclass)break;
  function exactlyOne(g){return g!==non&&bds[g]===1&&g!==code;}
  let invalid=false;
  for(let g=0;g<non;g++)if(exactlyOne(g)){
   const vv=groupRows[g];
   if(!vv.length){invalid=true;break;}
   for(const c of vv[0].cs)if(vv.every(r=>r.cs.includes(c))){
    if(forbidden[c]!==-1){invalid=true;break;}
    forbidden[c]=g;
   }
  }
  if(invalid)break;
  for(let c=0;c<720;c++){
   const g=groupMap[c];
   if(g>=0&&(exactlyOne(g)||g===non&&code===-1))force[g].push(c);
  }
  let changed=false;
  for(const r of cand){
   const g=r.group<0?non:r.group;
   if(r.cs.some(c=>forbidden[c]!==-1&&forbidden[c]!==g)||force[g].some(c=>!r.cs.includes(c))){
    alive[r.idx]=0;changed=true;
   }
  }
  if(changed)continue;
  const other=localBurden(cand,groups);
  if(other.tabs.every((d,g)=>d[d.length-1]<=bds[g]+(g===code)))found=true;
  break;
  }
  if(found&&code===-1&&bds.every(v=>v===1)){
   const exact=exactOneDecision(base.filter(r=>alive[r.idx]),bds,edge);
   hardTests++;hardNodes+=exact.nodes;
   if(exact.status==="unsat"){hardDead++;found=false;}
  }
  if(found)return {alive:true,rec,total:codes.size};
 }
 return {alive:false,rec,total:codes.size};
}
let tight=[0,0];const histo=r=>r?1:0;
let outcomes=[0,0,0,0,0,0], totals=[0,0,0], latest=[];
function emit(m,j,k,b,v,vs){
 const initial=v;
 let result=0,loops=0,dd=0,aa=0,rr=0,high=v;
 for(;;){
  loops++;
  const z=step(vs,coverGroups());high=Math.max(high,z.localLower);
  if(z.reason){result=z.reason;break;}
  dd+=z.dead;aa+=z.arcs;rr+=z.drop;
  if(!z.dead&&!z.arcs){
   if(z.localLower===119&&!process.env.HARUHI_DUMP_BOUND&&!slotScreen&&!anchorMode){
    const ans=slackAudit(z.rows,coverGroups());
    slackSeen++;if(!ans.alive){slackDead++;exactLatest.push([j,k,b]);}
    branchSum+=ans.total;branchTest+=ans.rec;
   }
   if(anchorMode&&(!sixMode&&z.localLower<=111||sixMode&&z.localLower===114&&sixKeys.has([m.maskIndex,j,k,ps[b]].join(':'))))checkAnchored(m,j,k,b,z.rows,z.localLower);
   if(slotScreen&&z.localLower<=111)checkSlot(m,j,k,b,z.rows,z.localLower);
   if(process.env.HARUHI_DUMP_BOUND&&z.localLower===+process.env.HARUHI_DUMP_BOUND)dumpRows(j,k,b,z.rows,coverGroups(),z.localLower);
   break;
  }
  if(!matching(vs,m.u,b,true)){result=2;break;}
  v=runCover(vs,b,true);
  if(v>120){result=3;break;}
 }
 outcomes[result]=(outcomes[result]||0)+1;
 totals[0]+=dd;totals[1]+=aa;totals[2]+=rr;
 if(initial===120)tight[histo(result)]++;
 if(result)latest.push([j,k,b,initial,result,loops,high]);
}
const slotScreen=!!process.env.HARUHI_SLOT_SCREEN,anchorMode=!!process.env.HARUHI_ANCHOR_SCREEN;
const sixMode=!!process.env.HARUHI_ANCHOR_SIX;
if(sixMode&&!anchorMode)throw Error('HARUHI_ANCHOR_SIX requires HARUHI_ANCHOR_SCREEN');
const sixKeys=new Set(sixMode?require('./residual15-six-spare-open.json').timed_out.map(x=>x.join(':')):[]);
let atot={},ats=[];
const slotTotals={}; let slotPerBound={},slotRejected=[];
if(slotScreen||anchorMode)checkAttachmentIdentities();
const id0=+(process.argv[2]??-1);
const data0=[...masks.values()];data0.forEach((m,i)=>{m.maskIndex=i;});
const ix=id0<0?data0.keys():[id0];
const all=[0,0,0,0,0,0],allTight=[0,0],joint=[0,0,0,0,0,0,0];
for(const i of ix){
 slackSeen=slackDead=branchSum=branchTest=hardTests=hardDead=hardNodes=0;exactLatest=[];
 tight=[0,0];outcomes=[0,0,0,0,0,0];totals=[0,0,0];latest=[];
 slotPerBound={};slotRejected=[];atot={};ats=[];
 const r=scan(data0[i]);
 if(outcomes.reduce((a,b)=>a+b,0)!==r.kept)throw Error("incomplete audit");
 for(let q=0;q<outcomes.length;q++)all[q]+=outcomes[q];
 for(let q=0;q<2;q++)allTight[q]+=tight[q];
 const row=[slackSeen,slackDead,branchSum,branchTest,hardTests,hardDead,hardNodes];
 for(let j=0;j<row.length;j++)joint[j]+=row[j];

 if(anchorMode)console.log(JSON.stringify({i,atot,ats}));
 else if(slotScreen){
  console.log(JSON.stringify({i,slots:slotPerBound,slotRejected}));
  for(const [b,values] of Object.entries(slotPerBound)){
   const cur=slotTotals[b]??(slotTotals[b]={});
   for(const [key,v] of Object.entries(values))cur[key]=(cur[key]||0)+v;
  }
 }else
  (process.env.HARUHI_DUMP_BOUND?console.error:console.log)(JSON.stringify({i,r,outcomes,totals,tight,slackSeen,slackDead,branchSum,branchTest,hardTests,hardDead,hardNodes,exactLatest}));
}

if(id0<0){
 (process.env.HARUHI_DUMP_BOUND?console.error:console.log)("totals",JSON.stringify({all,allTight,joint}));
 if(!process.env.HARUHI_DUMP_BOUND&&!slotScreen&&!anchorMode&&String(joint)!=="292,292,35037,35037,1,1,15")throw Error("one-spare audit regression");
 if(slotScreen)console.log("slot totals",JSON.stringify(slotTotals));
 if(String(all)!=="4493,85,0,0,6,46"||String(allTight)!=="0,129")throw Error("row audit regression");
}

// Export the exact concrete rows and admissible seams at the audit fixed point.
function dumpRows(j,k,b,rows,data,bound){
 const rr=rows.filter(r=>r.alive),lb=localBurden(rr,data);
 if(lb.total!==bound)throw Error("bound mismatch");
 const id=new Map(rr.map((r,i)=>[r,i]));
 const groups=lb.tabs.map(d=>d[d.length-1]);
 process.stdout.write(JSON.stringify({symbols:[j,k],borrow:ps[b],bound,groups,rows:rr.map(r=>[r.group,r.cs,r.out.filter(q=>id.has(q)).map(q=>id.get(q)),r.seq.map(p=>ps[p])])})+"\n");
}


// For a single hanging component, every valid zero/one-cost attachment
// inserts sigma(slot). The inserted block cannot constitute its own row.
function checkSlot(m,j,k,b,rows,bound){
 const v=slotPerBound[bound]??(slotPerBound[bound]={cases:0,bothEntry:0,oneEntry:0,anchorless:0,reject:0,geoReject:0,h0:0,h1:0,either:0,post:0});
 v.cases++;
 const n=m.ys.filter(y=>y.includes(b)).length;
 if(n===2)v.bothEntry++;
 if(n===1)v.oneEntry++;
 let h0=false,h1=false;
 for(const r of rows)if(r.alive&&r.seq.length>=2){
  const i=r.seq.indexOf(b);
  if(i<0)continue;
  if(i===0||i===r.seq.length-1)h1=true;else h0=true;
 }
 if(!h0&&!h1)v.anchorless++;
 if(h0)v.h0++;
 if(h1)v.h1++;
 if(h0||h1)v.either++;
 const badGeo=h0||h1?n:2;
 v.geoReject+=badGeo;
 if(badGeo===2){v.reject++;slotRejected.push([j,k,ps[b],bound,n,!h0&&!h1]);}
 else v.post++;
}
function checkAttachmentIdentities(){
 for(let p=0;p<5040;p++){
  const v=end[p],q0=idx.get(v.slice(2)+v.slice(0,2)),q1=idx.get(v.slice(2)+v[1]+v[0]);
  if(W(p,q0)!==2||W(p,q1)!==2||cls[q0]!==cls[p]||cls[q1]===cls[p]||q1!==tau[p])throw Error("cross-class step");
  const prev=unt[p],next=tau[p],rot=v.slice(1)+v[0];
  if(rot!==ps[p]||wt(end[prev],rot)!==2||wt(v,ps[next])!==2)throw Error("reverse cut");
  for(const z of F[p])if(wt(v,ps[z])!==3)throw Error("H1 last end");
  for(const z of B[p])if(wt(end[z],rot)!==3)throw Error("H1 first end");
  for(const e of phases[cls[p]])if((end[e]===v)!==(e===p))throw Error("slot rotation");
 }
 const loose=idx.get("4012356"),m=[...masks.values()][0];
 if(!m.ys.every(y=>y.includes(loose)))throw Error("loose slot regression");
}

function anchorBounds(rows){
 const on=new Uint8Array(5040),next=new Uint8Array(5040);
 const seg=new Int16Array(5040);seg.fill(-1);
 for(const r of rows)for(let j=0;j<r.seq.length;j++){
  const p=r.seq[j];on[p]=1;
  if(j+1<r.seq.length){if(r.seq[j+1]!==tau[p])throw Error("not tau");next[p]=1;}
 }
 const by=Array.from({length:720},()=>[]);
 let ns=0;
 for(let p=0;p<5040;p++)if(on[p]&&seg[p]<0){
  seg[p]=ns;
  for(let q=p;next[q]&&seg[tau[q]]<0;q=tau[q])seg[tau[q]]=ns;
  for(let q=p;next[unt[q]]&&seg[unt[q]]<0;q=unt[q])seg[unt[q]]=ns;
  ns++;
 }
 for(let p=0;p<5040;p++)if(on[p])by[cls[p]].push(p);
 const mandatory=new Uint8Array(ns),pair=new Int16Array(ns);pair.fill(-1);
 const adj=Array.from({length:ns},()=>[]);
 let nclasses=0;
 for(const v of by)if(v.length){
  nclasses++;
  if(v.length>2)throw Error("three choices");
  if(v.length===1)mandatory[seg[v[0]]]=1;
 }
 if(nclasses!==639)throw Error("class count");
 for(const pp of by)if(pp.length===2){
  const [p,q]=pp;let a=seg[p],b=seg[q];
  if(a===b||sym[p]===sym[q])throw Error("cover not bipartite");
  if(mandatory[a]||mandatory[b])continue;
  if(sym[p]>sym[q])[a,b]=[b,a];
  adj[a].push(b);
 }
 const seen=new Int32Array(ns),partner=new Int16Array(ns);partner.fill(-1);
 let stamp=0;
 function aug(a){
  for(const b of adj[a])if(seen[b]!==stamp){
   seen[b]=stamp;
   if(partner[b]<0||aug(partner[b])){partner[b]=a;return true;}
  }
  return false;
 }
 for(let a=0;a<ns;a++)if(adj[a].length){stamp++;aug(a);}
 const keys=[];
 for(let s=0;s<ns;s++)if(mandatory[s]){pair[s]=keys.length;keys.push([]);}
 for(let s=0;s<ns;s++)if(partner[s]>=0){
  const a=partner[s];
  if(pair[s]>=0||pair[a]>=0||!adj[a].includes(s))throw Error("invalid cover");
  pair[s]=pair[a]=keys.length;keys.push([]);
 }
 const L=keys.length;
 if(L>120)return {L,actual:L};
 for(let c=0;c<720;c++){
  const v=by[c];if(!v.length)continue;
  const a=pair[seg[v[0]]];
  if(v.length===1||a>=0&&pair[seg[v[1]]]===a)keys[a].push(c);
 }
 if(keys.some(k=>!k.length||k.length>6))throw Error("group keys");
 const masks=keys.map(()=>new Set());
 for(const r of rows){
  const g=pair[seg[r.p]];
  if(g<0)continue;
  let b=0;const k=keys[g];
  for(let j=0;j<k.length;j++)if(r.cs.includes(k[j]))b|=1<<j;
  if(b)masks[g].add(b);
 }
 let actual=0;const lows=[];
 for(let g=0;g<keys.length;g++){
  const mm=1<<keys[g].length, dp=new Uint8Array(mm);dp.fill(127);dp[0]=0;
  for(let s=1;s<mm;s++)for(const m of masks[g]){
   const t=s&~m;if(t!==s&&dp[t]+1<dp[s])dp[s]=dp[t]+1;
  }
  actual+=dp[mm-1];lows.push(dp[mm-1]);
 }
 return {L,actual,lows,seg,pair};
}

function anchorScreen(rows,b,tag){
 const base=rows.filter(r=>r.alive), bar=base.filter(r=>r.seq.length>=2&&r.seq.includes(b));
 for(let i=0;i<base.length;i++)base[i].id=i;
 const n=base.length, mark=new Uint8Array(n), allowed=new Uint8Array(n),classmark=new Uint8Array(720);
 let best=128,kept=0,sumnodes=0;
 const fail=[0,0,0,0],sig=[];
 for(const r of bar){
  for(const q of base)allowed[q.id]=q===r||disj(q,r);
  mark.fill(0);mark[r.id]=1;
  const st=[r];
  while(st.length){const u=st.pop();for(const q of u.out)if(q.alive&&allowed[q.id]&&!mark[q.id]){mark[q.id]=1;st.push(q);}}
  st.push(r);mark[r.id]=2;
  while(st.length){const u=st.pop();for(const q of u.in)if(q.alive&&mark[q.id]===1){mark[q.id]=2;st.push(q);}}
  classmark.fill(0);const vv=[];
  for(const q of base)if(mark[q.id]===2){vv.push(q);for(const c of q.cs)classmark[c]=1;}
  const count=classmark.reduce((a,c)=>a+c,0);
  if(count!==639){fail[0]++;continue;}
  const prop=fixedRowPrune(vv,r,base);
  if(!prop){fail[3]++;continue;}
  const bd=anchorBounds(prop.rows);
  if(bd.L>120){fail[1]++;continue;}
  if(bd.actual>120){fail[2]++;continue;}
  const filter=process.env.HARUHI_ANCHOR_DUMP_KEYS;
  if(process.env.HARUHI_ANCHOR_DUMP&&(filter
     ?filter.split(",").includes(tag.slice(0,3).join(":"))
     :tag[3]>=110))exportAnchor(prop,r,bd,tag);
  kept++;sumnodes+=prop.rows.length;best=Math.min(best,bd.actual);
  sig.push([ps[r.p],r.seq.length,bd.L,bd.actual,prop.rows.length,prop.nfix]);
 }
 return {anchors:bar.length,kept,best,fail,sumnodes,sig};
}

function checkAnchored(m,j,k,b,rows,bound){
 if(m.ys.every(y=>y.includes(b))||!rows.some(r=>r.alive&&r.seq.length>=2&&r.seq.includes(b)))return;
 const a=anchorScreen(rows,b,[j,k,ps[b],bound,m.maskIndex]);
 const t=atot[bound]??(atot[bound]={cases:0,rejected:0,anchors:0,kept:0,fail:[0,0,0,0],hist:{},sumnodes:0});
 t.cases++;t.anchors+=a.anchors;t.kept+=a.kept;t.sumnodes+=a.sumnodes;
 for(let i=0;i<a.fail.length;i++)t.fail[i]+=a.fail[i];
 if(!a.kept){t.rejected++;ats.push([j,k,ps[b],bound,a.anchors,a.fail]);}
 else t.hist[a.best]=(t.hist[a.best]||0)+1;
 if(process.env.HARUHI_ANCHOR_KEYS)console.error(JSON.stringify([j,k,ps[b],bound,a]));
}

function fixedRowPrune(vv,root,base){
 const n=base.length,live=new Uint8Array(n),chosen=new Uint8Array(n);
 const ci=new Int16Array(n),co=new Int16Array(n),nc=new Int16Array(720);
 const by=Array.from({length:720},()=>[]);
 for(const r of vv)live[r.id]=1;
 for(const r of vv){
  for(const c of r.cs){by[c].push(r);nc[c]++;}
  for(const q of r.in)if(q.alive&&live[q.id])ci[r.id]++;
  for(const q of r.out)if(q.alive&&live[q.id])co[r.id]++;
 }
 const drop=[],force=[root];
 for(let c=0;c<720;c++)if(nc[c]===1)force.push(by[c][0]);
 let nfix=0,failed=false;
 function checkEnd(r){
  const i=r.id;
  if(!ci[i]||!co[i]){drop.push(r);return;}
  if(chosen[i]){
   if(ci[i]===1)force.push(r.in.find(q=>q.alive&&live[q.id]));
   if(co[i]===1)force.push(r.out.find(q=>q.alive&&live[q.id]));
  }
 }
 function remove(r){
  const i=r.id;
  if(!live[i])return;
  if(chosen[i]){failed=true;return;}
  live[i]=0;
  for(const c of r.cs){
   if(--nc[c]===0){failed=true;return;}
   if(nc[c]===1)force.push(by[c].find(q=>live[q.id]));
  }
  for(const q of r.in)if(q.alive&&live[q.id]){co[q.id]--;checkEnd(q);}
  for(const q of r.out)if(q.alive&&live[q.id]){ci[q.id]--;checkEnd(q);}
 }
 function select(r){
  const i=r.id;
  if(!live[i]){failed=true;return;}
  if(chosen[i])return;
  chosen[i]=1;if(++nfix>120){failed=true;return;}
  for(const c of r.cs)for(const q of by[c])if(q!==r){remove(q);if(failed)return;}
  checkEnd(r);
 }
 function endpoints(){
  while(!failed&&(drop.length||force.length)){
   if(drop.length)remove(drop.pop());else select(force.pop());
  }
 }
 for(;;){
  endpoints();if(failed)return null;
  const mark=new Uint8Array(n),st=[root];mark[root.id]=1;
  while(st.length){const u=st.pop();for(const q of u.out)if(q.alive&&live[q.id]&&!mark[q.id]){mark[q.id]=1;st.push(q);}}
  mark[root.id]=2;st.push(root);
  while(st.length){const u=st.pop();for(const q of u.in)if(q.alive&&live[q.id]&&mark[q.id]===1){mark[q.id]=2;st.push(q);}}
  for(const r of vv)if(live[r.id]&&mark[r.id]!==2)drop.push(r);
  if(!drop.length)break;
 }
 return {rows:vv.filter(r=>live[r.id]),nfix,fixed:vv.filter(r=>chosen[r.id])};
}

function exportAnchor(prop,root,bd,tag){
 const id=new Map(prop.rows.map((r,i)=>[r,i]));
 const [j,k,b,bound,mask]=tag;
 const data={mask,symbols:[j,k],borrow:b,prior_bound:bound,bound:bd.actual,groups:bd.lows,anchor:root.seq.map(p=>ps[p]),required_rows:prop.fixed.map(r=>id.get(r)),
  rows:prop.rows.map(r=>[bd.pair[bd.seg[r.p]],r.cs,r.out.filter(q=>id.has(q)).map(q=>id.get(q)),r.seq.map(p=>ps[p])])};
 console.error(JSON.stringify(data));
}
