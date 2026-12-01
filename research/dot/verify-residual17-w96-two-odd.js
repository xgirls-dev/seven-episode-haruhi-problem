
"use strict";
const ABC="0123456";
const targets={
 98:{H:32,L:122,N:12,capSum:124,shapes:17,ch:56,prefixes:201042,lastDepth:10},
 99:{H:33,L:123,N:12,capSum:124,shapes:18,ch:79,prefixes:355385,lastDepth:9}
};
const cls=p=>{const x=p.indexOf("0");return p.slice(x)+p.slice(0,x);};
const tau=p=>p.slice(1,-1)+p[0]+p.at(-1),inverse=p=>p.at(-1)+p.slice(0,-1);
const rename=(e,p)=>[...e].map(c=>p[+c]).join("");
function permutations(p,t,cb){if(!t){cb(p);return;}for(let j=0;j<t.length;j++)permutations(p+t[j],t.slice(0,j)+t.slice(j+1),cb);}
function weight(a,b){for(let j=1;j<=7;j++)if(a.slice(j)===b.slice(0,7-j))return j;}
function successors(a,w){const out=[];permutations(a.slice(w),a.slice(0,w),p=>{if(weight(a,p)!==w)throw Error("bad seam");out.push(p);});return out;}

function shapeOptions(cap,{H,L,N,capSum,shapes}){
 const d=Array.from({length:N+1},()=>Array(H+1).fill(-Infinity));d[0][0]=0;
 for(let k=1;k<=N;k++)for(let h=0;h<=H;h++)for(let b=0;b<=h;b++)d[k][h]=Math.max(d[k][h],d[k-1][h-b]+cap[b]);
 if(d[N][H]!==capSum)throw Error("wrong cap");
 const opts=[];
 for(let h=0;h<=H;h++)for(let l=cap[h];l>=Math.max(1,L-d[N-1][H-h]);l--)opts.push([h,l]);
 if(opts.length!==shapes)throw Error("wrong shape family");
 return opts;
}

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


