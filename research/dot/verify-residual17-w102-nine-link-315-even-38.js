"use strict";
const assert=require("node:assert/strict"),fs=require("node:fs"),crypto=require("node:crypto"),path=require("node:path");
const ABC="0123456";
const cls=p=>{const x=p.indexOf("0");return p.slice(x)+p.slice(0,x);};
const tau=p=>p.slice(1,-1)+p[0]+p.at(-1),inverse=p=>p.at(-1)+p.slice(0,-1);
const rename=(e,p)=>[...e].map(c=>p[+c]).join("");
function permutations(p,t,cb){if(!t){cb(p);return;}for(let j=0;j<t.length;j++)permutations(p+t[j],t.slice(0,j)+t.slice(j+1),cb);}
function weight(a,b){for(let j=1;j<=7;j++)if(a.slice(j)===b.slice(0,7-j))return j;}
function successors(a,w){const out=[];permutations(a.slice(w),a.slice(0,w),p=>{if(weight(a,p)!==w)throw Error("bad seam");out.push(p);});return out;}


function makeCatalogue(cap,options,intervals){
 const ps=[],ix=new Map();permutations("",ABC,p=>{ix.set(p,ps.length);ps.push(p);});
 const cid=ps.map(p=>ix.get(cls(p))),tw=ps.map(p=>ix.get(tau(p))),links=ps.map(p=>successors(inverse(p),3).map(q=>ix.get(q)));
 const groups=[],db=[];
 for(const [H0,L0] of options){
  const used=new Uint8Array(720),sequence=[],pre=[0],ids=[];
  function grow(first,h,r){
   const saved=sequence.length;
   for(let k=1,p=first;k<=6;k++,p=tw[p]){
    const c=cid[p];if(used[c])break;used[c]=1;sequence.push(p);
    const rest=h-(6-k),left=L0-r-1,prefix=H0-rest;
    if(rest<0||rest>5*left||left>cap[rest])continue;
    if(intervals&&pre.some((old,j)=>r+1-j>cap[prefix-old]))continue;
    if(left===0){
     const es=sequence.map(i=>ps[i]);
     ids.push(db.length);db.push({es,exit:inverse(ps[p]),canonical:new Set(es.map(cls))});
    }else{
     pre.push(prefix);
     for(const q of links[p])if(!used[cid[q]])grow(q,rest,r+1);
     pre.pop();
    }
   }
   while(sequence.length>saved)used[cid[sequence.pop()]]=0;
  }
  grow(0,H0,0);if(ids.some(i=>db[i].es.length!==6*L0-H0))throw Error("chain accounting");
  if(ids.length)groups.push({h:H0,l:L0,ids});
 }
 return {db,groups};
}



