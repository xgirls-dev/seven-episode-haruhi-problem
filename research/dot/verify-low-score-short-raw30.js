"use strict";
const alphabet="1234567";
function perms(s){
  if(!s.length)return [""];
  return [...s].flatMap((c,i)=>perms(s.slice(0,i)+s.slice(i+1)).map(w=>c+w));
}
function canon(s){const p=s.indexOf([...s].sort()[0]);return s.slice(p)+s.slice(0,p);}
const classes=perms(alphabet.slice(1)).map(w=>"1"+w), ids=new Map(classes.map((w,i)=>[w,i])), state=new Map();
for(const [i,w] of classes.entries())for(let j=0;j<7;j++)state.set((w.slice(j)+w.slice(0,j)).slice(0,6),i);
const lines=[];
for(const a of alphabet){
  const s=alphabet.replace(a,"");
  for(const p of perms(s.slice(1))){
    const q=s[0]+p;
    lines.push(Array.from({length:6},(_,i)=>ids.get(canon(q.slice(0,i+1)+a+q.slice(i+1)))));
  }
}
function pattern(w){const a=[...new Set(w)];return [...w].map(c=>a.indexOf(c)).join("");}
function rename(w,map){let t="";for(const x of w)t+=map[x];return t;}
function spell(w, closed){
  const s=closed?w+w.slice(0,5):w,seen=new Set(),covered=new Set(),hubs=[];
  for(let i=0;i<=s.length-6;i++){
    const q=s.slice(i,i+6);if(seen.has(q))return null;seen.add(q);
    if(state.has(q))covered.add(state.get(q));else hubs.push(q);
  }
  if(!closed&&(!state.has(w.slice(0,6))||!state.has(w.slice(-6))))return null;
  return {w,covered,hubs,score:closed?6*covered.size-5*w.length:6*(covered.size-1)-5*(w.length-6)};
}
function parseInputs(data){
  const paths=new Map(),hist={};
  for(const [file,src] of Object.entries(data)){
    if(!file.endsWith(".txt"))continue;
    hist[file]={};
    for(let w of src.split("\n")){
      w=w.replace(/^\ufeff/,"").replace(/\r$/,"");
      if(w.length<6||w.length>864||/[^1-7]/.test(w))continue;
      const first=w.slice(0,6);
      if(!state.has(first)||!state.has(w.slice(-6)))continue;
      const a=[...new Set(first+alphabet)],map={};
      a.forEach((x,i)=>map[x]=alphabet[i]);w=rename(w,map);
      const p=spell(w,false);if(!p)continue;
      hist[file][p.score]=(hist[file][p.score]??0)+1;
      const key=w.length+":"+[...p.covered].sort((a,b)=>a-b).join(",")+":"+[...p.hubs].sort().join(",");
      if(!paths.has(key))paths.set(key,p);
    }
  }
  const cycles=[], byHub=new Map();let lowHist={};
  for(const line of data["short-cycles.jsonl"].trim().split("\n")){
    const row=JSON.parse(line);
    for(const [w,v] of Object.entries(row.cycles)){
      if(v<1||v>3)continue;
      const c=spell(w,true);
      if(!c||c.score!==v||w.length!==row.period)throw Error("invalid short donor");
      let index=cycles.length;cycles.push(c);lowHist[v]=(lowHist[v]??0)+1;
      for(const h of c.hubs){
        const key=v+":"+pattern(h);if(!byHub.has(key))byHub.set(key,[]);
        byHub.get(key).push({h,index});
      }
    }
  }
  return {paths:[...paths.values()],cycles,byHub,hist,lowHist};
}

