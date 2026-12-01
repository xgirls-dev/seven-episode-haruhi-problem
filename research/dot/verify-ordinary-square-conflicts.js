"use strict";
const alphabet="1234567";
function perms(s){
  if(!s.length)return [""];
  return [...s].flatMap((c,i)=>perms(s.slice(0,i)+s.slice(i+1)).map(u=>c+u));
}
function canonical(s){const a=s.indexOf([...s].sort()[0]);return s.slice(a)+s.slice(0,a);}
function build(){
  const classes=perms(alphabet.slice(1)).map(p=>"1"+p);
  const classId=new Map(classes.map((w,i)=>[w,i]));
  const lines=[],lineId=new Map(),missing=[];
  for(const a of alphabet){
    const b=alphabet.replace(a,"");
    for(const p of perms(b.slice(1))){
      const q=b[0]+p;
      lineId.set(a+":"+q,lines.length);missing.push(a);
      lines.push(Array.from({length:6},(_,r)=>classId.get(canonical(q.slice(0,r+1)+a+q.slice(r+1)))));
    }
  }
  const byPair=new Map();
  for(const [c,u] of classes.entries()){
    const row=[...alphabet].map(a=>lineId.get(a+":"+canonical(u.replace(a,""))));
    for(let i=0;i<7;i++)for(let j=i+1;j<7;j++){
      const a=row[i],b=row[j], key=Math.min(a,b)*840+Math.max(a,b);
      if(!byPair.has(key))byPair.set(key,[]);
      byPair.get(key).push(c);
    }
  }
  const edge=(l,c)=>6*l+lines[l].indexOf(c);
  const squares=[];let once=0;
  for(const [key,cs] of byPair){
    if(cs.length===1){++once;continue;}
    if(cs.length!==2)throw Error("multiple intersection");
    const a=Math.floor(key/840),b=key%840,[x,y]=cs;
    if(missing[a]===missing[b])throw Error("same omitted letter");
    // Independent adjacent-swap identification by the circular spelling.
    const w=classes[x],z=classes[y];
    const adjacent=Array.from({length:7},(_,i)=>{const q=w.split(""),j=(i+1)%7;[q[i],q[j]]=[q[j],q[i]];
      return canonical(q.join(""));}).includes(z);
    if(!adjacent)throw Error("lost adjacent swap");
    squares.push({lines:[a,b],classes:cs,edge:[edge(a,x),edge(a,y),edge(b,x),edge(b,y)]});
  }
  const incident=Array.from({length:5040},()=>[]);
  squares.forEach((s,i)=>s.edge.forEach(e=>incident[e].push(i)));
  if(incident.some(row=>row.length!==2))throw Error("not an incidence two-cover");
  const seen=new Set([0]),todo=[0];
  for(const s of todo)for(const e of squares[s].edge)for(const t of incident[e])if(!seen.has(t)){seen.add(t);todo.push(t);}
  if(seen.size!==squares.length)throw Error("square adjacency not connected");
  return {classes,lines,squares,once,edge,incident};
}
function rowConflictGirth(model){
  const adj=model.lines.map(()=>[]);
  for(const {lines:[a,b]} of model.squares){adj[a].push(b);adj[b].push(a);}
  if(adj.some(x=>x.length!==6))throw Error("degree");
  let g=Infinity;
  for(let a=0;a<adj.length;a++){
    const q=[a], depth=Array(adj.length).fill(-1), parent=Array(adj.length).fill(-1);
    depth[a]=0;
    for(const x of q){
      if(depth[x]>=3)continue;
      for(const y of adj[x]){
        if(depth[y]<0){depth[y]=depth[x]+1;parent[y]=x;q.push(y);}
        else if(parent[x]!==y&&parent[y]!==x)g=Math.min(g,depth[x]+depth[y]+1);
      }
    }
  }
  return g;
}
function xorRank(vectors){
  const basis=new Map();
  for(const q of vectors){
    let w=q;
    while(w){
      const p=w.toString(2).length-1;
      if(!basis.has(p)){basis.set(p,w);break;}
      w^=basis.get(p);
    }
  }
  return basis.size;
}
function expandedShortCycleLower(model,selected,classVertex){
  const S=new Set(selected);
  if(S.size!==selected.length||S.size>=model.lines.length)throw Error("requires proper set of distinct rows");
  const sq=model.squares.filter(s=>s.lines.every(a=>S.has(a)));
  const loc=new Map();
  let p=0;
  function eid(l,c){
    const k=l+":"+classVertex[c];
    if(!loc.has(k))loc.set(k,loc.size);
    return loc.get(k);
  }
  for(const l of selected)p+=6-new Set(model.lines[l].map(c=>eid(l,c))).size;
  const q=xorRank(sq.map(s=>{
    let u=0n;
    for(const a of s.lines)for(const c of s.classes)u^=1n<<BigInt(eid(a,c));
    return u;
  }));
  return {parallel:p,squares:sq.length,independentProjectedSquares:q,lower:p+q};
}
function expandedCycleRank(model,selected,classVertex){
  const parent=new Map();
  function root(v){
    if(!parent.has(v))parent.set(v,v);
    if(parent.get(v)!==v)parent.set(v,root(parent.get(v)));
    return parent.get(v);
  }
  for(const a of selected)for(const c of model.lines[a]){
    const x=root("r"+a), y=root("c"+classVertex[c]);if(x!==y)parent.set(x,y);
  }
  const cc=new Set([...parent.keys()].map(root)).size;
  return 6*selected.length-parent.size+cc;
}
function controls(){
  const model=build();
  const report={classes:model.classes.length,lines:model.lines.length,intersectionsOne:model.once,
    squares:model.squares.length,rowConflictGirth:rowConflictGirth(model),squareRank:xorRank(model.squares.map(s=>s.edge.reduce((x,e)=>x^(1n<<BigInt(e)),0n)))};
  if(report.classes!==720||report.lines!==840||report.squares!==2520||report.squareRank!==2519||report.rowConflictGirth!==6)throw Error("bad census");
  const original=model.classes.map((_,i)=>i), s=model.squares[0];
  const x=original.slice();x[s.classes[1]]=x[s.classes[0]];
  const parallel=expandedShortCycleLower(model,s.lines,x);
  if(parallel.parallel!==2||parallel.independentProjectedSquares!==0||parallel.lower!==2)throw Error("double count");
  const plain=expandedShortCycleLower(model,s.lines,original);
  if(plain.parallel!==0||plain.independentProjectedSquares!==1||plain.lower!==1)throw Error("square lost");
  let state=0x56d0ac93;
  const rand=n=>{state=(Math.imul(state,1664525)+1013904223)>>>0;return (state>>>6)%n;};
  report.controls=0;report.strictBeyondParallel=0;report.nontrivialOverlap=0;
  for(let q=0;q<800;q++){
    const R=new Set();
    for(let i=0;i<2+q%8;i++)for(const a of model.squares[rand(model.squares.length)].lines)R.add(a);
    const rows=[...R], y=original.map((c,i)=>((i+q)%5===0?720+rand(9):c));
    const box=expandedShortCycleLower(model,rows,y), trueRank=expandedCycleRank(model,rows,y);
    if(box.lower> trueRank||box.lower<Math.max(box.parallel,box.squares))throw Error("invalid rank bound");
    report.controls++;if(box.lower>box.parallel)report.strictBeyondParallel++;
    if(box.independentProjectedSquares<box.squares)report.nontrivialOverlap++;
  }
  return report;
}

if(typeof module!=="undefined"){
  module.exports={build,expandedShortCycleLower,expandedCycleRank,controls};
  if(require.main===module)console.log(JSON.stringify(controls(),null,2));
}