function solveW96Quota(text,quota,opt={}){
 const cap=text.trim().split(/\r?\n/).find(s=>s.startsWith("0:")).split(":")[1].trim().split(/\s+/).map(Number);
 const H=36,N=11,R=121, options=[[0,5],[2,9],[4,13]];
 const typed=Object.entries(quota).map(([name,n])=>({name,n,p:Number(name[0]==="o"),d:Number(name.slice(1))}));
 if(typed.some(x=>!/^([eo])[1-6]$/.test(x.name)||!Number.isInteger(x.n)||x.n<1)||typed.reduce((s,x)=>s+x.n*x.d,0)!==6||
    typed.reduce((s,x)=>s+x.n*x.p,0)%2)throw Error("invalid quota");
 for(const {p,d} of typed)for(let h=p;h<=H;h+=2){const r=5+2*h-d;if(r>=1&&r<=cap[h])options.push([h,r]);}
 const cat=makeCatalogue(cap,options,true),control=makeCatalogue(cap,options,false);
 const basic=c=>c.db.map(t=>[t.exit,t.es]);
 if(JSON.stringify(basic(cat))!==JSON.stringify(basic(control))||JSON.stringify(cat.groups)!==JSON.stringify(control.groups))throw Error("catalogue mismatch");
 const geo=[],literal=new Map(), perms=[],pidx=new Map(),classes=[],cidx=new Map();
 permutations("",ABC,x=>{pidx.set(x,perms.length);perms.push(x);});
 permutations("0","123456",x=>{cidx.set(x,classes.length);classes.push(x);});
 const link=perms.map(p=>successors(p,4).map(x=>pidx.get(x)));
 const Q=perms.map(p=>Uint16Array.from(classes,q=>cidx.get(cls(rename(q,p)))));
 const labelMemo=new Uint16Array(5040*5040);
 const compose=(p,q)=>{const i=p*5040+q;if(!labelMemo[i])labelMemo[i]=1+pidx.get(rename(perms[q],perms[p]));return labelMemo[i]-1;};
 const bits=classes.map((_,i)=>1n<<BigInt(i));
 for(const [i,t] of cat.db.entries()){
  const a=t.es.map(x=>cidx.get(cls(x))),ex=pidx.get(t.exit),mask=a.reduce((b,c)=>b|bits[c],0n);
  geo.push({a,ex,mask});
 }
 const stable=[],by=new Map();
 for(const group of cat.groups){
  const mark=5+2*group.h-group.l;
  if(mark===0)stable.push(group);
  else{
   const key=(group.h%2?"o":"e")+mark;
   if(!by.has(key))by.set(key,[]);
   by.get(key).push(group);
  }
 }
 if(stable.length!==3||stable.some(g=>g.ids.length!==1))throw Error("saturation shape");
 const pairCache=new Map(),mapped=new Map();
 function pair(a,b){
  const key=a*geo.length+b;
  if(pairCache.has(key))return pairCache.get(key);
  const p=geo[a],q=geo[b],out=[];
  rel:for(const t of link[p.ex]){
   const map=Q[t];for(const c of q.a)if(bits[map[c]]&p.mask)continue rel;
   out.push(t);
  }
  pairCache.set(key,out);return out;
 }
 function project(i,a){
  const key=i*5040+a;
  if(mapped.has(key))return mapped.get(key);
  const b=geo[i],map=Q[a];
  const foot=opt.literal?Uint16Array.from(cat.db[i].es,x=>cidx.get(cls(rename(x,perms[a])))):Uint16Array.from(b.a,c=>map[c]);
  const mask=opt.literal?0n:foot.reduce((u,c)=>u|bits[c],0n);
  const exit=opt.literal?pidx.get(rename(cat.db[i].exit,perms[a])):compose(a,b.ex);
  const data={foot,mask,exit};if(mapped.size>=65000)mapped.clear();mapped.set(key,data);return data;
 }

 const nType=typed.length,radix=[],remain=typed.map(x=>x.n);
 let product=1;for(const t of typed){radix.push(product);product*=t.n+1;}
 let code=remain.reduce((s,v,i)=>s+v*radix[i],0),zero=N-remain.reduce((a,b)=>a+b,0);
 const lists=typed.map(t=>by.get(t.name)??[]),clip=(1n<<37n)-1n,memo=new Map();
 const possible=(remaining,zeros)=>{
  if(zeros<0)return 0n;
  const key=remaining*(N+1)+zeros;if(memo.has(key))return memo.get(key);
  let value=0n;
  if(!remaining&&!zeros)value=1n;
  else if(zeros){
   const v=possible(remaining,zeros-1);
   for(const g of stable)value|=v<<BigInt(g.h);
  }else for(let i=0;i<nType;i++){
   if(Math.floor(remaining/radix[i])%(typed[i].n+1)===0)continue;
   const v=possible(remaining-radix[i],0);
   for(const g of lists[i])value|=v<<BigInt(g.h);break;
  }
  value&=clip;memo.set(key,value);return value;
 };

 if(opt.literal){
  // Literal set convolution independently checks every mixed-radix resource cell.
  for(let rem=0;rem<product;rem++)for(let z=0;z<=N;z++){
   let sums=new Set([0]);
   const add=options=>{
    const fresh=new Set();
    for(const h of sums)for(const g of options)if(h+g.h<=H)fresh.add(h+g.h);
    sums=fresh;
   };
   for(let t=0;t<nType;t++)for(let j=0;j<Math.floor(rem/radix[t])%(typed[t].n+1);j++)add(lists[t]);
   for(let j=0;j<z;j++)add(stable);
   let mask=0n;for(const h of sums)mask|=1n<<BigInt(h);
   if(mask!==possible(rem,z))throw Error("typed hole-table disagreement");
  }
 }
 const depth=Array(N+1).fill(0),depthAfterAll=Array(N+1).fill(0),used=new Uint8Array(720),walk=[],samples=[];
 let tested=0,complete=0,truncated=false;
 function search(k,h,rem,zeros,prev,action,exit,mask){
  if(truncated)return;
  if(++tested>(opt.limit??20000000)){truncated=true;return;}
  depth[k]++;if(!rem)depthAfterAll[k]++;
  if(k===N){
   if(h||rem||zeros)throw Error("nonzero leaf");
   complete++;if(samples.length<5)samples.push(walk.slice());return;
  }
  for(let t=-1;t<nType;t++){
   if(t===-1?!zeros:!remain[t])continue;
   const more=rem-(t<0?0:radix[t]),z=zeros-(t<0?1:0),v=possible(more,z);
   const select=t<0?stable:lists[t];
   if(t>=0)remain[t]--;
   for(const g of select){
    const hh=h-g.h;if(hh<0||!(v&(1n<<BigInt(hh))))continue;
    for(const i of g.ids){
     const seams=k===0?[0]:opt.literal?link[exit]:pair(prev,i).map(q=>compose(action,q));
     for(const q of seams){
      if(opt.literal&&geo[i].a.some(c=>used[Q[q][c]]))continue;
      const state=project(i,q);
      if(opt.literal){
       if(state.foot.some(x=>used[x]))throw Error("literal disjointness mismatch");
       for(const c of state.foot)used[c]=1;
       walk.push([i,q]);search(k+1,hh,more,z,i,q,state.exit,0n);walk.pop();
       for(const c of state.foot)used[c]=0;
      }else{
       if(mask&state.mask)continue;
       walk.push([i,q]);search(k+1,hh,more,z,i,q,state.exit,mask|state.mask);walk.pop();
      }
      if(truncated)break;
     }
     if(truncated)break;
    }
    if(truncated)break;
   }
   if(t>=0)remain[t]++;
   if(truncated)return;
  }
 }
 if(possible(code,zero)&(1n<<BigInt(H)))search(0,H,code,zero,-1,0,0,0n);
 return {quota,H,R,N,normalized:cat.db.length,groups:cat.groups.map(g=>[g.h,g.l,g.ids.length]),
         tested,depth,depthAfterAll,complete,truncated,samples};
}