function rankComplete(n,edges,slots,cap=3000){
 let nodes=0,limited=false;
 function go(n,E,m){
  if(n===1)return m===0?[]:null;
  if(++nodes>cap){limited=true;return null;}
  const slack=5*m-(n-1);
  if(slack<0||slack>1||m<=0)return null;
  const near=Array.from({length:n},()=>[]);
  for(const l of E)for(const x of l.on)near[x].push(l);
  let v=0;
  for(let i=1;i<n;i++)if(near[i].length<near[v].length)v=i;
  for(const l of near[v]){
   const on=new Set(l.on),id=Array(n);let N=0,root=-1;
   for(let i=0;i<n;i++)if(on.has(i)){if(root<0)root=N++;id[i]=root;}else id[i]=N++;
   const allowed=6-(5*(m-1)-(N-1)),next=[];
   if(allowed>6)continue;
   for(const r of E)if(r!==l){
    const a=[...new Set(r.on.map(x=>id[x]))];
    if(a.length>=allowed)next.push({id:r.id,on:a});
   }
   const tail=go(N,next,m-1);
   if(limited)return null;
   if(tail!==null)return [l.id,...tail];
  }
  return null;
 }
 const selected=go(n,edges.filter(x=>x.on.length>=6-(5*slots-(n-1))),slots);
 return {nodes,limited,selected};
}
function t30Ordinary(A,B,K){
 const occupied=new Int16Array(720),rights=new Uint8Array(720);
 for(const c of A)rights[c]=1;
 for(const c of B)rights[c]=K===2?2:1;
 let n=K;
 for(let c=0;c<720;c++)occupied[c]=rights[c]?rights[c]-1:n++;
 const e=K===1?((n-1)%5===0?0:1):0;
 const slots=(n-1+e)/5;
 if(!Number.isInteger(slots))throw Error("rank residue");
 const E=[],present=new Uint8Array(n);
 for(const [id,row] of lines.entries()){
  const on=[...new Set(row.map(c=>occupied[c]))];
  if(on.length<6-e)continue;
  for(const x of on)present[x]=1;
  E.push({id,on});
 }
 return {n,e,slots,available:n===1||present.every(Boolean),E};
}
function controls30(){
 let seed=0xe143988b, tested=0, positive=0;
 const rnd=n=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return (seed>>>5)%n;};
 function connected(n,rows){
  const s=new Set([0]);for(;;){const x=s.size;for(const r of rows)if(r.on.some(i=>s.has(i)))for(const j of r.on)s.add(j);
  if(s.size===n)return true;if(x===s.size)return false;}
 }
 function literal(n,E,m){
  const U=[];function go(i){if(U.length===m)return connected(n,U);
    for(let j=i;j+m-U.length<=E.length;j++){U.push(E[j]);const b=go(j+1);U.pop();if(b)return true;}return false;}
  return go(0);
 }
 for(let z=0;z<750;z++){
  const m=2+rnd(2),e=z%2,n=5*m+1-e,rows=[];
  if(z%3===0)for(let i=1;i<n;i+=5){
   const s=[0,...Array.from({length:Math.min(5,n-i)},(_,j)=>i+j)];
   for(let k=1;s.length<6;k++)if(!s.includes(k))s.push(k);
   rows.push({id:rows.length,on:s});
  }
  for(let i=0,k=3+rnd(15);i<k;i++){
   const X=Array.from({length:n},(_,j)=>j),s=[];
   for(let c=0,l=6-rnd(e+1);c<l;c++)s.push(X.splice(rnd(X.length),1)[0]);
   rows.push({id:rows.length,on:s});
  }
  const want=literal(n,rows,m),got=rankComplete(n,rows,m);
  if(got.limited||want!==(got.selected!==null)||
     got.selected!==null&&(!connected(n,got.selected.map(i=>rows[i]))||new Set(got.selected).size!==m))
     throw Error("literal control mismatch");
  tested++;positive+=want;
 }
 return {tested,positive};
}

