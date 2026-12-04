const fs=require("fs"), zlib=require("zlib"), assert=require("node:assert/strict"), U=JSON.parse(fs.readFileSync(process.argv[2]??"input.json")),p=[],ci=new Map();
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
})(p,ci),flow=(G,M,R,z)=>{
 const {cl,pred,future,starts}=G,P=z.scale;
 if(!Number.isSafeInteger(P)||P<1||!Number.isSafeInteger(z.s)||!Number.isSafeInteger(z.t))throw Error("scales");
 const maskOK=i=>(M&(1n<<BigInt(i)))===0n;
 function parse(xs,max){
  const a=new Map();for(const [i,v]of xs){if(!Number.isInteger(i)||i<0||i>=max||!Number.isSafeInteger(v)||a.has(i))throw Error("bad weight");a.set(i,v);}
  return a;
 }
 const W=parse(z.W,720),A=parse(z.A,5040),B=parse(z.B,5040);
 for(const i of W.keys())if(!maskOK(i))throw Error("outside class");
 const root=new Set(starts.filter(q=>maskOK(cl[q]))),reachable=new Set(root);
 for(const v of reachable)for(const [u] of pred[v])if(maskOK(cl[u]))reachable.add(u);
 const Q=new Set(),E=new Set();let nRow=0,nSeam=0;
 const a=q=>A.get(q)??0,b=p=>B.get(p)??0,w=c=>W.get(c)??0;
 for(const entry of reachable){
  let exit=entry,classes=new Set();const isRoot=root.has(entry);let wsum=0;
  for(let n=1;n<=6&&reachable.has(exit)&&!classes.has(cl[exit]);n++){
   classes.add(cl[exit]);wsum+=w(cl[exit]);
   if(isRoot||future[entry].some(([v,k])=>k===1&&reachable.has(v)&&!classes.has(cl[v]))){
    Q.add(entry);E.add(exit);nRow++;
    if(wsum+a(entry)+b(exit)>P)throw Error("row inequality");
   }
   exit=pred[exit].find(([,k])=>k===0)[0];
  }
 }
 for(const x of A.keys())if(!Q.has(x))throw Error("spurious start");for(const x of B.keys())if(!E.has(x))throw Error("spurious end");
 for(const entry of Q)if(root.has(entry)&&z.s>a(entry))throw Error("root inequality");
 for(const exit of E){
  if(z.t>b(exit))throw Error("terminal inequality");
  for(const [q,isSeam]of pred[exit])if(isSeam&&Q.has(q)){nSeam++;if(b(exit)+a(q)<0)throw Error("seam inequality");}
 }
 const value=[...W.values()].reduce((v,x)=>v+x,z.s+z.t);
 if(!Number.isSafeInteger(value)||value<=P*R)throw Error("threshold inequality");
 return {value,threshold:P*R,nRow,nSeam};
},boundary=(G,M,R,c)=>{
 const {cl,pred,future,starts}=G,P=c.P,T=c.penalties,W=c.weights;
 if(!Number.isSafeInteger(P)||P<=0||T.length!==2||T.some(x=>!Number.isSafeInteger(x)||x<0)||W.length!==720||W.some(x=>!Number.isSafeInteger(x)||x<0))throw Error("bad certificate");
 const available=i=>(M&(1n<<BigInt(cl[i])))===0n,seed=starts.filter(available),reach=new Set(seed);
 for(const p of reach)for(const [a]of pred[p])if(available(a))reach.add(a);
 let sum=-T[0]-T[1];
 for(let c=0;c<720;c++){
  if((M&(1n<<BigInt(c)))===0n)sum+=W[c];else if(W[c]!==0)throw Error("outside class has weight");
 }
 if(!Number.isSafeInteger(sum)||sum<=P*R)throw Error("not an exclusion");
 const S=new Set(seed);
 let rows=0,tight=0;
 for(const q of reach){
  const firstPossible=S.has(q);let at=q,w=0;const chain=[];
  for(let count=1;count<=6&&reach.has(at);count++){
   const c=cl[at];if(chain.includes(c))break;
   chain.push(c);w+=W[c];
   const canContinue=(arcs)=>arcs.some(([p,t])=>t===1&&reach.has(p)&&!chain.includes(cl[p]));
   const before=canContinue(future[q]);
   if(before||firstPossible){
    const outgoing=canContinue(pred[at]);const bound=P+(before?0:T[0])+(outgoing?0:T[1]);if(w>bound)throw Error("inadmissible dual");
    rows++;if(w===bound)tight++;
   }
   at=pred[at].find(([,t])=>t===0)[0];
  }
 }
 return {sum,threshold:P*R,rows,tight};
},reach=(G,M,R,c)=>{
 const {cl,pred,future,starts}=G,available=i=>(M&(1n<<BigInt(cl[i])))===0n;
 const seed=starts.filter(available),reach=new Set(seed),seedSet=new Set(seed);
 for(const p of reach)for(const e of pred[p])if(available(e[0]))reach.add(e[0]);
 if(c.stage==="reach"){
  if((M&(1n<<BigInt(c.missing)))!==0n||[...reach].some(p=>cl[p]===c.missing))throw Error("not unreachable");
  return "reach";
 }
 if(!c.dual||c.dual.length!==720||c.dual.some(w=>!Number.isInteger(w)||w<0))throw Error("invalid dual weights");
 let bags=0,total=0;for(let i=0;i<720;i++)if((M&(1n<<BigInt(i)))===0n)total+=c.dual[i];else if(c.dual[i]!==0)throw Error("outside weight");
 if(total<=60*R)throw Error("weak dual");
 for(const p of reach)if(seedSet.has(p)||future[p].some(([i,t])=>t===1&&reach.has(i))){
  const path=new Set();let a=p,acc=0;
  for(let l=1;l<=6&&reach.has(a)&&!path.has(cl[a]);l++){
   path.add(cl[a]);acc+=c.dual[cl[a]];bags++;if(acc>60)throw Error("bad row dual");
   a=pred[a].find(([,t])=>t===0)[0];
  }
 }
 return {total,threshold:60*R,bags};
};

