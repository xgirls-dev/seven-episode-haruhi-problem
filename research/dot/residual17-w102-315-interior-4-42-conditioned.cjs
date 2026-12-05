const fs=require("fs"),inputs=JSON.parse(fs.readFileSync(process.argv[3]??"input.json")),p=[],ci=new Map();
function pm(s,r,f){if(!r){f(s);return;}for(let i=0;i<r.length;i++)pm(s+r[i],r.slice(0,i)+r.slice(i+1),f);}
pm("","0123456",v=>p.push(v));pm("0","123456",v=>ci.set(v,ci.size));
const G=((p,ci)=>{
 const ix=new Map(p.map((x,i)=>[x,i])), cls=s=>{let j=s.indexOf("0");return s.slice(j)+s.slice(0,j);},cl=Uint16Array.from(p,s=>ci.get(cls(s))),inv=s=>s.at(-1)+s.slice(0,-1),tau=s=>s.slice(1,-1)+s[0]+s.at(-1);
 const w=(a,b)=>{let i=1;while(a.slice(i)!==b.slice(0,7-i))i++;return i;};
 const pred=p.map(()=>[]),future=p.map(()=>[]),starts=[];
 function perms(s,r,cb){if(!r){cb(s);return;}for(let j=0;j<r.length;j++)perms(s+r[j],r.slice(0,j)+r.slice(j+1),cb);}
 for(let i=0;i<p.length;i++){
  const u=p[i],ex=inv(u),ti=ix.get(tau(u));
  if(w(ex,p[0])===4)starts.push(i);
  future[i].push([ti,0]);pred[ti].push([i,0]);
  perms(ex.slice(3),ex.slice(0,3),v=>{const j=ix.get(v);if(w(ex,v)!==3)throw Error("seam");if(cl[i]!==cl[j]){future[i].push([j,1]);pred[j].push([i,1]);}});
 }
 if(starts.length!==24||p.length!==5040||ci.size!==720)throw Error("graph control");
 return {cl,pred,future,starts};
})(p,ci);

const a=require("assert/strict"), C=720,B=Array.from({length:C},(_,i)=>1n<<BigInt(i));
function scope(x){
 a.match(x.suffix,/^[0-6]{3}$/);a.equal(new Set(x.suffix).size,3);const initial=x.rootList??G.starts; if(x.rootList)a.ok(Number.isInteger(x.R)&&x.R>=60&&x.R<74);else a.equal(x.R,74);a.equal(x.key,x.mask+":"+x.suffix+(x.rootList?":"+x.rootList.join(","):""));a.ok(initial.length&&new Set(initial).size===initial.length&&initial.every(i=>Number.isInteger(i)&&i>=0&&i<5040));
 const m=BigInt("0x"+x.mask),ok=i=>!(m&B[G.cl[i]]),T=p.flatMap((s,i)=>s.startsWith(x.suffix)?[i]:[]);
 a.equal(T.length,24);
 const reach=(q,g)=>{const s=new Set(q.filter(ok));for(const i of s)for(const [j]of g[i])if(ok(j))s.add(j);return s;};
 const rr=reach(initial,G.pred),ll=reach(T,G.future),live=new Set([...rr].filter(i=>ll.has(i)));
 const root=new Set(initial.filter(i=>live.has(i))),end=new Set(T.filter(i=>live.has(i)));
 a.deepEqual([...root],x.roots);a.deepEqual([...end],x.terminals);
 const classes=B.flatMap((b,i)=>m&b?[]:[i]),hit=new Set([...live].map(i=>G.cl[i]));
 if(x.rootList)a.ok(classes.length>=318&&classes.length<=401);else a.equal(classes.length,402);a.ok(classes.every(i=>hit.has(i)));
 return {root,end,live,classes};
}