function independentTight(n,E,m,limit=10000){
 let nodes=0;
 const next=Array.from({length:n},(_,i)=>i);
 function path(node,F,k){
  if(k===0)return node.every(c=>c===node[0]);
  if(++nodes>limit)throw Error("independent cap");
  const groups=new Set(node),support=new Map([...groups].map(g=>[g,[]]));
  for(const edge of F){
   const roots=edge.on.map(x=>node[x]);
   if(new Set(roots).size!==6)continue;
   for(const r of roots)support.get(r).push([edge,roots]);
  }
  // Prefer the oldest group when degrees tie instead of renumbering/contracting rows.
  const order=[...groups].sort((a,b)=>support.get(a).length-support.get(b).length||a-b);
  for(const [chosen,ends] of support.get(order[0])){
   const set=new Set(ends),trial=node.map(c=>set.has(c)?Math.min(...ends):c);
   if(path(trial,F.filter(e=>e!==chosen),k-1))return true;
  }
  return false;
 }
 return {positive:path(next,E,m),nodes};
}
function scan30(data, limitPaths=Infinity){
 const {paths,cycles}=parseInputs(data), ps=perms(alphabet),projection=new Uint16Array(720*5040);
 const letters=Object.fromEntries([...alphabet].map((x,i)=>[x,i]));
 const specials=cycles.map(d=>({C:[...d.covered],H:d.hubs.map(u=>[...u].map(x=>letters[x]))}));
 for(const [j,w] of ps.entries()){
  const map=Object.fromEntries([...alphabet].map((x,i)=>[x,w[i]]));
  for(const [i,c] of classes.entries()){
   const to=ids.get(canon(rename(c,map)));
   if(to===undefined)throw Error("nonclass action");
   projection[720*j+i]=to;
  }
 }
 const paths30=paths.filter(p=>p.score>=27&&p.score<=29), eligible=paths30.slice(0,limitPaths);
 const inc=Array.from({length:720},()=>[]);
 for(const [i,l] of lines.entries())for(const c of l)inc[c].push(i);
 const stats={expectedPaths:paths30.length,paths:0,normalPairs:0,raw:0,overlapAtLeastTwo:0,
              counts:{repeatHub:{},oneClass:{},twoAnchors:{}}, capped:[],exits:[],directPlacementChecks:0,independent:{tested:0,nodes:0},controls:controls30()};
 for(const s of Object.values(stats.counts))Object.assign(s,{matched:0,mandatory:0,quotients:0,available:0,negative:0,nodes:0});
 for(const p of eligible){
  const score=30-p.score,bit=new Uint8Array(720),pH=new Set(p.hubs);
  for(const c of p.covered)bit[c]=1;
  const hits=lines.map(l=>l.reduce((s,c)=>s+bit[c],0)), B1=[],B2=[];
  for(let c=0;c<720;c++)if(!bit[c]){
   const m=Math.min(...inc[c].map(i=>hits[i]));
   if(m>=2)B1.push(c);if(m>=3)B2.push(c);
  }
  const memo=new Set();stats.paths++;
  for(const [h,d] of cycles.entries()){
   if(d.score!==score)continue;stats.normalPairs++;const {C,H}=specials[h];
   for(let j=0;j<5040;j++){
    const off=720*j;stats.raw++;
    let overlap=0;
    for(const c of C){overlap+=bit[projection[off+c]];if(overlap===2)break;}
    if(overlap>=2){stats.overlapAtLeastTwo++;continue;}
    const img=C.map(c=>projection[off+c]);
    let hub=false;
    if(!overlap){
     const w=ps[j];
     for(const u of H)if(pH.has(u.map(q=>w[q]).join(""))){hub=true;break;}
    }
    const permutation=ps[j], map0=Object.fromEntries([...alphabet].map((a,i)=>[a,permutation[i]]));
    const direct=spell(rename(d.w,map0),true);
    if(!direct||direct.score!==score||direct.covered.size!==img.length||img.some(x=>!direct.covered.has(x))
       || (!overlap&&direct.hubs.some(x=>pH.has(x))!==hub))throw Error("direct placement audit");
    stats.directPlacementChecks++;
    const key=overlap?"oneClass":hub?"repeatHub":"twoAnchors", r=stats.counts[key];
    r.matched++;
    const required=key==="repeatHub"?B2:B1;
    if(required.some(c=>!img.includes(c)))continue;
    r.mandatory++;
    const K=key==="twoAnchors"?2:1,A=[...p.covered],B=img;
    const code=key+":"+(K===1?[...new Set([...A,...B])]:B.slice()).sort((x,y)=>x-y).join(",");
    if(memo.has(code))continue;memo.add(code);r.quotients++;
    const pack=t30Ordinary(A,B,K),length=5040+p.w.length+d.w.length+6*pack.slots;
    if(length!==5904||pack.e!==(key==="repeatHub"?1:0))throw Error("slot mismatch");
    if(!pack.available)continue;r.available++;
    const x=rankComplete(pack.n,pack.E,pack.slots);r.nodes+=x.nodes;
    if(pack.e===0&&!x.limited){
     const y=independentTight(pack.n,pack.E,pack.slots);
     if(y.positive!==(x.selected!==null))throw Error("independent mismatch");
     stats.independent.tested++;stats.independent.nodes+=y.nodes;
    }
    if(x.limited||x.selected!==null){
     const w=ps[j],map=Object.fromEntries([...alphabet].map((a,i)=>[a,w[i]]));
     const item={path:p.w,circle:rename(d.w,map),lines:x.selected,slots:pack.slots,length,case:key};
     (x.limited?stats.capped:stats.exits).push(item);
    }else r.negative++;
   }
  }
 }
 return stats;
}