function restore(z, g) {
 const SOURCE=10080,N=SOURCE+1, adjacency=Array.from({length:N},()=>[]);
 const W=new Map(z.W);
 function edge(from,to,c){if(!Number.isSafeInteger(c))throw Error("exact cost");adjacency[from].push([to,c]);}
 for(const [q,p,...classes] of g.rows)edge(p+5040,q,z.scale-classes.reduce((a,c)=>a+(W.get(c)??0),0));
 for(const [p,q] of g.links)edge(q,p+5040,0);
 for(const q of g.roots)edge(q,SOURCE,-z.s);
 for(const p of g.ends)edge(SOURCE,p+5040,-z.t);
 const D=Array(N).fill(0), queued=new Uint8Array(N).fill(1), Q=new Int32Array(N+1);
 for(let q=0;q<N;q++)Q[q]=q;let head=0,tail=N,visits=0;
 while(head!==tail){
  const v=Q[head];head=(head+1)%Q.length;queued[v]=0;
  for(const [u,c] of adjacency[v]){
   if(++visits>10000000)throw Error("reconstruction visit limit");
   const d=D[v]+c;if(d>=D[u])continue;if(!Number.isSafeInteger(d))throw Error("exact distance");D[u]=d;
   if(!queued[u]){Q[tail]=u;tail=(tail+1)%Q.length;queued[u]=1;}
  }
 }
 for(let i=0;i<N;i++)for(const [j,c]of adjacency[i])if(D[j]>D[i]+c)throw Error("restoration");
 const H=D[SOURCE];
 return {A:g.starts.map(i=>[i,D[i]-H]).filter(x=>x[1]),B:g.ends.map(i=>[i,H-D[i+5040]]).filter(x=>x[1]),visits};
}

const matrix=(G,M)=>{
 const {cl,pred,future,starts}=G,available=i=>(M&(1n<<BigInt(cl[i])))===0n;
 const seed=starts.filter(available),reach=new Set(seed),seedSet=new Set(seed);
 for(const p of reach)for(const [j]of pred[p])if(available(j))reach.add(j);
 const cls=[];for(let i=0;i<720;i++)if((M&(1n<<BigInt(i)))===0n)cls.push(i);
 const hit=new Set([...reach].map(i=>cl[i]));const missing=cls.filter(i=>!hit.has(i));if(missing.length)return {missing};
 const startsUsed=new Set(),endsUsed=new Set(),rows=[];
 for(const q of reach){
  const before=future[q].filter(([p,t])=>t===1&&reach.has(p)).map(([p])=>cl[p]);
  if(!seedSet.has(q)&&!before.length)continue;
  const covered=new Set();let p=q;
  while(covered.size<6&&reach.has(p)&&!covered.has(cl[p])){
    covered.add(cl[p]);if(!seedSet.has(q)&&before.every(c=>covered.has(c)))break;
    startsUsed.add(q);endsUsed.add(p);rows.push([q,p,...covered]);p=pred[p].find(([,x])=>x===0)[0];
  }
 }
 const a=[...startsUsed],b=[...endsUsed],links=[];
 for(const p of b)for(const [q,t]of pred[p])if(t===1&&startsUsed.has(q))links.push([p,q]);
 return {classes:cls,starts:a,ends:b,rows,links,roots:seed.filter(q=>startsUsed.has(q))};
};