function gen(x){
 const {root,end,live,classes}=scope(x),rows=[],Q=new Set(),E=new Set();
 for(const q of live){
  const pred=G.future[q].filter(([v,t])=>t===1&&live.has(v)).map(([v])=>G.cl[v]);
  if(!root.has(q)&&!pred.length)continue;
  const used=new Set();let z=q;
  while(used.size<6&&live.has(z)&&!used.has(G.cl[z])){
   used.add(G.cl[z]);if(!root.has(q)&&!pred.some(c=>!used.has(c)))break;
   if(end.has(z)||G.pred[z].some(([v,t])=>t===1&&live.has(v)&&!used.has(G.cl[v]))){rows.push([q,z,...used]);Q.add(q);E.add(z);}
   z=G.pred[z].find(([,t])=>t===0)[0];
  }
 }
 const links=[];for(const e of E)for(const [q,t]of G.pred[e])if(t===1&&Q.has(q))links.push([e,q]);
 return {...x,classes,rows,starts:[...Q],ends:[...E],links,roots:[...root].filter(i=>Q.has(i)),terminals:[...end].filter(i=>E.has(i))};
}
function exact(x,z){
 const {root,end,live,classes}=scope(x), P=z.scale;
 a.ok([P,z.s,z.t].every(Number.isSafeInteger)&&P>0);
 function map(u,f){const out=new Map();for(const [i,v]of u){a.ok(f(i)&&Number.isSafeInteger(v)&&!out.has(i));out.set(i,v);}return out;}
 const all=new Set(classes),W=map(z.W,i=>all.has(i)),A=map(z.A,i=>live.has(i)),B=map(z.B,i=>live.has(i)),Q=new Set(),E=new Set();
 const aa=i=>A.get(i)??0,bb=i=>B.get(i)??0;let nr=0,ns=0;
 for(const q of live){
  let e=q,trace=[],wt=0;
  for(let k=1;k<=6&&live.has(e)&&!trace.includes(G.cl[e]);k++){
   trace.push(G.cl[e]);wt+=W.get(G.cl[e])??0;
   const can=(g,i)=>g[i].some(([j,v])=>v===1&&live.has(j)&&!trace.includes(G.cl[j]));
   if((root.has(q)||can(G.future,q))&&(end.has(e)||can(G.pred,e))){
    Q.add(q);E.add(e);nr++;a.ok(wt+aa(q)+bb(e)<=P,"row inequality");
   }
   e=G.pred[e].find(([,v])=>v===0)[0];
  }
 }
 for(const i of A.keys())a.ok(Q.has(i));for(const i of B.keys())a.ok(E.has(i));
 for(const q of Q)if(root.has(q))a.ok(z.s<=aa(q),"root inequality");
 for(const e of E){
  if(end.has(e))a.ok(z.t<=bb(e),"terminal inequality");
  for(const [q,k]of G.pred[e])if(k===1&&Q.has(q)){a.ok(aa(q)+bb(e)>=0,"seam inequality");ns++;}
 }
 const value=[...W.values()].reduce((s,w)=>s+w,z.s+z.t);
 a.ok(Number.isSafeInteger(value)&&value>P*x.R,"threshold inequality");
 return {value,threshold:P*x.R,rows:nr,seams:ns};
}
const mode=process.argv[2];
if(mode==="pickroot")pickroot();
else if(mode==="prefix")prefix();
else if(mode==="flow")fs.writeFileSync("flow.json",JSON.stringify(inputs.map(gen)));
else{
 const reports=JSON.parse(fs.readFileSync(process.argv[4]??'results-f.json')),u=new Map(reports.map(x=>[x.key,x])),c=[],weak=[],todo=[];
 a.equal(u.size,reports.length);
 for(const x of inputs){const z=u.get(x.key);if(!z){todo.push(x);continue;}u.delete(x.key);
  a.equal(z.R,x.R);
  if(z.method==="dual"){
    const valid=exact(x,z),{W,scale,s,t,method}=z;
    c.push({...x,W,scale,s,t,method,exact:valid});
  }else weak.push({...x,flowLP:z.lp,flowStatus:z.status,flowMethod:z.method});
 }
 a.equal(u.size,0);fs.writeFileSync(process.argv[5]??'stage-small.json',JSON.stringify({c,weak,todo}));
 const f=u=>[u.length,u.reduce((s,x)=>s+x.count,0)];console.log(JSON.stringify({c:f(c),weak:f(weak),todo:f(todo),min:c.length?Math.min(...c.map(x=>x.exact.value-x.exact.threshold)):null}));
}