function materialize(exit){
 const {path,circle,lines:chosen,length}=exit,edges=new Map();
 const list=[];
 for(const a of alphabet){
  const s=alphabet.replace(a,"");for(const p of perms(s.slice(1)))list.push(s[0]+p);
 }
 const add=(w,cycle)=>{
  const n=w.length;if(cycle)w+=w.slice(0,6);
  for(let i=0;i<(cycle?n:n-6);i++){
   const u=w.slice(i,i+6),v=w.slice(i+1,i+7);if(!edges.has(u))edges.set(u,[]);edges.get(u).push(v);
  }
 };
 for(const w of perms(alphabet))add(w,false);
 add(path,false);add(circle,true);for(const i of chosen)add(list[i],true);
 const h=[path.slice(0,6)],out=[];
 while(h.length){const q=h.at(-1),row=edges.get(q);if(row?.length)h.push(row.pop());else out.push(h.pop());}
 out.reverse();if(out.length!==length-5)throw Error("not one Euler walk");
 const w=out[0]+out.slice(1).map(x=>x[5]).join("");
 const hits=new Set();
 for(let i=0;i<=w.length-7;i++){const z=w.slice(i,i+7);if(new Set(z).size===7)hits.add(z);}
 if(w.length!==length||hits.size!==5040)throw Error("bad witness");return w;
}

if(typeof module!=="undefined"){
 module.exports={scan30,parseInputs,materialize};
 if(require.main===module){
  const fs=require("node:fs"),path=require("node:path"),crypto=require("node:crypto");
  const manifest=JSON.parse(fs.readFileSync(path.join(__dirname,"long-cycle-join-inputs.json"),"utf8"));
  const data={};let root=process.argv[2]??path.resolve(__dirname,"../..");
  for(const [k,m] of Object.entries(manifest)){
   if(k==="long-cycles.jsonl")continue;
   const b=fs.readFileSync(path.join(root,m.path));
   const sha=crypto.createHash("sha256").update(b).digest("hex");
   const git=crypto.createHash("sha1").update("blob "+b.length+"\0").update(b).digest("hex");
   if(sha!==m.sha256||git!==m.sha)throw Error("input changed: "+m.path);
   data[k]=b.toString("utf8");
  }
  const r=scan30(data);
  const expected=JSON.parse(fs.readFileSync(path.join(__dirname,"low-score-short-raw30-certificate.json"),"utf8"));
  if(JSON.stringify(r)!==JSON.stringify(expected))throw Error("certificate mismatch");
  for(const w of r.exits)materialize(w);
  console.log(JSON.stringify(r,null,2));
 }
}
