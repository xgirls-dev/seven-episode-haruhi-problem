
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


function checkW97Single(text,opt={}){
 const cap=text.trim().split(/\r?\n/).find(s=>s.startsWith("0:")).split(":")[1].trim().split(/\s+/).map(Number);
 const H=37,N=11,R=122, options=[[0,5],[2,9],[4,13]];
 for(let h=1;h<=H;h+=2){const r=5+2*h-7;if(r>=1&&r<=cap[h])options.push([h,r]);}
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
 const stable=[],rare=[];
 for(const group of cat.groups){
  const mark=5+2*group.h-group.l;
  (mark===0?stable:rare).push(group);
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
 const output={H,N,R,groups:cat.groups.map(g=>[g.h,g.l,g.ids.length]),catalogueCount:geo.length,
               mode:opt.literal?"literal":"bits",byPosition:[],complete:0,truncated:false};
 if(opt.catalogueOnly)return output;
 const used=new Uint8Array(720),hist=Array(N+1).fill(0);let nodes=0,stop=false,walk=[];
 const holes=(h,k)=>h>=0&&h<=4*k&&h%2===0;
 for(let pos=0;pos<N;pos++){
  if(opt.positions&&!opt.positions.includes(pos))continue;
  hist.fill(0);
  let complete=0;const witnesses=[];
  function search(k,h,prior,labelsAt,exit,mask){
   if(stop)return;
   if(++nodes>(opt.limit??20000000)){stop=true;return;}
   hist[k]++;
   if(k===N){if(h!==0)throw Error("bad leaf");complete++;if(witnesses.length<3)witnesses.push(walk.slice());return;}
   const group=k===pos?rare:stable;
   for(const g of group){
    const left=k<pos
      ?rare.some(x=>holes(h-g.h-x.h,N-k-2))
      :holes(h-g.h,N-k-1);
    if(!left)continue;
    for(const i of g.ids){
     const list=k===0?[0]:opt.literal?link[exit]:pair(prior,i).map(q=>compose(labelsAt,q));
     for(const q of list){
      if(opt.literal&&geo[i].a.some(c=>used[Q[q][c]]))continue;
      const dt=project(i,q);
      if(opt.literal){
       if(dt.foot.some(c=>used[c]))throw Error("projection/direct disagreement");
       for(const c of dt.foot)used[c]=1;
       walk.push([i,q]);search(k+1,h-g.h,i,q,dt.exit,0n);walk.pop();
       for(const c of dt.foot)used[c]=0;
      }else{
       if(mask&dt.mask)continue;
       walk.push([i,q]);search(k+1,h-g.h,i,q,dt.exit,mask|dt.mask);walk.pop();
      }
      if(stop)return;
     }
    }
   }
  }
  search(0,H,-1,0,0,0n);
  output.byPosition.push({pos,depth:hist.slice(),complete,partial:stop,witnesses});
  output.complete+=complete;
  if(opt.progress)opt.progress({pos,nodes,complete,partial:stop});
  if(stop){output.truncated=true;break;}
 }
 output.nodes=nodes;
 return output;
}

if(typeof module!=="undefined"){
 module.exports={checkW97Single};
 if(require.main===module){
  const fs=require("node:fs"),crypto=require("node:crypto"),path=require("node:path");
  const source=fs.readFileSync(process.argv[2]),sha=crypto.createHash("sha1").update("blob "+source.length).update(Buffer.from([0])).update(source).digest("hex");
  if(sha!=="7a586e78788179679737c6ffa961eb1e7fb00abb")throw Error("cap table mismatch");
  const expected=JSON.parse(fs.readFileSync(path.join(__dirname,"residual17-w97-single-mark.json"),"utf8"));
  for(const literal of [false,true]){
   const got=checkW97Single(source.toString("utf8"),{literal,limit:25000000});
   if(JSON.stringify(got)!==JSON.stringify(expected[literal?"literal":"bits"]))throw Error("certificate mismatch");
  }
  console.log(JSON.stringify({nodes:expected.bits.nodes,complete:expected.bits.complete}));
 }
}