function validateTwoOddQuotas(data,text){
 const cap=text.trim().split(/\r?\n/).find(s=>s.startsWith("0:")).split(":")[1].trim().split(/\s+/).map(Number);
 if(cap.length<37||cap.slice(0,37).some((r,h)=>r>5+2*h-2*(h%2)))throw Error("bad local cap bound");
 const counts=new Set(),key=q=>Object.keys(q).sort().map(x=>x+":"+q[x]).join(",");
 for(let a=2;a<=6;a++)for(let b=a;a+b<=6;b++){
  const q={};q["o"+a]=1;q["o"+b]=(q["o"+b]??0)+1;
  function parts(n,max){
   if(!n){counts.add(key(q));return;}
   for(let j=1;j<=Math.min(max,n);j++){
    const t="e"+j;q[t]=(q[t]??0)+1;parts(n-j,j);if(--q[t]===0)delete q[t];
   }
  }
  parts(6-a-b,6);
 }
 if(counts.size!==5||new Set(data.map(x=>key(x.quota))).size!==5||data.some(x=>!counts.has(key(x.quota))))
  throw Error("quota coverage");
}
if(typeof module!=="undefined"){
 module.exports={solveW96Quota,validateTwoOddQuotas};
 if(require.main===module){
  const fs=require("node:fs"),crypto=require("node:crypto"),path=require("node:path");
  const blob=fs.readFileSync(process.argv[2]);
  const sha=crypto.createHash("sha1").update("blob "+blob.length).update(Buffer.from([0])).update(blob).digest("hex");
  if(sha!=="7a586e78788179679737c6ffa961eb1e7fb00abb")throw Error("pinned capD hash mismatch");
  const cap=blob.toString("utf8"),cert=JSON.parse(fs.readFileSync(path.join(__dirname,"residual17-w96-two-odd.json"),"utf8"));
  validateTwoOddQuotas(cert,cap);
  const index=process.argv[3]===undefined?-1:Number(process.argv[3]);
  if(!Number.isInteger(index)||index<-1||index>=cert.length)throw Error("unknown quota index");
  for(const [i,expected] of cert.entries()){
   if(index>=0&&index!==i)continue;
   for(const literal of [false,true]){
    const q=solveW96Quota(cap,expected.quota,{literal,limit:8000000});
    if(q.truncated||q.complete||JSON.stringify(q)!==JSON.stringify(expected))throw Error("certificate mismatch");
   }
   console.log(JSON.stringify({quota:expected.quota,tested:expected.tested}));
  }
 }
}