function prefix(){
 const A=require('assert/strict'),outputs=[],branchParents=[],parentKeys=new Set();
 const ix=new Map(p.map((v,i)=>[v,i])),revTau=s=>s.at(-2)+s.slice(0,-2)+s.at(-1);
 const weight=(a,b)=>{for(let i=1;i<=7;i++)if(a.slice(i)===b.slice(0,7-i))return i;};
 const inverse=s=>s.at(-1)+s.slice(0,-1);
 const cache=new Map(),unique=new Map();
 for(const x of inputs){
  A.ok(!parentKeys.has(x.key));parentKeys.add(x.key);
  const {root,live,classes}=scope(x);if(root.size!==1){branchParents.push({key:x.key,count:x.count,cases:[],defer:true});continue;}
  const q=[...root][0],m0=BigInt('0x'+x.mask),T=p.flatMap((s,i)=>s.startsWith(x.suffix)?[i]:[]);
  let e=q,m=m0;const picked=[],cases=[];
  for(let k=1;k<=6;k++){
   A.equal(e,ix.get(k===1?p[q]:revTau(p[picked.at(-1)])));
   const bit=B[G.cl[e]];
   if((m&bit)||!live.has(e))break;
   picked.push(e);m|=bit;
   const next=G.pred[e].filter(([i,t])=>t===1&&!(m&B[G.cl[i]])).map(([i])=>i).sort((a,b)=>a-b);
   if(!cache.has(e))cache.set(e,p.flatMap((s,i)=>G.cl[i]!==G.cl[e]&&weight(inverse(s),p[e])===3?[i]:[]));
   A.deepEqual(next,cache.get(e).filter(i=>!(m&B[G.cl[i]])));
   const ok=i=>!(m&B[G.cl[i]]);
   const spread=(q,g)=>{const seen=new Set(q.filter(ok));for(const i of seen)for(const [j] of g[i])if(ok(j))seen.add(j);return seen;};
   const L=spread(T,G.future),R=spread(next,G.pred);
   const roots=next.filter(i=>L.has(i)),terminals=T.filter(i=>R.has(i)&&ok(i));
   const have=new Set([...R].filter(i=>L.has(i)).map(i=>G.cl[i]));
   const missed=B.findIndex((b,i)=>!(m&b)&&!have.has(i));
   const path=picked.slice();
   if(missed>=0){cases.push({path,missing:missed});}else{
    const mask=m.toString(16),key=mask+':'+x.suffix+':'+next.join(',');
    const child={key,mask,suffix:x.suffix,R:x.R-1,count:1,roots,terminals,rootList:next};
    A.equal(have.size,classes.length-k);A.ok(roots.length&&terminals.length);
    if(unique.has(key))A.deepEqual(unique.get(key),child);else unique.set(key,child);
    cases.push({path,child:key});
   }
   e=G.pred[e].find(([,t])=>t===0)[0];
  }
  A.ok(cases.length>=1&&cases.length<=6);
  branchParents.push({key:x.key,count:x.count,cases});
 }
 const children=[...unique.values()];fs.writeFileSync('parents.json',JSON.stringify(branchParents));fs.writeFileSync('children.json',JSON.stringify(children));
 const open=branchParents.filter(h=>h.defer||h.cases.some(i=>i.child));
 console.log(JSON.stringify({parents:inputs.length,closedByReach:inputs.length-open.length,branches:branchParents.reduce((s,x)=>s+x.cases.length,0),children:children.length,rootCounts:children.map(x=>x.roots.length)}));
}

function pickroot(){
 const A=require('assert/strict'),out=[],states=[];
 for(const x of inputs){
  const {root,classes}=scope(x), T=p.flatMap((s,i)=>s.startsWith(x.suffix)?[i]:[]);
  const bs=[],m=BigInt('0x'+x.mask),ok=i=>!(m&B[G.cl[i]]);
  const spread=(seeds,g)=>{const z=new Set(seeds.filter(ok));for(const i of z)for(const [j] of g[i])if(ok(j))z.add(j);return z;};
  const past=spread(T,G.future);
  for(const q of root){
   const future=spread([q],G.pred), hit=new Set([...future].filter(i=>past.has(i)).map(i=>G.cl[i])),missing=classes.find(i=>!hit.has(i));
   if(missing!==undefined)bs.push({root:q,missing});
   else{
    const child={...x,key:x.mask+':'+x.suffix+':'+q,rootList:[q],roots:[q],terminals:T.filter(i=>future.has(i)&&ok(i))};
    scope(child);states.push(child);bs.push({root:q,key:child.key});
   }
  }
  A.equal(bs.length,x.roots.length);out.push({key:x.key,branches:bs});
 }
 fs.writeFileSync('root-partition.json',JSON.stringify({out,states}));
 console.log(JSON.stringify({roots:out.reduce((n,s)=>n+s.branches.length,0),survive:states.length,rootless:out.filter(x=>x.branches.every(i=>i.missing!==undefined)).length,uniqStates:new Set(states.map(x=>x.key)).size}));
}
