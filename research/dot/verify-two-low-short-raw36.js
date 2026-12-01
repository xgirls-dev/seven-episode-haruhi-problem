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
  if(slack<0||slack>2||m<=0)return null;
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

function scanLegacyP30(data, begin=0,end=6415, limits={}){
 const {paths,cycles}=parseInputs(data), R=paths.filter(p=>p.score===30);
 if(R.length!==6415||!Number.isInteger(begin)||!Number.isInteger(end)||begin<0||end>R.length||begin>end)throw Error("wrong input");
 const actions=perms(alphabet), maps=actions.map(w=>Object.fromEntries([...alphabet].map((x,i)=>[x,w[i]])));
 const projection=new Uint16Array(5040*720);
 for(const [i,map] of maps.entries())for(const [j,c] of classes.entries())projection[720*i+j]=ids.get(canon(rename(c,map)));
 const donor=cycles.filter(c=>c.score>=2).map(c=>({...c,C:[...c.covered]}));
 const inc=Array.from({length:720},()=>[]);
 for(const [i,l] of lines.entries())for(const c of l)inc[c].push(i);
 const result={begin,end,expected:6415,paths:0,trial:[0,0,0,0],kept:{},pathControls:{},opts:{},
               byRaw:{35:{},36:{}},hits:[],unresolved:[]};
 for(const t of Object.values(result.byRaw))
   Object.assign(t,{pairTrials:0,overlapOK:0,anchorOK:0,mandatory:0,quotient:0,available:0,negative:0,nodes:0});
 const setmeet=(a,b)=>{for(const x of a)if(b.has(x))return true;return false;};
 let cappedPaths=0;
 for(let k=begin;k<end;k++){
  const p=R[k],pA=p.covered,pH=new Set(p.hubs),PB=new Uint8Array(720);
  for(const c of pA)PB[c]=1;
  const B=[[],[],[],[]];
  for(const d of donor){
   const limit=d.score===3?2:1;
   for(let j=0;j<5040;j++){
    result.trial[d.score]++;
    let r=0,off=720*j;
    for(const c of d.C){r+=PB[projection[off+c]];if(r>limit)break;}
    if(r>limit)continue;
    const w=rename(d.w,maps[j]),actual=spell(w,true);
    const C=d.C.map(c=>projection[off+c]);
    if(!actual||actual.score!==d.score||actual.covered.size!==C.length||
       C.some(x=>!actual.covered.has(x))||C.filter(x=>PB[x]).length!==r)throw Error("placement audit");
    const ch=new Set(actual.hubs),attached=setmeet(ch,pH);
    const id=d.score+":"+r+":"+Number(attached);
    result.kept[id]=(result.kept[id]??0)+1;
    B[d.score].push({w,A:actual.covered,H:ch,attached,r});
   }
  }
  result.paths++;
  const key=(B[2].length?1:0)+":"+(B[3].length?1:0);
  result.pathControls[key]=(result.pathControls[key]??0)+1;
  const hitCounts=lines.map(row=>row.reduce((m,x)=>m+PB[x],0));
  const cutNeed=[[],[],[]];
  for(let c=0;c<720;c++)if(!PB[c]){
   const q=Math.min(...inc[c].map(i=>hitCounts[i]));
   for(let e=0;e<=2;e++)if(q>=2+e)cutNeed[e].push(c);
  }
  for(const T of [35,36]){
   const left=T===35?B[2]:B[3],right=B[3],count=result.byRaw[T],memo=new Set();
   const loops=T===35?left.length*right.length:left.length*(left.length+1)/2;
   if(loops>(limits.pairs??500000)){
    result.unresolved.push({k,T,stage:"pair-cap",loops,path:p.w});cappedPaths++;continue;
   }
   const rr=T===35?1:2,D0=rr,U=T===35?1:0;
   for(let ia=0;ia<left.length;ia++)for(let ib=T===35?0:ia;ib<right.length;ib++){
    count.pairTrials++;
    const a=left[ia],b=right[ib],s=[pA,a.A,b.A];
    let r=a.r+b.r,ab=false;
    if(r>rr)continue;
    for(const c of a.A)if(b.A.has(c)){
     ab=true;if(!PB[c]&&++r>rr)break;
    }
    if(r>rr)continue;count.overlapOK++;
    const D=D0-r, group=[0,1,2];
    const join=(x,y)=>{const from=group[y],to=group[x];for(let i=0;i<3;i++)if(group[i]===from)group[i]=to;};
    if(a.r||a.attached)join(0,1);
    if(b.r||b.attached)join(0,2);
    if(ab||setmeet(a.H,b.H))join(1,2);
    const K=new Set(group).size,e=D-(K-1);
    if(e<0)continue;count.anchorOK++;
    if(cutNeed[e].some(i=>!a.A.has(i)&&!b.A.has(i)))continue;
    count.mandatory++;
    const anchors=new Map();for(let i=0;i<3;i++){
     if(!anchors.has(group[i]))anchors.set(group[i],new Set());
     for(const c of s[i])anchors.get(group[i]).add(c);
    }
    const groups=[...anchors.values()],X=new Set(groups.flatMap(z=>[...z]));
    const signature=groups.map(z=>[...z].sort((a,b)=>a-b).join(",")).sort().join(":");
    if(memo.has(signature))continue;memo.add(signature);count.quotient++;
    const expectedLength=5904-U, slots=(720-X.size+D)/5;
    if(!Number.isInteger(slots)||slots<0||5040+p.w.length+a.w.length+b.w.length+6*slots!==expectedLength)
      throw Error("bad slot count");
    const classVertex=new Int16Array(720);classVertex.fill(-1);let n=K;
    for(let k=0;k<K;k++)for(const c of groups[k]){
     if(classVertex[c]>=0)throw Error("disjoint anchor invariant");
     classVertex[c]=k;
    }
    for(let c=0;c<720;c++)if(classVertex[c]<0)classVertex[c]=n++;
    if(5*slots-(n-1)!==e)throw Error("bad slack");
    const present=new Uint8Array(n),E=[];
    for(const [id,row] of lines.entries()){
     const on=[...new Set(row.map(c=>classVertex[c]))];if(on.length<6-e)continue;
     for(const c of on)present[c]=1;E.push({id,on});
    }
    if(n>1&&!present.every(Boolean))continue;count.available++;
    const x=rankComplete(n,E,slots,limits.nodes??5000);count.nodes+=x.nodes;
    if(x.limited||x.selected!==null){
     const item={k,T,r,K,e,slots,length:expectedLength,path:p.w,circles:[a.w,b.w],lines:x.selected};
     (x.limited?result.unresolved:result.hits).push(item);
    }else count.negative++;
   }
  }
  if(limits.progress&&(k+1)%128===0)limits.progress({last:k+1,raw:result.byRaw,kept:result.kept,unresolved:result.unresolved.length});
 }
 return result;
}

