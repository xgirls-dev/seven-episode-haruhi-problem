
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


function solveW97Dual(text,overlay,quota,opt={}){
 const cap=text.trim().split(/\r?\n/).find(s=>s.startsWith("0:")).split(":")[1].trim().split(/\s+/).map(Number);
 const H=37,N=11,R=122, options=[[0,5],[2,9],[4,13]];
 if(opt.endsMaxH!==undefined||opt.chains!==undefined)throw Error('dual limits fixed');
 const typed=Object.entries(quota).map(([name,n])=>({name,n,p:Number(name[0]==="o"),d:Number(name.slice(1))}));
 if(typed.some(x=>!/^([eo])[1-7]$/.test(x.name)||!Number.isInteger(x.n)||x.n<1)||typed.reduce((s,x)=>s+x.n*x.d,0)!==7||
    typed.reduce((s,x)=>s+x.n*x.p,0)%2!==1)throw Error("invalid quota");
 for(const {p,d} of typed)for(let h=p;h<=H;h+=2){const r=5+2*h-d;if(r>=1&&r<=cap[h])options.push([h,r]);}
 let cat=makeCatalogue(cap,options,true);const control=makeCatalogue(cap,options,false);
 const basic=c=>c.db.map(t=>[t.exit,t.es]);
 if(JSON.stringify(basic(cat))!==JSON.stringify(basic(control))||JSON.stringify(cat.groups)!==JSON.stringify(control.groups))throw Error("catalogue mismatch");
 const filtered={db:[],groups:[]},rawCatalogueCount=cat.db.length;
 for(const g of cat.groups){
  const kept=[];
  for(const id of g.ids){
   const t=cat.db[id],lens=[1];
   for(let j=1;j<t.es.length;j++)if(tau(t.es[j-1])===t.es[j])lens[lens.length-1]++;
   else lens.push(1);
   if(lens.length!==g.l)throw Error("row accounting");
   if(lens.length>1&&lens.includes(5))continue;
   kept.push(filtered.db.length);filtered.db.push(t);
  }
  if(kept.length)filtered.groups.push({h:g.h,l:g.l,ids:kept});
 }
 cat=filtered;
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
  let u=1,v=1;while(u<t.es.length&&tau(t.es[u-1])===t.es[u])u++;
  while(v<t.es.length&&tau(t.es[t.es.length-v-1])===t.es[t.es.length-v])v++;
  geo.push({a,ex,mask,single:u===t.es.length,firstHole:6-u,lastHole:6-v});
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
 const lists=typed.map(t=>by.get(t.name)??[]),clip=(1n<<38n)-1n,memo=new Map();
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

 const permitted=new Set([""]),orientedNeeds=new Map(),orientedCache=new Map(),auditWords=[];
 if(opt.orientedSuffix&&opt.reflection!=="resource")throw Error("suffix refinement requires resource reflection");
 if(opt.reflection){
  const left=typed.map(x=>x.n),markOrder=[],need=left.reduce((a,b)=>a+b,0);
  const resources=opt.reflection==="resource";
  function canonical(a){
   for(let i=0;i<a.length;i++){const j=a.length-1-i;if(a[i]!==a[j])return a[i]<a[j];}
   return true;
  }
  function orders(markHoles=0){
   if(markOrder.length===need){
    if(resources&&(markHoles>H||H-markHoles>4*zero||(H-markHoles)%2))return;
    if(canonical(markOrder)){
     if(opt.auditSuffix)auditWords.push(markOrder.slice());
     let future=markHoles;
     for(let k=0;k<=markOrder.length;k++){
      const key=markOrder.slice(0,k).join(",");
      permitted.add(key);
      if(opt.orientedSuffix)orientedNeeds.set(key,(orientedNeeds.get(key)??0n)|(1n<<BigInt(future)));
      if(k<markOrder.length)future-=markOrder[k]%64;
     }
    }
    return;
   }
   for(let i=0;i<nType;i++)if(left[i]){
    left[i]--;
    for(const g of resources?lists[i]:[{h:0}]){
     const hs=markHoles+g.h;if(resources&&hs>H)continue;
     markOrder.push(resources?64*i+g.h:i);orders(hs);markOrder.pop();
    }
    left[i]++;
   }
  }
  orders();
 }
 if(opt.auditSuffix){
  if(!opt.orientedSuffix||auditWords.length>5000)throw Error("unsupported suffix audit");
  for(const [prefix,m] of orientedNeeds){
   const key=prefix===""?[]:prefix.split(",").map(Number),out=new Set();
   for(const row of auditWords)if(key.every((x,i)=>x===row[i]))out.add(row.slice(key.length).reduce((a,x)=>a+x%64,0));
   let seen=0n;for(const x of out)seen|=1n<<BigInt(x);
   if(seen!==m)throw Error("oriented suffix audit mismatch");
  }
 }
 if(opt.firstMark!==undefined&&(!Number.isInteger(opt.firstMark)||opt.reflection!=="resource"))throw Error("invalid mark shard");
 const grouped=opt.firstMarks===undefined?null:new Set(opt.firstMarks);
 if(grouped&&(opt.reflection!=="resource"||!Array.isArray(opt.firstMarks)||!grouped.size||
   grouped.size!==opt.firstMarks.length||opt.firstMark!==undefined||
   [...grouped].some(t=>!Number.isInteger(t)||!permitted.has(String(t)))))throw Error("invalid first-resource shard group");
 if(opt.listShards){
  if(opt.reflection!=="resource")throw Error("mark shard inventory requires resource orientation");
  return {quota,firstTokens:[...permitted].filter(x=>x!==""&&!x.includes(",")).map(Number).sort((a,b)=>a-b),keyOrder:typed.map(x=>x.name)};
 }
 function suffixAllowed(prefix,z){
  const key=z+":"+prefix;
  if(!orientedCache.has(key)){
   let sums=0n,remaining=orientedNeeds.get(prefix)??0n;
   for(let h=0;h<=4*z;h+=2)sums|=remaining<<BigInt(h);
   orientedCache.set(key,sums&clip);
  }
  return orientedCache.get(key);
 }

 const valueCap=new Map(text.trim().split(/\r?\n/).map(line=>{
  const [s,r]=line.split(":"),l=Number(s);
  return [l,r.trim().split(/\s+/).map((x,h)=>{
   const old=Number(x)-h-5*l,v=overlay.combined[l]?.[h]??old;
   if(v>old)throw Error("invalid value cap");
   return v;
  })];
 }));
 const depth=Array(N+1).fill(0),used=new Uint8Array(720),walk=[];
 const sizes=[10,11],limits=[3,0],followSpan=[1,0];
 const results=sizes.map(size=>({size,retainedWeight:37+6*(size-1),rows:5*size+67,
  depth:Array(size+1).fill(0),depthAfterAll:Array(size+1).fill(0),complete:0,samples:[]}));
 let tested=0,truncated=false;
 function search(k,h,rem,zeros,prev,action,exit,mask,order,targets){
  if(!targets||truncated)return;
  if(++tested>(opt.limit??20000000)){truncated=true;return;}
  if(opt.onProgress&&tested%1000000===0)opt.onProgress({tested,depth:depth.slice(),targetCounts:results.map(x=>x.complete)});
  depth[k]++;
  for(let b=0;b<2;b++)if(targets&(1<<b)){
   const row=results[b],size=sizes[b];
   row.depth[k]++;if(!rem)row.depthAfterAll[k]++;
   if(k===size){
    if(h||rem||zeros!==followSpan[b])throw Error("nonzero target leaf");
    row.complete++;if(row.samples.length<5)row.samples.push(walk.slice());
    targets^=1<<b;
   }
  }
  if(!targets)return;
  for(let t=-1;t<nType;t++){
   if(t===-1?!zeros:!remain[t])continue;
   const more=rem-(t<0?0:radix[t]),z=zeros-(t<0?1:0);
   const select=t<0?stable:lists[t];
   if(t>=0)remain[t]--;
   const dRem=typed.reduce((q,x,i)=>q+x.d*remain[i],0);
   for(const g of select){
    const token=t<0?0:opt.reflection==="resource"?64*t+g.h:t;
    if(t>=0&&order===""&&((opt.firstMark!==undefined&&opt.firstMark!==token)||(grouped&&!grouped.has(token))))continue;
    const nextOrder=t<0?order:order?order+','+token:String(token);
    if(opt.reflection&&!permitted.has(nextOrder))continue;
    const hh=h-g.h;if(hh<0)continue;
    const targetBit=1n<<BigInt(hh);
    let arith=0;
    for(let b=0;b<2;b++)if(targets&(1<<b)){
     const r=z-followSpan[b];
     if(r<0||!(possible(more,r)&targetBit))continue;
     if(opt.orientedSuffix&&!(suffixAllowed(nextOrder,r)&targetBit))continue;
     const s=sizes[b]-k-2,c=s>=0?valueCap.get(s)?.[hh]:undefined;
     if(opt.capSuffix&&c!==undefined&&5+hh-dRem>c)continue;
     arith|=1<<b;
    }
    if(!arith)continue;
    for(const i of g.ids){
     const G=geo[i];
     let flags=arith;
     if(!G.single)for(let b=0;b<2;b++)if((flags&(1<<b))&&
        ((k===0&&G.firstHole>limits[b])||(k===sizes[b]-1&&G.lastHole>limits[b])))flags^=1<<b;
     if(!flags)continue;
     const seams=k===0?[0]:opt.literal?link[exit]:pair(prev,i).map(q=>compose(action,q));
     for(const q of seams){
      if(opt.literal){
       const p=Q[q],a=G.a;let overlap=false;
       for(let j=0;j<a.length;j++)if(used[p[a[j]]]){overlap=true;break;}
       if(overlap)continue;
      }
      const state=project(i,q);
      if(opt.literal){
       if(state.foot.some(x=>used[x]))throw Error("literal disjointness mismatch");
       for(const c of state.foot)used[c]=1;
       walk.push([i,q]);search(k+1,hh,more,z,i,q,state.exit,0n,nextOrder,flags);walk.pop();
       for(const c of state.foot)used[c]=0;
      }else{
       if(mask&state.mask)continue;
       walk.push([i,q]);search(k+1,hh,more,z,i,q,state.exit,mask|state.mask,nextOrder,flags);walk.pop();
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
 let active=0;
 for(let b=0;b<2;b++)if(possible(code,zero-followSpan[b])&(1n<<BigInt(H)))active|=1<<b;
 search(0,H,code,zero,-1,0,0,0n,'',active);
 return {quota,H,rawCatalogueCount,normalized:cat.db.length,groups:cat.groups.map(g=>[g.h,g.l,g.ids.length]),
         tested,truncated,depth,results};
}

function solveW91ThreeOddControl(text,quota,opt={}){
 const cap=text.trim().split(/\r?\n/).find(s=>s.startsWith("0:")).split(":")[1].trim().split(/\s+/).map(Number);
 const H=37,N=10,R=117, options=[[0,5],[2,9],[4,13]];
 const typed=Object.entries(quota).map(([name,n])=>({name,n,p:Number(name[0]==="o"),d:Number(name.slice(1))}));
 if(typed.some(x=>!/^([eo])[1-7]$/.test(x.name)||!Number.isInteger(x.n)||x.n<1)||typed.reduce((s,x)=>s+x.n*x.d,0)!==7||
    typed.reduce((s,x)=>s+x.n*x.p,0)!==3)throw Error("invalid quota");
 for(const {p,d} of typed)for(let h=p;h<=H;h+=2){const r=5+2*h-d;if(r>=1&&r<=cap[h])options.push([h,r]);}
 let cat=makeCatalogue(cap,options,true);const control=makeCatalogue(cap,options,false);
 const basic=c=>c.db.map(t=>[t.exit,t.es]);
 if(JSON.stringify(basic(cat))!==JSON.stringify(basic(control))||JSON.stringify(cat.groups)!==JSON.stringify(control.groups))throw Error("catalogue mismatch");
 const filtered={db:[],groups:[]},rawCatalogueCount=cat.db.length;
 for(const g of cat.groups){
  const kept=[];
  for(const id of g.ids){
   const t=cat.db[id],lens=[1];
   for(let j=1;j<t.es.length;j++)if(tau(t.es[j-1])===t.es[j])lens[lens.length-1]++;
   else lens.push(1);
   if(lens.length!==g.l)throw Error("row accounting");
   if(lens.length>1&&lens.includes(5))continue;
   kept.push(filtered.db.length);filtered.db.push(t);
  }
  if(kept.length)filtered.groups.push({h:g.h,l:g.l,ids:kept});
 }
 cat=filtered;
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
 const lists=typed.map(t=>by.get(t.name)??[]),clip=(1n<<38n)-1n,memo=new Map();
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

 const permitted=new Set([""]),orientedNeeds=new Map(),orientedCache=new Map(),auditWords=[];
 if(opt.orientedSuffix&&opt.reflection!=="resource")throw Error("suffix refinement requires resource reflection");
 if(opt.reflection){
  const left=typed.map(x=>x.n),markOrder=[],need=left.reduce((a,b)=>a+b,0);
  const resources=opt.reflection==="resource";
  function canonical(a){
   for(let i=0;i<a.length;i++){const j=a.length-1-i;if(a[i]!==a[j])return a[i]<a[j];}
   return true;
  }
  function orders(markHoles=0){
   if(markOrder.length===need){
    if(resources&&(markHoles>H||H-markHoles>4*zero||(H-markHoles)%2))return;
    if(canonical(markOrder)){
     if(opt.auditSuffix)auditWords.push(markOrder.slice());
     let future=markHoles;
     for(let k=0;k<=markOrder.length;k++){
      const key=markOrder.slice(0,k).join(",");
      permitted.add(key);
      if(opt.orientedSuffix)orientedNeeds.set(key,(orientedNeeds.get(key)??0n)|(1n<<BigInt(future)));
      if(k<markOrder.length)future-=markOrder[k]%64;
     }
    }
    return;
   }
   for(let i=0;i<nType;i++)if(left[i]){
    left[i]--;
    for(const g of resources?lists[i]:[{h:0}]){
     const hs=markHoles+g.h;if(resources&&hs>H)continue;
     markOrder.push(resources?64*i+g.h:i);orders(hs);markOrder.pop();
    }
    left[i]++;
   }
  }
  orders();
 }
 if(opt.auditSuffix){
  if(!opt.orientedSuffix||auditWords.length>5000)throw Error("unsupported suffix audit");
  for(const [prefix,m] of orientedNeeds){
   const key=prefix===""?[]:prefix.split(",").map(Number),out=new Set();
   for(const row of auditWords)if(key.every((x,i)=>x===row[i]))out.add(row.slice(key.length).reduce((a,x)=>a+x%64,0));
   let seen=0n;for(const x of out)seen|=1n<<BigInt(x);
   if(seen!==m)throw Error("oriented suffix audit mismatch");
  }
 }
 if(opt.firstMark!==undefined&&(!Number.isInteger(opt.firstMark)||opt.reflection!=="resource"))throw Error("invalid mark shard");
 if(opt.listShards){
  if(opt.reflection!=="resource")throw Error("mark shard inventory requires resource orientation");
  return {quota,firstTokens:[...permitted].filter(x=>x!==""&&!x.includes(",")).map(Number).sort((a,b)=>a-b),keyOrder:typed.map(x=>x.name)};
 }
 function suffixAllowed(prefix,z){
  const key=z+":"+prefix;
  if(!orientedCache.has(key)){
   let sums=0n,remaining=orientedNeeds.get(prefix)??0n;
   for(let h=0;h<=4*z;h+=2)sums|=remaining<<BigInt(h);
   orientedCache.set(key,sums&clip);
  }
  return orientedCache.get(key);
 }
 const palindrome=Array(N+1).fill(0);
 const depth=Array(N+1).fill(0),depthAfterAll=Array(N+1).fill(0),used=new Uint8Array(720),walk=[],samples=[];
 let tested=0,complete=0,truncated=false;
 function search(k,h,rem,zeros,prev,action,exit,mask,order){
  if(truncated)return;
  if(++tested>(opt.limit??20000000)){truncated=true;return;}
  depth[k]++;if(!rem){depthAfterAll[k]++;if(opt.recordMarks){const bits=order.split(',');if(bits.every((z,i)=>z===bits[bits.length-i-1]))palindrome[k]++;}}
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
    const token=t<0?0:(opt.reflection==="resource"||opt.recordMarks)?64*t+g.h:t;
    if(t>=0&&order===""&&opt.firstMark!==undefined&&opt.firstMark!==token)continue;
    const nextOrder=t<0?order:order?order+','+token:String(token);
    if(opt.reflection&&!permitted.has(nextOrder))continue;
    const hh=h-g.h;if(hh<0||!(v&(1n<<BigInt(hh))))continue;
    if(opt.orientedSuffix&&!(suffixAllowed(nextOrder,z)&(1n<<BigInt(hh))))continue;
    for(const i of g.ids){
     const seams=k===0?[0]:opt.literal?link[exit]:pair(prev,i).map(q=>compose(action,q));
     for(const q of seams){
      if(opt.literal){
       const p=Q[q],a=geo[i].a;
       let overlap=false;
       for(let j=0;j<a.length;j++)if(used[p[a[j]]]){overlap=true;break;}
       if(overlap)continue;
      }
      const state=project(i,q);
      if(opt.literal){
       if(state.foot.some(x=>used[x]))throw Error("literal disjointness mismatch");
       for(const c of state.foot)used[c]=1;
       walk.push([i,q]);search(k+1,hh,more,z,i,q,state.exit,0n,nextOrder);walk.pop();
       for(const c of state.foot)used[c]=0;
      }else{
       if(mask&state.mask)continue;
       walk.push([i,q]);search(k+1,hh,more,z,i,q,state.exit,mask|state.mask,nextOrder);walk.pop();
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
 if(possible(code,zero)&(1n<<BigInt(H)))search(0,H,code,zero,-1,0,0,0n,'');
 return {quota,H,R,N,rawCatalogueCount,normalized:cat.db.length,groups:cat.groups.map(g=>[g.h,g.l,g.ids.length]),
         tested,depth,depthAfterAll,complete,truncated,samples,...(opt.recordMarks?{palindrome}:{})};
}

if(typeof module!=="undefined"){
 module.exports={solveW97Dual,solveW91ThreeOddControl};
 if(require.main===module){
  const fs=require("node:fs"),path=require("node:path"),crypto=require("node:crypto");
  const load=n=>JSON.parse(fs.readFileSync(path.join(__dirname,n+".json"),"utf8"));
  const raw=fs.readFileSync(process.argv[2]),oRaw=fs.readFileSync(path.join(__dirname,"defect17-sequence-cap-overlay.json"));
  const sha=b=>crypto.createHash("sha1").update("blob "+b.length).update(Buffer.from([0])).update(b).digest("hex");
  if(sha(raw)!=="7a586e78788179679737c6ffa961eb1e7fb00abb"||sha(oRaw)!=="5f762859d927b38abf37bce60ad3496db5334872")
   throw Error("pinned cap inputs differ");
  const d=raw.toString("utf8"),o=JSON.parse(oRaw.toString("utf8")),cert=load("residual17-w97-o2311"),
    a=load("residual17-w97-three-odd")[1],ref={o2:2,o3:1},options={reflection:"resource",orientedSuffix:true,limit:12000000};
  const same=(x,y)=>JSON.stringify(x)===JSON.stringify(y);
  const short=solveW91ThreeOddControl(d,ref,options),p=solveW97Dual(d,o,ref,options),q=solveW97Dual(d,o,ref,{...options,capSuffix:true});
  if(!same({plain:p,capped:q,shorter:short},cert.control)||[short,p,q].some(x=>x.truncated)||
      !same(p.results[0].depth,short.depth)||!same(p.results[1].depth,a.depth)||
      !same(p.results[0].depthAfterAll,short.depthAfterAll)||!same(p.results[1].depthAfterAll,a.depthAfterAll)||
      q.results.some((r,i)=>r.complete!==p.results[i].complete||r.depth.some((n,k)=>n>p.results[i].depth[k])))
   throw Error("direct target or suffix control mismatch");
  for(const literal of [false,true]){
   const r=solveW97Dual(d,o,{o2:1,e3:1,e1:2},{...options,capSuffix:true,literal});
   if(r.truncated||r.results.some(x=>x.complete)||!same(r,cert.scope))throw Error("certificate mismatch");
  }
  console.log(JSON.stringify({quota:cert.scope.quota,visits:cert.scope.tested}));
 }
}
