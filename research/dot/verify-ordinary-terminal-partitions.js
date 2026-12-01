"use strict";
// An ordinary-loop quotient has at most six vertices per available line.
function pieces(n, rows, terminals) {
  const adj=Array.from({length:n+rows.length},()=>[]);
  rows.forEach((row,i)=>row.forEach(v=>{adj[v].push(n+i);adj[n+i].push(v);}));
  const seen=new Set(terminals),out=[];
  for(let v=0;v<adj.length;v++)if(!seen.has(v)){
    const q=[v];seen.add(v);
    for(const x of q)for(const y of adj[x])if(!seen.has(y)){seen.add(y);q.push(y);}
    out.push({interior:q.filter(v=>v<n),rows:q.filter(v=>v>=n).map(v=>v-n)});
  }
  return out;
}
function partitions(k){
  const out=[],p=[0];
  function go(b){if(p.length===k){out.push({p:p.slice(),b});return;}
    for(let i=0;i<=b;i++){p.push(i);go(Math.max(b,i+1));p.pop();}
  }
  go(1);return out;
}
function mergePartitions(a,b) {
  const ids=a.slice(), first=new Map();
  for(let i=0;i<b.length;i++){
    if(!first.has(b[i]))first.set(b[i],i);
    else{
      const x=ids[first.get(b[i])],y=ids[i];
      if(x!==y)for(let j=0;j<ids.length;j++)if(ids[j]===y)ids[j]=x;
    }
  }
  const index=new Map();
  const p=ids.map(x=>{if(!index.has(x))index.set(x,index.size);return index.get(x);});
  return {p,b:index.size};
}
function rootedPartitionForest(verts, lines, slots, goal, ctx) {
  if(++ctx.visits>ctx.limit)throw Error("visit cap");
  const n=verts.length, b=goal.length, e=5*slots-(n-b);
  if(e<0||e>4)return null;
  if(n===b)return slots===0 ? [] : null;
  if(slots===0)return null;
  const feasible=lines.filter(({on})=>{
    if(on.length<6-e)return false;
    let color=-1;
    for(const v of on){const c=verts[v].color;if(c>=0){if(color>=0&&c!==color)return false;color=c;}}
    return true;
  });
  const near=verts.map(()=>[]);
  for(const l of feasible)for(const v of l.on)near[v].push(l);
  let pivot=-1;
  for(let i=0;i<n;i++){const {color,count}=verts[i];
    if(color>=0&&count===goal[color])continue;
    if(pivot<0||near[i].length<near[pivot].length)pivot=i;
  }
  if(pivot<0)throw Error("rank without a required component");
  for(const l of near[pivot]){
    const group=new Set(l.on), index=[], next=[], merged={color:-1,count:0};
    for(const v of group){const x=verts[v];if(x.color>=0)merged.color=x.color;merged.count+=x.count;}
    let dest=-1;
    for(let i=0;i<n;i++){
      if(group.has(i)){
        if(dest<0){dest=next.length;next.push(merged);}
        index.push(dest);
      }else{index.push(next.length);next.push(verts[i]);}
    }
    const follow=feasible.filter(q=>q!==l).map(q=>({id:q.id,on:[...new Set(q.on.map(v=>index[v]))]}));
    const rest=rootedPartitionForest(next,follow,slots-1,goal,ctx);
    if(rest!==null)return [l.id,...rest];
  }
  return null;
}
function multiTerminal(n,rows,slots,terminals,limit=500000){
  const k=terminals.length, e=5*slots-(n-1);
  if(k<2||k>5||new Set(terminals).size!==k||terminals.some(x=>!Number.isInteger(x)||x<0||x>=n)
     ||e<0||e>4||rows.some(row=>row.length<2||row.length>6||row.length!==new Set(row).size||
                                      row.some(x=>!Number.isInteger(x)||x<0||x>=n)))
    throw Error("unsupported instance");
  const allowedPartitions=partitions(k),inc=pieces(n,rows,terminals),ctx={visits:0,limit};
  const sep=terminals.map((_,i)=>i), loc=[];
  let dp=new Map([[sep.join(",")+":0",{p:sep,b:k,w:0,selected:[]}]]),profileTotal=0;
  for(const branch of inc){
    const maps = new Map([...terminals,...branch.interior].map((v,i)=>[v,i]));
    const E=branch.rows.map(id=>({id,on:rows[id].map(v=>maps.get(v))}));
    const z=branch.interior.length;
    const profile=[];
    for(const {p,b} of allowedPartitions){
      const rank=z+k-b, t=Math.ceil(rank/5),w=5*t-rank;
      if(w>e)continue; // Another slot would add five waste, beyond the cap.
      const goal=Array(b).fill(0);for(const c of p)goal[c]++;
      const V=p.map(color=>({color,count:1})).concat(branch.interior.map(()=>({color:-1,count:0})));
      const selected=rootedPartitionForest(V,E,t,goal,ctx);
      if(selected!==null)profile.push({p,b,w,selected});
    }
    profileTotal+=profile.length;loc.push(profile.map(({p,b,w})=>({p,b,w})));
    const next=new Map();
    for(const a of dp.values())for(const q of profile){
      const J=mergePartitions(a.p,q.p);
      const redundant=k-q.b-(a.b-J.b);
      const w=a.w+q.w+redundant;
      if(w<=e)next.set(J.p.join(",")+":"+w,{...J,w,selected:[...a.selected,...q.selected]});
    }
    dp=next;if(!dp.size)break;
  }
  const selected=dp.get(Array(k).fill(0).join(",")+":"+e)?.selected??null;
  if(selected!==null&&(selected.length!==slots||!covers(n,rows,selected)))throw Error("invalid reconstruction");
  return {selected,visits:ctx.visits,pieces:inc.length,profiles:profileTotal,loc};
}
function covers(n,rows,chosen){
  if(new Set(chosen).size!==chosen.length)return false;
  const seen=new Set([0]);
  for(;;){
    const size=seen.size;
    for(const i of chosen)if(rows[i].some(v=>seen.has(v)))for(const v of rows[i])seen.add(v);
    if(seen.size===n)return true;
    if(size===seen.size)return false;
  }
}
function literal(n,rows,slots){
  const take=[];
  function go(i){
    if(take.length===slots)return covers(n,rows,take);
    for(let j=i;j+slots-take.length<=rows.length;j++){
      take.push(j);const yes=go(j+1);take.pop();if(yes)return true;
    }
    return false;
  }
  return go(0);
}
function controls(){
  let state=0x81de133a;
  const rand=n=>{state=(Math.imul(state,1103515245)+12345)>>>0;return (state>>>5)%n;};
  const report={cases:0,positives:0,negatives:0,split:0,visits:0,checks:[0,0,0,0], slack:[0,0,0,0,0]};
  for(let k=2;k<=5;k++)for(let j=0;j<500;j++){
    const m=2+rand(2),e=rand(5),n=5*m+1-e;
    const all=Array.from({length:n},(_,i)=>i), terminals=all.slice(0,k);
    const boundary=Math.min(n-1,k+1+rand(Math.max(1,n-k-1)));
    const opts=[all.slice(0,boundary),all.filter(x=>x<k||x>=boundary)];
    const out=new Map();
    const add=q=>{q=[...new Set(q)].sort((a,b)=>a-b);out.set(q.join(","),q);};
    if(j%4===0){
      for(let i=1;i<n;i+=5){
        const edge=[0,...all.slice(i,i+5)];
        for(let v=1;edge.length<6;v++)if(!edge.includes(v))edge.push(v);
        add(edge);
      }
    }
    for(let i=0,l=3+rand(14);i<l;i++){
      const x=(j%3===0?opts[rand(2)]:all).slice(),z=Math.min(6,x.length);
      const lo=Math.min(z,Math.max(2,6-e)),q=[],sz=lo+rand(z-lo+1);
      for(let p=0;p<sz;p++)q.push(x.splice(rand(x.length),1)[0]);
      add(q);
    }
    const rows=[...out.values()],expected=literal(n,rows,m);
    const found=multiTerminal(n,rows,m,terminals);
    if((found.selected!==null)!==expected)throw Error(JSON.stringify({n,rows,m,terminals,found,expected}));
    report.cases++;report[expected?"positives":"negatives"]++;
    if(found.pieces>1)report.split++;
    report.visits+=found.visits;report.checks[k-2]++;report.slack[e]++;
  }
  // Each of the three branches joins a different terminal pair. One join is
  // redundant globally, even though the local rank waste is zero in all three.
  const triangle=[[0,1,3,4,5,6],[1,2,7,8,9,10],[0,2,11,12,13,14]];
  const redundancy=multiTerminal(15,triangle,3,[0,1,2]);
  if(redundancy.selected?.length!==3||!literal(15,triangle,3))throw Error("redundant terminal join");
  // Although every branch has an exact local solution, both realize the
  // same terminal partition; no composition connects terminal 2.
  const hard=[[0,1,3,4,5,6],[0,1,2,3,4,6],[0,1,2,3,5,6],[0,1,2,4,5,6],[0,8,10,11,12,15],[0,1,8,9,13,14],[0,1,9,11,13,15],[1,2,7,9,11,14],[0,2,7,8,12,15],[2,7,8,10,12,14]];
  for(let a=0;a<16;a++)for(let b=a+1;b<16;b++){
    if(pieces(16,hard,[a,b]).length!==1||capacityLower(16,hard,3,a,b)>3)
      throw Error("fixture admits a simpler separator");
  }
  const strict=multiTerminal(16,hard,3,[0,1,2]);
  if(strict.selected!==null||strict.pieces!==2||strict.loc.length!==2||
     strict.loc.some(p=>p.length!==1||p[0].p.join(",")!=="0,0,1")||literal(16,hard,3))
    throw Error("strict partition fixture");
  report.strictFixture={pieces:strict.pieces,profiles:strict.profiles,visits:strict.visits};
  let capped=false;
  try{multiTerminal(15,triangle,3,[0,1,2],0);}catch(e){if(e.message!=="visit cap")throw e;capped=true;}
  if(!capped)throw Error("missing cap");
  return report;
}

function capacityLower(n,E,slots,a,b){
  let out=0, extra=Infinity;
  function required(ranks,z){
    if(z<=0)return 0;
    ranks.sort((x,y)=>y-x);
    for(let i=0;i<ranks.length;i++){z-=ranks[i];if(z<=0)return i+1;}
    return Infinity;
  }
  for(const v of pieces(n,E,[a,b])){
    const rows=v.rows.map(i=>E[i]),z=v.interior.length;
    const c=required(rows.map(r=>r.length-1-(r.includes(a)&&r.includes(b))),z);
    if(!Number.isFinite(c))return Infinity;
    out+=c;
    if(rows.some(r=>r.includes(a))&&rows.some(r=>r.includes(b)))
      extra=Math.min(extra,Math.max(0,required(rows.map(r=>r.length-1),z+1)-c));
  }
  return out+extra;
}

if(typeof module!=="undefined"){
  module.exports={multiTerminal,partitions,mergePartitions,rootedPartitionForest,controls};
  if(require.main===module)console.log(JSON.stringify(controls(),null,2));
}