const exterior=(flat,D,admit,lim,mode,capture)=>{
const [groups,db]=flat,abc="0123456", p=[],pi=new Map(),ci=new Map();
function perms(s,r,cb){if(!r){cb(s);return;}for(let j=0;j<r.length;j++)perms(s+r[j],r.slice(0,j)+r.slice(j+1),cb);}
perms("",abc,u=>{pi.set(u,p.length);p.push(u);});perms("0","123456",u=>ci.set(u,ci.size));
const cls=s=>{let j=s.indexOf("0");return s.slice(j)+s.slice(0,j);},ren=(s,u)=>[...s].map(c=>u[+c]).join("");
const mask=Array.from({length:720},(_,j)=>1n<<BigInt(j)),S=p.map(a=>{let out=[];perms(a.slice(4),a.slice(0,4),b=>{for(let w=1;w<4;w++)if(a.slice(w)===b.slice(0,7-w))throw Error("seam");out.push(pi.get(b));});return out;});
const geo=db.map(([a,e])=>({a:a.map(cls),e,ex:pi.get(e),b:a.reduce((m,c)=>m|mask[ci.get(cls(c))],0n)}));
const Q=p.map(u=>Uint16Array.from(ci.keys(),c=>ci.get(cls(ren(c,u)))));
const act=geo.map(()=>new Map()),neg=geo.map(()=>new Map()),targetH=new Map(),rmap=new Map();
for(const str of Object.keys(admit)){const [l,h]=str.split(",").map(Number);if(!targetH.has(l))targetH.set(l,new Set());targetH.get(l).add(48-h);}
const allH=[...new Set([...targetH.values()].flatMap(a=>[...a]))].sort((a,b)=>a-b);
const groups2=groups.map(g=>({...g,d:5+2*g.h-g.l}));
function place(i,q){
 const db0=mode==="literal"?neg[i]:act[i];if(db0.has(q))return db0.get(q);
 const G=geo[i],actQ=Q[q],arr=mode==="literal"?G.a.map(c=>ci.get(cls(ren(c,p[q])))):G.a.map(c=>actQ[ci.get(c)]);
 if(arr.some(c=>c===undefined)||new Set(arr).size!==arr.length)throw Error("projection");
 const z={b:arr.reduce((m,c)=>m|mask[c],0n),a:arr,e:pi.get(ren(G.e,p[q]))};db0.set(q,z);return z;
}
function comp(q,r){return pi.get(ren(p[r],p[q]));}
const good=geo.map((e,i)=>geo.map((_,j)=>mode==="literal"?null:S[e.ex].filter(q=>!(place(j,q).b&e.b))));
const footprints=new Uint8Array(720),hs=[0],rs=[0],levels=Array(10).fill(0),counts={},samples={};let states=0,trials=0,truncated=false;
const possible=(i,h,mark)=>{
 if(mark>=0){for(const z of targetH.get(mark)??[]){if(h<=z&&z<=h+4*(9-i))return true;}return false;}
 if(i>=9)return false;
 for(const [m,total]of targetH)for(const z of total)if(h+m<=z&&z<=h+m+4*(8-i))return true;
 return false;
};
function dfs(i,mark,b,e,prev,action){
 if(++states>lim){truncated=true;return;}levels[i]++;
 if(i===9){const h=hs[i],hv=48-h,key=mark+","+hv;if(!admit[key])throw Error("resource");
  for(let j=0;j<=9;j++)if(rs[j]+(5+2*hv-15)>D[j][hs[j]+hv])return;
  counts[key]=(counts[key]??0)+1;if(capture)capture({mask:mode==='bit'?b:footprints.reduce((m,x,i)=>x?m|mask[i]:m,0n),h:hv,key},p,ci);if(!samples[key])samples[key]=[rs[i],e];return;
 }
 for(const {h,l,d,ids}of groups2){
  if(d!==0&&mark>=0)continue;const m=d? h:mark, H=hs[i]+h,R=rs[i]+l;
  if(!possible(i+1,H,m))continue;
  let ok=true;for(let j=0;j<=i;j++)if(R-rs[j]>D[i-j][H-hs[j]]){ok=false;break;}if(!ok)continue;
  hs[i+1]=H;rs[i+1]=R;
  for(const id of ids){
   const next=i?(mode==="literal"?S[e]:good[prev][id].map(q=>comp(action,q))):[0];
   for(const q of next){
    trials++;const z=place(id,q);
    if(mode==="literal"){
     if(z.a.some(x=>footprints[x]))continue;
     for(const x of z.a)footprints[x]=1;
     dfs(i+1,m,0n,z.e,id,q);
     for(const x of z.a)footprints[x]=0;
    }else{if(b&z.b)continue;dfs(i+1,m,b|z.b,z.e,id,q);}
    if(truncated)return;
   }
  }
 }
}
dfs(0,-1,0n,0,0,0);
return {levels,states,trials,truncated,counts,samples};
};
const graph=(p,ci)=>{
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
};
const boundaryDual=(G,M,R,c)=>{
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
};
const checkReach=(G,M,R,c)=>{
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
const pins=["7a586e78788179679737c6ffa961eb1e7fb00abb","5f762859d927b38abf37bce60ad3496db5334872","95ba51bfeb074a4788b0d0eb085bd7ac720b812d"];
const files=[process.argv[2],path.join(__dirname,"defect17-sequence-cap-overlay.json"),path.join(__dirname,"defect17-shortfall-budget6.json")];
const [raw,ov,bd]=files.map((p,i)=>{
 const b=fs.readFileSync(p),got=crypto.createHash("sha1").update("blob "+b.length+"\x00").update(b).digest("hex");
 assert.equal(got,pins[i]);return b.toString("utf8");
});
const D=raw.trim().split(/\r?\n/).slice(0,10).map((l,i)=>{
 const [k,v]=l.split(":");assert.equal(Number(k),i);return v.trim().split(/\s+/).map(Number);
});
for(const [s,h,_,z] of JSON.parse(bd).drops)if(s<10)D[s][h]=Math.min(D[s][h],z);
for(const [i,t] of Object.entries(JSON.parse(ov).combined))if(+i<10)for(const [h,v]of Object.entries(t))D[i][h]=Math.min(D[i][h],v+ +h+5* +i);
const options=[];
for(const d of [0,3])for(let h=0;h<=48;h+=2){const r=5+2*h-d;if(r>=1&&r<=D[0][h])options.push([h,r]);}
const flat=x=>[x.groups,x.db.map(t=>[t.es,t.exit])];
const a=flat(makeCatalogue(D[0],options,true)),b=flat(makeCatalogue(D[0],options,false));
assert.deepEqual(a,b);
assert.deepEqual(a[0].map(g=>g.ids.length),[1,1,1,1,6,11,14,14,14,10,8,3]);

const quotient=(G,list)=>{
 const p=[],ci=new Map(),ix=new Map(),cs=[];function perm(s,r,f){if(!r){f(s);return;}for(let i=0;i<r.length;i++)perm(s+r[i],r.slice(0,i)+r.slice(i+1),f);}
 perm("","0123456",x=>{ix.set(x,p.length);p.push(x);});perm("0","123456",x=>{ci.set(x,cs.length);cs.push(x);});
 const cls=s=>{const i=s.indexOf("0");return s.slice(i)+s.slice(0,i);},ren=(s,q)=>[...s].map(c=>q[+c]).join("");
 const group=[];perm("012","3456",x=>group.push(x));
 const moves=group.map(q=>{const phase=p.map(s=>ix.get(ren(s,q))),cl=cs.map(s=>ci.get(cls(ren(s,q))));
  if(new Set(phase).size!==5040||new Set(cl).size!==720)throw Error("not bijective");
  const starts=G.starts.map(i=>phase[i]).sort((a,b)=>a-b);if(starts.join()!==G.starts.slice().sort((a,b)=>a-b).join())throw Error("bad boundary stabilizer");
  for(let i=0;i<5040;i++){
   if(G.cl[phase[i]]!==cl[G.cl[i]])throw Error("class equivariance");
   const a=G.pred[i].map(([j,x])=>2*phase[j]+x).sort((a,b)=>a-b),b=G.pred[phase[i]].map(([j,x])=>2*j+x).sort((a,b)=>a-b);
   if(a.join()!==b.join())throw Error("phase equivariance");
  }
  return cl.map(i=>1n<<BigInt(i));
 });
 const rep=new Map();
 for(const [key,num]of list){
  const m=BigInt("0x"+key),v=[];for(let i=0;i<720;i++)if(m&(1n<<BigInt(i)))v.push(i);
  let best=m;for(const q of moves){let u=0n;for(const i of v)u|=q[i];if(u<best)best=u;}
  const k=best.toString(16),z=rep.get(k)??{count:0,originals:[]};
  z.count+=num;z.originals.push([key,num]);rep.set(k,z);
 }
 return [...rep].sort(([a],[b])=>a<b?-1:a>b?1:0);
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

const seamFlow=(G,M,R,z)=>{
 const {cl,pred,future,starts}=G,P=z.scale;
 if(!Number.isSafeInteger(P)||P<1||!Number.isSafeInteger(z.s)||!Number.isSafeInteger(z.t))throw Error("scales");
 const maskOK=i=>(M&(1n<<BigInt(i)))===0n;
 function parse(xs,max){
  const a=new Map();for(const [i,v]of xs){if(!Number.isInteger(i)||i<0||i>=max||!Number.isSafeInteger(v)||a.has(i))throw Error("bad weight");a.set(i,v);}
  return a;
 }
 const W=parse(z.W,720), rows=[]; let A,B;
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
    rows.push([entry,exit,[...classes],wsum]);
   }
   exit=pred[exit].find(([,k])=>k===0)[0];
  }
 }
 const links=[];for(const p of E)for(const [q,k] of pred[p])if(k===1&&Q.has(q))links.push([p,q]);
 if(z.A===undefined&&z.B===undefined){
  const restored=restore(z,{rows:rows.map(([q,p,C])=>[q,p,...C]),links,roots:[...Q].filter(q=>root.has(q)),starts:[...Q],ends:[...E]});
  A=parse(restored.A,5040);B=parse(restored.B,5040);
 }else{A=parse(z.A,5040);B=parse(z.B,5040);}
 for(const [q,p,,sum]of rows)if(sum+a(q)+b(p)>P)throw Error("row inequality");
 for(const x of A.keys())if(!Q.has(x))throw Error("spurious start");for(const x of B.keys())if(!E.has(x))throw Error("spurious end");
 for(const entry of Q)if(root.has(entry)&&z.s>a(entry))throw Error("root inequality");
 for(const exit of E){
  if(z.t>b(exit))throw Error("terminal inequality");
  for(const [q,isSeam]of pred[exit])if(isSeam&&Q.has(q)){nSeam++;if(b(exit)+a(q)<0)throw Error("seam inequality");}
 }
 const value=[...W.values()].reduce((v,x)=>v+x,z.s+z.t);
 if(!Number.isSafeInteger(value)||value<=P*R)throw Error("threshold inequality");
 return {value,threshold:P*R,nRow,nSeam,A:[...A],B:[...B]};
};
const totals={"0,38":{"p":9536,"n":510,"reach":57,"boundary":355,"flow":98},"4,38":{"p":9600,"n":272,"reach":54,"boundary":173,"flow":45},"2,38":{"p":11584,"n":446,"reach":65,"boundary":323,"flow":58}}, rawCount={"0,38":758,"4,38":448,"2,38":697};
const groups=[["0,38"],["4,38"],["2,38"]];
const certFiles=[];
const payloadParts=["residual17-w102-nine-link-315-even-38-00.b64","residual17-w102-nine-link-315-even-38-01.b64","residual17-w102-nine-link-315-even-38-02.b64","residual17-w102-nine-link-315-even-38-03.b64","residual17-w102-nine-link-315-even-38-04.b64","residual17-w102-nine-link-315-even-38-05.b64","residual17-w102-nine-link-315-even-38-06.b64","residual17-w102-nine-link-315-even-38-07.b64","residual17-w102-nine-link-315-even-38-08.b64","residual17-w102-nine-link-315-even-38-09.b64","residual17-w102-nine-link-315-even-38-10.b64","residual17-w102-nine-link-315-even-38-11.b64","residual17-w102-nine-link-315-even-38-12.b64","residual17-w102-nine-link-315-even-38-13.b64","residual17-w102-nine-link-315-even-38-14.b64","residual17-w102-nine-link-315-even-38-15.b64","residual17-w102-nine-link-315-even-38-16.b64","residual17-w102-nine-link-315-even-38-17.b64","residual17-w102-nine-link-315-even-38-18.b64","residual17-w102-nine-link-315-even-38-19.b64","residual17-w102-nine-link-315-even-38-20.b64","residual17-w102-nine-link-315-even-38-21.b64","residual17-w102-nine-link-315-even-38-22.b64","residual17-w102-nine-link-315-even-38-23.b64","residual17-w102-nine-link-315-even-38-24.b64","residual17-w102-nine-link-315-even-38-25.b64","residual17-w102-nine-link-315-even-38-26.b64","residual17-w102-nine-link-315-even-38-27.b64","residual17-w102-nine-link-315-even-38-28.b64","residual17-w102-nine-link-315-even-38-29.b64"];
const read=f=>fs.readFileSync(path.join(__dirname,f),"utf8");
const enc=payloadParts.map(f=>read(f).trim()).join("");
assert.equal(enc.length,1226468);assert.match(enc,/^[A-Za-z0-9+/]+={0,2}$/);
const frozen=require("node:zlib").gunzipSync(Buffer.from(enc,"base64"),{maxOutputLength:1859365});
assert.equal(frozen.length,1859365);assert.equal(crypto.createHash("sha256").update(frozen).digest("hex"),"3a848f489e34fedfc7365136549fad49f78923f8edba8f4aff6ee1cc469ae810");
const bundled=JSON.parse(frozen), extras=[];
for(const [filename,rows]of Object.entries(bundled)){
 if(Array.isArray(rows)){const pair=filename.split(".")[0];assert.ok(Object.hasOwn(totals,pair));for(const x of rows)extras.push(x.r!==undefined?{pair,mask:x.m,count:x.n,kind:"reach",missing:x.r}:{pair,mask:x.m,count:x.n,kind:"boundary",P:x.p,T:x.t,W:x.w});}
 else{const {pair,mask,count,kind,scale,W,A,B,s,t}=rows;assert.ok(Object.hasOwn(totals,pair));extras.push({pair,mask,count,kind,scale,W,A,B,s,t});}
}
const certs=certFiles.flatMap(f=>JSON.parse(read(f))).concat(extras);
const certsByPair={};for(const c of certs){assert.ok(totals[c.pair]);(certsByPair[c.pair]??=[]).push(c);}
function unpack(s,digits,max,sign){
 const out=[];if(s==="")return out;
 const seen=new Set();for(const z of s.split(",")){
  assert.match(z,sign?/^[0-9a-z]{3}-?[0-9a-z]+$/:/^[0-9a-z]{3,}$/);
  const i=parseInt(z.slice(0,digits),36),v=parseInt(z.slice(digits),36);
  assert.ok(i>=0&&i<max&&Number.isSafeInteger(v)&&v!==0&&!seen.has(i)&& (sign||v>0));
  seen.add(i);out.push([i,v]);
 }
 return out;
}
const mode=process.argv[3]??"all";
assert.ok(["all","a","b","c","d"].includes(mode));const selected=mode==="all"?groups:[groups["abcd".indexOf(mode)]];
let target={};let G,negative;
for(const group of selected){
 const admit=Object.fromEntries(group.map(k=>[k,1])),want=Object.fromEntries(group.map(k=>[k,totals[k].p]));
 let m;
 for(const q of ["bit","literal"]){
  const z=new Map();const r=exterior(a,D,admit,900000,q,(b,p,ci)=>{
    if(!G)G=graph(p,ci);const key=b.key+":"+b.mask.toString(16);z.set(key,(z.get(key)??0)+1);
  });
  assert.equal(r.truncated,false);assert.deepEqual(r.counts,want);
  if(q==="bit")m=z;else assert.deepEqual([...m].sort(),[...z].sort());
 }
 for(const pair of group){
  const same=[...m].filter(([k])=>k.startsWith(pair+":")).map(([k,n])=>[k.split(":")[1],n]);assert.equal(same.length,rawCount[pair]);
  const R=2*Number(pair.split(",")[1])-10,census=quotient(G,same),q=new Map(census);
  const st={p:0,n:0,reach:0,boundary:0,flow:0};
  for(const c of certsByPair[pair]){
   const r=q.get(c.mask);assert.ok(r);q.delete(c.mask);assert.equal(r.count,c.count);
   const M=BigInt("0x"+c.mask);assert.equal(c.R,undefined);
   if(c.kind==="reach"){assert.equal(checkReach(G,M,R,{stage:"reach",missing:c.missing}),"reach");}
   else if(c.kind==="boundary"){
    const W=Array(720).fill(0);for(const [i,v]of unpack(c.W,2,720,false))W[i]=v;
    boundaryDual(G,M,R,{P:c.P,penalties:c.T,weights:W});
   }else{
    assert.equal(c.kind,"flow");
    const C={scale:c.scale,W:unpack(c.W,3,720,true),s:c.s,t:c.t};
    const p=seamFlow(G,M,R,C);if(!negative)negative={M,R,C:{...C,A:p.A,B:p.B}};
   }
   st[c.kind]++;st.n++;st.p+=c.count;
  }
  assert.equal(q.size,0);assert.deepEqual(st,totals[pair]);target[pair]=st;
 }
}
if(negative)assert.throws(()=>seamFlow(G,negative.M,negative.R,{...negative.C,t:negative.C.t+1000000000}),/terminal inequality/);
console.log(JSON.stringify(target));