const I=process.argv[3]??"bundle.json.gz";
const D=JSON.parse(I.endsWith(".gz")?zlib.gunzipSync(fs.readFileSync(I)):fs.readFileSync(I));
const modes={reach:0,boundary:0,flow:0,split:0,alias:0}, bits=Array.from({length:720},(_,i)=>1n<<BigInt(i));
const {cl,pred,starts}=G, records=new Map(D.nodes.map(x=>[x.key,x])), basic=new Map(D.base.map(x=>[x.m??x.mask,x])), done=new Set(), claimed=new Set(), aliasNeed=new Map();
assert.equal(D.nodes.length,records.size);assert.equal(D.base.length,basic.size);
function phase(g,M,R,z){
 const a=restore(z,matrix(g,M));return flow(g,M,R,{...z,A:a.A,B:a.B});
}
function certifyReach(g,M,R,missing){
 assert.ok(Number.isInteger(missing)&&missing>=0&&missing<720);
 reach(g,M,R,{stage:"reach",missing});
}
function unpack(s,n){return s===""?[]:s.split(",").map(x=>{
 assert.match(x,/^[0-9a-z]+-?[0-9a-z]+$/);
 return [parseInt(x.slice(0,n),36),parseInt(x.slice(n),36)];
});}
function children(x,M,g){
 assert.ok(x.R>=2);
 const catalogue=[];
 for(const q of g.starts){
  if(M&bits[cl[q]])continue;
  let p=q,used=M;
  for(let len=1;len<=6&&!(used&bits[cl[p]]);len++){
   used|=bits[cl[p]];catalogue.push({q,p,len,used});
   p=pred[p].find(e=>e[1]===0)[0];
  }
 }
 const tri=([q,p,len])=>q+":"+p+":"+len, root=new Set(g.starts);
 assert.deepEqual(catalogue.map(({q,p,len})=>tri([q,p,len])).sort(),matrix(g,M).rows.filter(([q])=>root.has(q)).map(([q,p,...C])=>tri([q,p,C.length])).sort());
 const groups=new Map();
 for(const {q,p,len,used}of catalogue){
  const roots=pred[p].filter(([v,t])=>t===1&&!(used&bits[cl[v]])).map(([v])=>v).sort((a,b)=>a-b);
  const mask=used.toString(16),sig=mask+":"+roots.join(",");
  if(!groups.has(sig))groups.set(sig,{key:x.key+"w"+groups.size,parent:x.key,mask,R:x.R-1,roots,rows:[]});
  groups.get(sig).rows.push([q,p,len]);
 }
 assert.ok(groups.size>0);return [...groups.values()];
}
function walk(x){
 const M=BigInt("0x"+x.mask),g={...G,starts:x.roots??G.starts},z=records.get(x.key);
 if(x.parent!==undefined){
  assert.ok(z,"Missing certificate node "+x.key);assert.ok(!claimed.has(x.key));claimed.add(x.key);
  for(const f of ["key","parent","mask","R","roots","rows"])assert.deepEqual(x[f],z[f],"wrong cut "+x.key+" "+f);
  if(z.kind==="reach"){certifyReach(g,M,x.R,z.missing[0]);modes.reach++;done.add(x.key);return;}
  if(z.kind==="flow"){
   const value=phase(g,M,x.R,z);assert.deepEqual(value,z.exact);modes.flow++;done.add(x.key);return;
  }
  if(z.kind==="alias"){
   const t=records.get(z.to);assert.ok(t?.kind==="flow");
   for(const f of ["mask","R","roots"])assert.deepEqual(z[f],t[f]);
   aliasNeed.set(x.key,z.to);modes.alias++;return;
  }
  assert.equal(z.kind,"split");
 }else{
  const v=basic.get(x.mask);
  if(v){
   assert.equal(x.count,v.count??v.n);basic.delete(x.mask);
   if(v.r!==undefined){certifyReach(g,M,x.R,v.r);modes.reach++;return;}
   if(v.kind==="flow"){
    assert.equal(x.key,v.key);assert.equal(x.pair,v.pair);
    assert.deepEqual(phase(g,M,x.R,{...v,W:unpack(v.W,3)}),v.exact);modes.flow++;return;
   }
   const W=Array(720).fill(0),seen=new Set();
   for(const [i,w]of unpack(v.w,2)){assert.ok(i>=0&&i<720&&!seen.has(i));seen.add(i);W[i]=w;}
   boundary(g,M,x.R,{P:v.p,penalties:v.t,weights:W});modes.boundary++;return;
  }
 }
 modes.split++;
 for(const next of children(x,M,g))walk(next);
}
assert.equal(U.length,194);assert.equal(U.reduce((s,x)=>s+x.count,0),12416);
for(const x of U){assert.equal(x.pair,"2,42");assert.equal(x.R,74);walk(x);}
assert.equal(basic.size,0);assert.equal(claimed.size,records.size);
for(const to of aliasNeed.values())assert.ok(done.has(to));
console.log(JSON.stringify({pairs:1,orbits:U.length,placements:12416,modes,nodes:claimed.size}));

