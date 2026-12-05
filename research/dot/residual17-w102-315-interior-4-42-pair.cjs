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
const a188=require('assert/strict'),graph188=new Map();
function packPairs(x){
 const g=gen(x),by=new Map(),edges=new Map(),rr=new Set(g.roots),tt=new Set(g.terminals);
 for(const r of g.rows){const q=r[0];if(!by.has(q))by.set(q,[]);by.get(q).push(r);}
 for(const [e,q] of g.links){if(!edges.has(e))edges.set(e,[]);edges.get(e).push(q);}
 const Q=new Set(),E=new Set(),rows=[],seen=new Set();
 let trials=0;
 for(const [q,e,...p] of g.rows){
  const m=p.reduce((t,c)=>t|B[c],0n);
  for(const h of edges.get(e)??[])for(const [,v,...j] of by.get(h)){
   if(++trials>2000000)throw Error('pair trial cap');
   if(j.some(c=>m&B[c]))continue;
   const classes=p.concat(j).sort((a,b)=>a-b),k=[q,v,...classes].join(',');
   if(seen.has(k))continue;
   seen.add(k);rows.push([q,v,...classes]);Q.add(q);E.add(v);
   if(rows.length>250000)throw Error('pair row cap');
  }
 }
 const starts=[...Q],ends=[...E],links=g.links.filter(([e,q])=>E.has(e)&&Q.has(q));
 return {...x,R:x.R/2,classes:g.classes,rows,starts,ends,links,roots:starts.filter(q=>rr.has(q)),terminals:ends.filter(e=>tt.has(e)),trials};
}
function exactPair(x,z,expected){
 a188.ok(x.R===72||x.R===74);a188.equal(z.R,x.R/2);const {root,end,live,classes}=scope(x),P=z.scale;
 const q00=new Set(),e00=new Set(),sets=new Set();
 const map=(u,test)=>{const m=new Map();for(const [i,v] of u){a188.ok(test(i)&&Number.isSafeInteger(v)&&!m.has(i));m.set(i,v);}return m;};
 const cls=new Set(classes),W=map(z.W,i=>cls.has(i)),A=map(z.A,i=>live.has(i)),D=map(z.B,i=>live.has(i));
 const A0=q=>A.get(q)??0,D0=e=>D.get(e)??0;
 a188.ok(Number.isSafeInteger(P)&&P>0&&Number.isSafeInteger(z.s)&&Number.isSafeInteger(z.t));
 const next=i=>G.pred[i].filter(([j,t])=>t===1&&live.has(j)).map(([j])=>j);
 const back=i=>G.future[i].filter(([j,t])=>t===1&&live.has(j)).map(([j])=>j);
 const ix=new Map(p.map((v,i)=>[v,i])),rt=i=>{const s=p[i];return ix.get(s.at(-2)+s.slice(0,-2)+s.at(-1));};
 function walk(q,already,cb){
  let e=q;const S=new Set();
  const entering=back(q);
  for(let k=0;k<6&&live.has(e);k++,e=rt(e)){
   const c=G.cl[e];if(S.has(c)||already.has(c))break;S.add(c);
   if(!root.has(q)&&!entering.some(i=>!S.has(G.cl[i])))break;
   if(end.has(e)||next(e).some(i=>!S.has(G.cl[i])))cb(e,S);
  }
 }
 for(const q of live)walk(q,new Set(),(e,u)=>{
  for(const h of next(e))walk(h,u,(v,w)=>{
   const union=[...u,...w].sort((a,b)=>a-b), k=[q,v,...union].join(',');
   if(sets.has(k))return;sets.add(k);q00.add(q);e00.add(v);
   const weight=union.reduce((n,c)=>n+(W.get(c)??0),A0(q)+D0(v));
   a188.ok(Number.isSafeInteger(weight)&&weight<=P,'pair row inequality');
  });
 });
 const rows=expected.rows;
 a188.equal(sets.size,rows.length);a188.ok(rows.every(x=>sets.has(x.join(','))));
 for(const q of A.keys())a188.ok(q00.has(q));for(const e of D.keys())a188.ok(e00.has(e));
 for(const q of q00)if(root.has(q))a188.ok(z.s<=A0(q),'root inequality');
 let seams=0;
 for(const e of e00){if(end.has(e))a188.ok(z.t<=D0(e),'terminal inequality');for(const q of next(e))if(q00.has(q)){a188.ok(A0(q)+D0(e)>=0,'seam inequality');seams++;}}
 a188.equal(seams,expected.links.length);
 const v=[...W.values()].reduce((s,x)=>s+x,z.s+z.t);a188.ok(Number.isSafeInteger(v)&&v>(x.R/2)*P,'threshold inequality');
 return {value:v,threshold:(x.R/2)*P,rows:sets.size,seams};
}
if(mode==='pairflow'){
 const gs=inputs.map(x=>{a188.ok(x.R===72||x.R===74);const g=packPairs(x);console.log(JSON.stringify({k:x.key.slice(-16),rows:g.rows.length,links:g.links.length,trials:g.trials}));return g;});
 fs.writeFileSync('flow.json',JSON.stringify(gs));
}else if(mode==='pairreplay'){
 const g=new Map(JSON.parse(fs.readFileSync('flow.json')).map(x=>[x.key,x])),cert=JSON.parse(fs.readFileSync(process.argv[4]??'results-f.json'));
 const m=new Map(cert.map(z=>[z.key,z])),c=[],weak=[],todo=[];a188.equal(m.size,cert.length);
 for(const x of inputs){const z=m.get(x.key);if(!z){todo.push(x);continue;}m.delete(x.key);if(z.method!=='dual'){weak.push({...x,flowLP:z.lp,flowStatus:z.status,flowMethod:z.method});continue;}
  const exact=exactPair(x,z,g.get(x.key)),{W,scale,s,t,method,R,key}=z;c.push({W,scale,s,t,method,R,key,exact});
 }
 a188.equal(m.size,0);fs.writeFileSync(process.argv[5]??'stage.json',JSON.stringify({c,weak,todo}));console.log(JSON.stringify({exact:c.length,weak:weak.length,todo:todo.length,bounds:weak.map(x=>x.flowLP)}));
}else throw Error('mode');
