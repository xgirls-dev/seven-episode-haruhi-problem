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
const findCert=(G,covered,r,mode="both")=>{
 const {cl,pred,starts}=G,is=Array.from({length:720},(_,i)=>(covered&(1n<<BigInt(i)))===0n),nr=is.filter(Boolean).length;
 const seen=new Uint8Array(5040),hit=new Uint8Array(720),q=[];
 const startFlag=new Uint8Array(5040);for(const p of starts)startFlag[p]=1;
 for(const p of starts)if(is[cl[p]]&&!seen[p]){q.push(p);seen[p]=1;hit[cl[p]]=1;}
 if(!q.length)return {stage:"start",nr};
 for(let a=0;a<q.length;a++)for(const [t]of pred[q[a]])if(is[cl[t]]&&!seen[t]){q.push(t);seen[t]=1;hit[cl[t]]=1;}
 if(hit.reduce((s,x)=>s+x,0)!==nr)return {stage:"reach",nr,phases:q.length,missing:hit.findIndex((v,i)=>!v&&is[i])};
 const best=new Uint8Array(720),rowMax=[],rowKeys=new Set();
 for(const p of q){
  if(!startFlag[p]&&!G.future[p].some(([j,k])=>k===1&&seen[j]))continue;
  let t=p,nn=0;const ids=[];
  while(nn<6&&seen[t]){
   if(ids.includes(cl[t]))break;
   ids.push(cl[t]);nn++;const e=pred[t].find(z=>z[1]===0);if(!e)throw Error("orbit");t=e[0];
  }
  for(const c of ids)best[c]=Math.max(best[c],nn);
  if(ids.length){const k=ids.slice().sort((a,b)=>a-b).join(",");if(!rowKeys.has(k)){rowKeys.add(k);rowMax.push(ids);}}
 }
 let holesBound=0;for(let j=0;j<720;j++)if(is[j]){
   if(!best[j])return {stage:"no-row",nr,phases:q.length};
   holesBound+=360/best[j]-60;
 }
 const H=6*r-nr;if(holesBound>60*H)return {stage:"hole-cover",nr,phases:q.length,holesBound,dual:Array.from(best,x=>x?60/x:0)};
 const rowOf=Array.from({length:720},()=>[]), W=new Int16Array(720), deficit=new Int16Array(rowMax.length), C=[];
 for(let j=0;j<720;j++)if(is[j]){W[j]=60/best[j];C.push(j);}
 for(const [i,ls]of rowMax.entries()){
  let slack=60;for(const j of ls){slack-=W[j];rowOf[j].push(i);}if(slack<0)throw Error("dual infeasible");deficit[i]=slack;
 }
 let mx=0;
 for(const x of C.sort((a,b)=>rowOf[a].length-rowOf[b].length||a-b)){
   let d=60;for(const ri of rowOf[x])d=Math.min(d,deficit[ri]);
   if(d>0){W[x]+=d;for(const ri of rowOf[x])deficit[ri]-=d;}
 }
 for(const j of C)mx+=W[j];
 if(mx>60*r)return {stage:"row-cover-dual",nr,phases:q.length,mx,dual:[...W]};
 const row=Array.from({length:721},()=>new Set()),any=Array.from({length:721},()=>new Set());
 for(const p of q)for(const [t,k]of pred[p])if(seen[t]&&cl[p]!==cl[t]){
  any[cl[p]].add(cl[t]);
  if(k===0)row[cl[p]].add(cl[t]);
 }
 for(const p of starts)if(seen[p])any[720].add(cl[p]);
 function match(a,root){
  const pu=new Int16Array(721).fill(-1),pv=new Int16Array(720).fill(-1),d=new Int16Array(721);
  const U=[];for(let i=0;i<721;i++)if(i===720?root:is[i])U.push(i);
  let m=0;
  for(;;){
   const e=[];d.fill(-1);
   for(const u of U)if(pu[u]<0){e.push(u);d[u]=0;}
   let found=false;for(let i=0;i<e.length;i++)for(const v of a[e[i]]){
    const x=pv[v];if(x<0)found=true;else if(d[x]<0){d[x]=d[e[i]]+1;e.push(x);}
   }
   if(!found)return m;
   function advance(u){for(const v of a[u]){let x=pv[v];if(x<0||(d[x]===d[u]+1&&advance(x))){pu[u]=v;pv[v]=u;return true;}}d[u]=-1;return false;}
   for(const u of U)if(pu[u]<0&&advance(u))m++;
  }
 }
 const z=match(row,false);if(z<nr-r)return {stage:"row",nr,phases:q.length,z};
 if(mode!=="row"){const zz=match(any,true);if(zz<nr)return {stage:"match",nr,phases:q.length,z,zz};}
 return {stage:"pass",nr,phases:q.length,z,holesBound,mx};
};
const checkCert=(G,M,R,c)=>{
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
const flatten={};const flat=x=>[x.groups,x.db.map(t=>[t.es,t.exit])];
const a=flat(makeCatalogue(D[0],options,true)),b=flat(makeCatalogue(D[0],options,false));
assert.deepEqual(a,b);
assert.deepEqual(a[0].map(g=>g.ids.length),[1,1,1,1,6,11,14,14,14,10,8,3]);
let G,pre;
const admit={"10,28":4476,"4,30":9024,"6,28":9024,"0,30":5930};
for(const mode of ["bit","literal"]){
 const m=new Map(),z=exterior(a,D,admit,650000,mode,(b,p,ci)=>{
  if(!G)G=graph(p,ci);const k=b.key+":"+b.mask.toString(16);m.set(k,(m.get(k)??0)+1);
 });
 assert.equal(z.truncated,false);
 assert.deepEqual(z.counts,{"10,28":160,"4,30":32,"6,28":40,"0,30":16});
 assert.deepEqual(z.levels,[1,43,412,2007,6856,18287,34249,25986,5900,248]);
 if(mode==="bit")pre=[...m].sort();else assert.deepEqual([...m].sort(),pre);
}
const all=(1n<<720n)-1n,i=G.starts[0],j=G.pred[i].find(([j,k])=>k===0&&G.cl[j]!==G.cl[i])[0];
assert.equal(findCert(G,all^((1n<<BigInt(G.cl[i]))|(1n<<BigInt(G.cl[j]))),1).stage,"pass");
const stats={};let first;
for(const [k,n]of pre){
 const [key,hex]=k.split(":"),h=Number(key.split(",")[1]), m=BigInt("0x"+hex),r=2*h-10;
 const c=findCert(G,m,r),v=checkCert(G,m,r,c),a=stats[key]??={placements:0,masks:0,dual:0,reach:0,minMargin:Infinity};
 a.placements+=n;a.masks++;
 if(typeof v==="string")a.reach++;
 else {a.dual++;a.minMargin=Math.min(a.minMargin,v.total-v.threshold);if(!first)first={m,r,c};}
}
assert.ok(first);
assert.throws(()=>checkCert(G,first.m,first.r,{...first.c,dual:Array(720).fill(60)}),/outside weight|bad row dual/);
assert.deepEqual(stats,{"0,30":{"placements":16,"masks":2,"dual":2,"reach":0,"minMargin":70},"10,28":{"placements":160,"masks":9,"dual":8,"reach":1,"minMargin":90},"4,30":{"placements":32,"masks":4,"dual":4,"reach":0,"minMargin":20},"6,28":{"placements":40,"masks":8,"dual":8,"reach":0,"minMargin":2}});
console.log(JSON.stringify({stats,totalPlacements:248,distinctMasks:23}));