function scanProbeP30(data, begin=0,end=6415, limits={}){
 const {paths,cycles}=parseInputs(data), R=paths.filter(p=>p.score===30);
 if(R.length!==6415||!Number.isInteger(begin)||!Number.isInteger(end)||begin<0||end>R.length||begin>end)throw Error("wrong input");
 const actions=perms(alphabet), actionIndex=new Map(actions.map((x,i)=>[x,i])), maps=actions.map(w=>Object.fromEntries([...alphabet].map((x,i)=>[x,w[i]])));
 const projection=new Uint16Array(5040*720);
 for(const [i,map] of maps.entries())for(const [j,c] of classes.entries())projection[720*i+j]=ids.get(canon(rename(c,map)));
 const donor=cycles.filter(c=>c.score===3).map(c=>({...c,C:[...c.covered]}));
 const inc=Array.from({length:720},()=>[]);
 for(const [i,l] of lines.entries())for(const c of l)inc[c].push(i);
 const result={begin,end,expected:6415,paths:0,trial:[0,0,0,0],kept:{},pathControls:{},opts:{},
               byRaw:{35:{},36:{}},hits:[],unresolved:[]};
 result.probe={requested:0,negative:0,maps:0};delete result.byRaw[35];
 for(const t of Object.values(result.byRaw))
   Object.assign(t,{pairTrials:0,overlapOK:0,anchorOK:0,mandatory:0,quotient:0,available:0,negative:0,nodes:0});
 const setmeet=(a,b)=>{for(const x of a)if(b.has(x))return true;return false;};
 let cappedPaths=0;
 for(let k=begin;k<end;k++){
  const p=R[k],pA=p.covered,pH=new Set(p.hubs),PB=new Uint8Array(720);
  for(const c of pA)PB[c]=1;
  const hitCounts=lines.map(row=>row.reduce((m,x)=>m+PB[x],0));
  const cutNeed=[[],[],[]];
  for(let c=0;c<720;c++)if(!PB[c]){
   const q=Math.min(...inc[c].map(i=>hitCounts[i]));
   for(let e=0;e<=2;e++)if(q>=2+e)cutNeed[e].push(c);
  }
  result.paths++;
  if(cutNeed[0].length){
   result.probe.requested++;
   const target=cutNeed[0][0],W=classes[target];
   let supported=false;
   probe:for(const d of donor){
    const attempted=new Set();
    for(const c of d.C){
     const s=classes[c];
     for(let r=0;r<7;r++){
      const out=Array(7);for(let k=0;k<7;k++)out[s.charCodeAt(k)-49]=W[(k+r)%7];
      const a=actionIndex.get(out.join(""));
      if(a===undefined||projection[720*a+c]!==target)throw Error("bad indexed placement");
      if(attempted.has(a))continue;attempted.add(a);result.probe.maps++;
      let overlap=0;for(const b of d.C){overlap+=PB[projection[720*a+b]];if(overlap===3)break;}
      if(overlap<=2){supported=true;break probe;}
     }
    }
   }
   if(!supported){result.probe.negative++;continue;}
  }
  const B=[[],[],[],[]];
  for(const d of donor){
   const limit=d.score===3?2:1;
   for(let j=0;j<5040;j++){
    result.trial[d.score]++;
    let r=0,off=720*j;
    for(const c of d.C){r+=PB[projection[off+c]];if(r>limit)break;}
    if(r>limit)continue;
    const w=rename(d.w,maps[j]),actual=spell(w,true);
    const C=d.C.map(c=>projection[off+c]);
    if(!actual||actual.score!==d.score||actual.covered.size!==C.length||
       C.some(x=>!actual.covered.has(x))||C.filter(x=>PB[x]).length!==r)throw Error("placement audit");
    const ch=new Set(actual.hubs),attached=setmeet(ch,pH);
    const id=d.score+":"+r+":"+Number(attached);
    result.kept[id]=(result.kept[id]??0)+1;
    B[d.score].push({w,A:actual.covered,H:ch,attached,r});
   }
  }
  const key=B[3].length?"nonempty":"empty";
  result.pathControls[key]=(result.pathControls[key]??0)+1;
  for(const T of [36]){
   const left=T===35?B[2]:B[3],right=B[3],count=result.byRaw[T],memo=new Set();
   const loops=T===35?left.length*right.length:left.length*(left.length+1)/2;
   if(loops>(limits.pairs??500000)){
    result.unresolved.push({k,T,stage:"pair-cap",loops,path:p.w});cappedPaths++;continue;
   }
   const rr=T===35?1:2,D0=rr,U=T===35?1:0;
   for(let ia=0;ia<left.length;ia++)for(let ib=T===35?0:ia;ib<right.length;ib++){
    count.pairTrials++;
    const a=left[ia],b=right[ib],s=[pA,a.A,b.A];
    let r=a.r+b.r,ab=false;
    if(r>rr)continue;
    for(const c of a.A)if(b.A.has(c)){
     ab=true;if(!PB[c]&&++r>rr)break;
    }
    if(r>rr)continue;count.overlapOK++;
    const D=D0-r, group=[0,1,2];
    const join=(x,y)=>{const from=group[y],to=group[x];for(let i=0;i<3;i++)if(group[i]===from)group[i]=to;};
    if(a.r||a.attached)join(0,1);
    if(b.r||b.attached)join(0,2);
    if(ab||setmeet(a.H,b.H))join(1,2);
    const K=new Set(group).size,e=D-(K-1);
    if(e<0)continue;if(e!==0)throw Error('forbidden hub-only contact');count.anchorOK++;
    if(cutNeed[e].some(i=>!a.A.has(i)&&!b.A.has(i)))continue;
    count.mandatory++;
    const anchors=new Map();for(let i=0;i<3;i++){
     if(!anchors.has(group[i]))anchors.set(group[i],new Set());
     for(const c of s[i])anchors.get(group[i]).add(c);
    }
    const groups=[...anchors.values()],X=new Set(groups.flatMap(z=>[...z]));
    const signature=groups.map(z=>[...z].sort((a,b)=>a-b).join(",")).sort().join(":");
    if(memo.has(signature))continue;memo.add(signature);count.quotient++;
    const expectedLength=5904-U, slots=(720-X.size+D)/5;
    if(!Number.isInteger(slots)||slots<0||5040+p.w.length+a.w.length+b.w.length+6*slots!==expectedLength)
      throw Error("bad slot count");
    const classVertex=new Int16Array(720);classVertex.fill(-1);let n=K;
    for(let k=0;k<K;k++)for(const c of groups[k]){
     if(classVertex[c]>=0)throw Error("disjoint anchor invariant");
     classVertex[c]=k;
    }
    for(let c=0;c<720;c++)if(classVertex[c]<0)classVertex[c]=n++;
    if(5*slots-(n-1)!==e)throw Error("bad slack");
    const present=new Uint8Array(n),E=[];
    for(const [id,row] of lines.entries()){
     const on=[...new Set(row.map(c=>classVertex[c]))];if(on.length<6-e)continue;
     for(const c of on)present[c]=1;E.push({id,on});
    }
    if(n>1&&!present.every(Boolean))continue;count.available++;
    const x=rankComplete(n,E,slots,limits.nodes??5000);count.nodes+=x.nodes;
    if(x.limited||x.selected!==null){
     const item={k,T,r,K,e,slots,length:expectedLength,path:p.w,circles:[a.w,b.w],lines:x.selected};
     (x.limited?result.unresolved:result.hits).push(item);
    }else count.negative++;
   }
  }
  if(limits.progress&&(k+1)%128===0)limits.progress({last:k+1,probe:result.probe,raw:result.byRaw,kept:result.kept,unresolved:result.unresolved.length});
 }
 return result;
}

