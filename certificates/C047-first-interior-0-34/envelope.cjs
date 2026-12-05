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
 const ss=x.suffixes;a.ok(ss.length>=1&&ss.length<=2);for(const s of ss){a.match(s,/^[0-6]{3}$/);a.equal(new Set(s).size,3);}a.equal(x.R,58);a.equal(x.key,x.mask+":"+ss.join(",")+":"+x.need);
 const m=BigInt("0x"+x.mask),ok=i=>!(m&B[G.cl[i]]),T=p.flatMap((s,i)=>ss.some(y=>s.startsWith(y))?[i]:[]);
 a.equal(T.length,24*ss.length);
 const reach=(q,g)=>{const s=new Set(q.filter(ok));for(const i of s)for(const [j]of g[i])if(ok(j))s.add(j);return s;};
 const rr=reach(G.starts,G.pred),ll=reach(T,G.future),live=new Set([...rr].filter(i=>ll.has(i)));
 const root=new Set(G.starts.filter(i=>live.has(i))),end=new Set(T.filter(i=>live.has(i)));
 
 const required=BigInt("0x"+x.need);a.equal(m&required,0n);const classes=B.flatMap((b,i)=>required&b?[i]:[]),hit=new Set([...live].map(i=>G.cl[i]));
 a.ok(classes.length===314-x.distance/2&&classes.length>=298&&classes.length<=313);a.ok(classes.every(i=>hit.has(i)));
 return {root,end,live,classes};
}

function gen(x){
 const {root,end,live,classes}=scope(x),required=new Set(classes),rows=[],Q=new Set(),E=new Set();
 for(const q of live){
  const pred=G.future[q].filter(([v,t])=>t===1&&live.has(v)).map(([v])=>G.cl[v]);
  if(!root.has(q)&&!pred.length)continue;
  const used=new Set();let z=q;
  while(used.size<6&&live.has(z)&&!used.has(G.cl[z])){
   used.add(G.cl[z]);if(!root.has(q)&&!pred.some(c=>!used.has(c)))break;
   if(end.has(z)||G.pred[z].some(([v,t])=>t===1&&live.has(v)&&!used.has(G.cl[v]))){rows.push([q,z,...[...used].filter(c=>required.has(c))]);Q.add(q);E.add(z);}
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
function reconstruct(x,z){
 const g=gen(x),P=z.scale,net=z.net;
 a.ok(Number.isSafeInteger(P)&&P>0&&Number.isSafeInteger(net));
 const W=new Map(z.W),Q=new Map(g.starts.map((q,i)=>[q,i])),E=new Map(g.ends.map((e,i)=>[e,Q.size+i])),anchor=Q.size+E.size,N=anchor+1;
 const edges=Array.from({length:N},()=>[]);
 const edge=(u,v,w)=>{a.ok(Number.isInteger(u)&&Number.isInteger(v)&&Number.isSafeInteger(w));edges[u].push([v,w]);};
 for(const [q,e,...classes] of g.rows)edge(E.get(e),Q.get(q),P-classes.reduce((w,c)=>w+(W.get(c)??0),0));
 for(const [e,q] of g.links)edge(Q.get(q),E.get(e),0);
 for(const q of g.roots)edge(Q.get(q),anchor,0);
 for(const e of g.terminals)edge(anchor,E.get(e),-net);
 const d=Array(N).fill(0),pending=new Uint8Array(N).fill(1),queue=Array.from({length:N},(_,i)=>i);
 let work=0;
 for(let k=0;k<queue.length;k++){
  const u=queue[k];pending[u]=0;
  for(const [v,w]of edges[u]){
   if(++work>4000000)throw Error("potential reconstruction cap");
   const t=d[u]+w;a.ok(Number.isSafeInteger(t));
   if(t<d[v]){d[v]=t;if(!pending[v]){queue.push(v);pending[v]=1;}}
  }
 }
 const shift=d[anchor],A=[...Q].map(([q,i])=>[q,d[i]-shift]),B=[...E].map(([e,i])=>[e,shift-d[i]]);
 return {...z,A,B,s:0,t:net};
}

const mode=process.argv[2];
if(mode==="flow")fs.writeFileSync("flow.json",JSON.stringify(inputs.map(gen)));
else{
 const reports=JSON.parse(fs.readFileSync(process.argv[4]??'results-f.json')),u=new Map(reports.map(x=>[x.key,x])),c=[],weak=[],todo=[];
 a.equal(u.size,reports.length);
 for(const x of inputs){let z=u.get(x.key);if(!z){todo.push(x);continue;}u.delete(x.key);
  a.equal(z.R,x.R);
  if(z.method==="dual"){
    if(z.A===undefined&&z.B===undefined)z=reconstruct(x,z);
    const valid=exact(x,z),{W,scale,s,t,method}=z;
    c.push({...x,W,scale,s,t,method,exact:valid});
  }else weak.push({...x,flowLP:z.lp,flowStatus:z.status,flowMethod:z.method});
 }
 a.equal(u.size,0);fs.writeFileSync(process.argv[5]??'stage-small.json',JSON.stringify({c,weak,todo}));
 const f=u=>[u.length,u.reduce((s,x)=>s+x.count,0)];console.log(JSON.stringify({c:f(c),weak:f(weak),todo:f(todo),min:c.length?Math.min(...c.map(x=>x.exact.value-x.exact.threshold)):null}));
}
