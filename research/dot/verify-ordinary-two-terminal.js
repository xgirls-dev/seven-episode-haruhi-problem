// Exact two-terminal factorization of a fixed ordinary-loop instance.
function separationBranches(n, E, a, b) {
  const rows=Array.from({length:n+E.length},()=>[]);
  E.forEach((e,i)=>e.forEach(v=>{rows[v].push(n+i);rows[n+i].push(v);}));
  const seen=new Set([a,b]),out=[];
  for(let v=0;v<rows.length;v++)if(!seen.has(v)){
    const q=[v];seen.add(v);
    for(const x of q)for(const y of rows[x])if(!seen.has(y)){seen.add(y);q.push(y);}
    const interior=q.filter(v=>v<n).sort((a,b)=>a-b);
    const ids=q.filter(v=>v>=n).map(v=>v-n).sort((a,b)=>a-b);
    out.push({interior,ids});
  }
  return out;
}
function localRanks(E,join,a,b,interior,ids) {
  const real=new Map([[a,0],[b,join?1:0],...interior.map((v,i)=>[v,i+(join?2:1)])]);
  return ids.map(i=>({id:i,vertices:[...new Set(E[i].map(v=>real.get(v)))].sort((a,b)=>a-b)}));
}
// Exact search with integer rank cuts. A cap is an exception, never an exclusion.
function localCompletion(n,edges,slots,counter) {
  if(++counter.visits>counter.limit)throw Error("visit cap");
  if(n===1)return slots===0?[]:null;
  const slack=5*slots-(n-1);
  if(slots<=0||slack<0||slack>4)return null;
  const lines=edges.filter(x=>x.vertices.length>=6-slack);
  const incident=Array.from({length:n},()=>[]);
  for(const edge of lines)for(const v of edge.vertices)incident[v].push(edge);
  let pivot=0;
  for(let i=1;i<n;i++)if(incident[i].length<incident[pivot].length)pivot=i;
  for(const edge of incident[pivot]){
    const old=edge.vertices[0], absorbed=new Set(edge.vertices);
    const ids=new Map(),index=[];
    for(let i=0;i<n;i++){
      const meaningful=absorbed.has(i)?old:i;
      if(!ids.has(meaningful))ids.set(meaningful,ids.size);
      index.push(ids.get(meaningful));
    }
    const next=lines.filter(e=>e!==edge).map(e=>({id:e.id,vertices:[...new Set(e.vertices.map(v=>index[v]))]}));
    const rest=localCompletion(ids.size,next,slots-1,counter);
    if(rest!==null)return [edge.id,...rest];
  }
  return null;
}
function twoTerminalCompletion(n,E,slots,a,b,limit=100000) {
  const slack=5*slots-(n-1);
  if(!(a>=0&&a<n&&b>=0&&b<n&&a!==b&&slack>=0&&slack<=4))throw Error("unsupported input");
  const branches=separationBranches(n,E,a,b),counter={visits:0,limit};
  let dp=new Map([["0,0",{cost:0,hasJoin:0,chosen:[]}]]);
  let profileCount=0;
  for(const {interior,ids} of branches){
    const z=interior.length,profiles=[];
    for(const join of [0,1]){
      const sub=localRanks(E,join,a,b,interior,ids);
      for(let t=Math.ceil((z+join)/5);5*t-(z+join)<=slack;t++){
        const e=5*t-(z+join);
        const chosen=localCompletion(z+1+join,sub,t,counter);
        if(chosen!==null)profiles.push({waste:e,join,chosen});
      }
    }
    profileCount+=profiles.length;
    const next=new Map();
    for(const entry of dp.values())for(const p of profiles){
      if(entry.hasJoin+p.join>1||entry.cost+p.waste>slack)continue;
      const cost=entry.cost+p.waste,hasJoin=entry.hasJoin+p.join;
      next.set(cost+","+hasJoin,{cost,hasJoin,chosen:[...entry.chosen,...p.chosen]});
    }
    dp=next;
    if(!dp.size)break;
  }
  const chosen=dp.get(slack+",1")?.chosen??null;
  if(chosen!==null&&(chosen.length!==slots||!covers(n,E,chosen)))throw Error("invalid reconstruction");
  return {chosen,branches:branches.length,profileCount,visits:counter.visits};
}
function covers(n,E,ids){
  if(new Set(ids).size!==ids.length)return false;
  const seen=new Set([0]);
  for(;;){
    const before=seen.size;
    for(const i of ids)if(E[i].some(v=>seen.has(v)))for(const v of E[i])seen.add(v);
    if(seen.size===n)return true;
    if(before===seen.size)return false;
  }
}
function literalFull(n,E,slots){
  const ids=[];
  function visit(i){
    if(ids.length===slots)return covers(n,E,ids);
    for(let j=i;j+slots-ids.length<=E.length;j++){ids.push(j);const ok=visit(j+1);ids.pop();if(ok)return true;}
    return false;
  }
  return visit(0);
}
function deterministicControls(){
  let state=0x1b79c554;
  const next=n=>{state=(Math.imul(1664525,state)+1013904223)>>>0;return (state>>>5)%n;};
  const hist={instances:0,positive:0,negative:0,splitPairs:0,ordinaryPairs:0,visits:0,slacks:[0,0,0,0,0]};
  for(let trial=0;trial<1400;trial++){
    const slots=2+next(2), slack=next(5), n=5*slots+1-slack;
    const split=4+next(n-5), range=Array.from({length:n},(_,i)=>i);
    const options=[range,range.filter(v=>v<split),range.filter(v=>v<2||v>=split)];
    const rows=new Map;
    const add=w=>{w=[...new Set(w)].sort((a,b)=>a-b);rows.set(w.join(","),w);};
    if(trial%4===0){
      const full=range.slice(1);
      for(let j=0;j<full.length;j+=5){
        const edge=[0,...full.slice(j,j+5)];
        for(let k=1;edge.length<6;k++)if(!edge.includes(k))edge.push(k);
        add(edge);
      }
    }
    for(let i=0,m=3+next(15);i<m;i++){
      const group=trial%3?options[0]:options[1+next(2)];
      const g=group.slice();
      const w=[],low=Math.min(g.length,6-slack), m2=low+next(Math.min(g.length,6)-low+1);
      while(w.length<m2){const j=next(g.length);w.push(g[j]);g.splice(j,1);}
      add(w);
    }
    const E=[...rows.values()],expected=literalFull(n,E,slots);
    const x=2+next(n-2), y=x===2?3:2;
    for(const [a,b] of [[0,1],[x,y]]){
      const z=twoTerminalCompletion(n,E,slots,a,b);
      if((z.chosen!==null)!==expected)throw Error(JSON.stringify({n,E,slots,a,b,z,expected}));
      hist[z.branches>1?"splitPairs":"ordinaryPairs"]++;
      hist.visits+=z.visits;
    }
    hist[expected?"positive":"negative"]++;hist.instances++;hist.slacks[slack]++;
  }
  // Exact e=4 can use a pair-only line (local collapsed slack would be five).
  const fixture=[[0,1],[0,2,3,4,5,6],[1,7,8,9,10,11]];
  const control=twoTerminalCompletion(12,fixture,3,0,1);
  if(control.chosen===null || !control.chosen.includes(0))throw Error("connector control");
  // More than one actual joining branch is allowed, even though only one is marked.
  const multiple=[[0,1,2,3,4,5],[0,1,6,7,8,9]];
  if(twoTerminalCompletion(10,multiple,2,0,1).chosen?.length!==2)throw Error("multiple connectors");
  const hard=[[0,1,3,4,5,6],[0,2,3,4,5,6],[0,1,2,4,5,6],[0,1,10,11,14,15],[1,7,8,12,13,15],[1,8,9,10,13,15],[8,11,12,13,14,15],[0,1,8,10,14,15]];
  for(let a=0;a<16;a++)for(let b=a+1;b<16;b++)
    if(capacityLower(16,hard,3,a,b)>3)throw Error("the strict fixture has a cheap capacity cut");
  const strict=twoTerminalCompletion(16,hard,3,0,1);
  if(strict.chosen!==null||strict.branches!==2||literalFull(16,hard,3))throw Error("strict cut fixture");
  hist.strictFixture= {branches:strict.branches,visits:strict.visits};
  // A limit must raise and cannot masquerade as an exact negative.
  let capped=false;
  try { twoTerminalCompletion(12,fixture,3,0,1,0); } catch(e) { if(e.message!=="visit cap")throw e; capped=true; }
  if(!capped)throw Error("missing node cap");
  return hist;
}

function capacityLower(n,E,slots,a,b){
  let out=0, extra=Infinity;
  function required(ranks,z){
    if(z<=0)return 0;
    ranks.sort((x,y)=>y-x);
    for(let i=0;i<ranks.length;i++){z-=ranks[i];if(z<=0)return i+1;}
    return Infinity;
  }
  for(const v of separationBranches(n,E,a,b)){
    const rows=v.ids.map(i=>E[i]),z=v.interior.length;
    const c=required(rows.map(r=>r.length-1-(r.includes(a)&&r.includes(b))),z);
    if(!Number.isFinite(c))return Infinity;
    out+=c;
    if(rows.some(r=>r.includes(a))&&rows.some(r=>r.includes(b)))
      extra=Math.min(extra,Math.max(0,required(rows.map(r=>r.length-1),z+1)-c));
  }
  return out+extra;
}

if (typeof module!=="undefined") {
  module.exports={twoTerminalCompletion,separationBranches,localCompletion,covers,deterministicControls};
  if (require.main===module) console.log(JSON.stringify(deterministicControls(),null,2));
}