if(typeof module!=="undefined"){
 module.exports={scanLegacyP30,scanProbeP30};
 if(require.main===module){
  const fs=require("node:fs"),path=require("node:path"),crypto=require("node:crypto");
  const manifest=JSON.parse(fs.readFileSync(path.join(__dirname,"long-cycle-join-inputs.json"),"utf8"));
  const root=process.argv[3]??path.resolve(__dirname,"../..");
  const expected=JSON.parse(fs.readFileSync(path.join(__dirname,"two-low-short-raw36.json"),"utf8"));
  const d={};
  for(const [tag,m] of Object.entries(manifest)){
   if(tag==="long-cycles.jsonl")continue;
   const b=fs.readFileSync(path.join(root,m.path));
   const sha=crypto.createHash("sha256").update(b).digest("hex");
   const git=crypto.createHash("sha1").update("blob "+b.length).update(Buffer.from([0])).update(b).digest("hex");
   if(sha!==m.sha256||git!==m.sha)throw Error("pinned input changed: "+m.path);
   d[tag]=b.toString("utf8");
  }
  const spec=process.argv[2]??"all";
  const indices=spec==="all"?expected.map((_,i)=>i):[Number(spec)];
  for(const i of indices){
   if(!Number.isInteger(i)||!expected[i])throw Error("unknown shard: "+spec);
   const e=expected[i],f=i>=3?scanProbeP30:scanLegacyP30;
   const got=f(d,e.begin,e.end);
   if(JSON.stringify(got)!==JSON.stringify(e)||got.unresolved.length||got.hits.length)throw Error("not a closed shard: "+i);
   console.log(JSON.stringify({shard:i,result:got},null,2));
  }
 }
}
