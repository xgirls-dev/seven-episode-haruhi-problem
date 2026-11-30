'use strict';
/* Mask 8, marker pair 0 and 6: find exact port certificates, then replay them independently. A cap fails closed. */

/* Integer price search on a port CSP. Graph: n cells, edges [left,right,numberOfValues],
 * cells: {cost: extra cost array, tuples: same-order arrays of interface values,
 * escape: integer relaxation cost or null}. Each cell's incidence order is
 * increasing global edge index. Times and limits never certify infeasibility.
 */
function priceCSP(edges,cells,limit=2000,sweeps=4) {
 const n=cells.length, inc=Array.from({length:n},()=>[]);
 const pos=[];const certificate={};
 for(let e=0;e<edges.length;e++){const [i,j,k]=edges[e];
  if(!(i<j&&k>0))throw Error("edge");
  pos[e]=[inc[i].length,inc[j].length];inc[i].push([e,1]);inc[j].push([e,-1]);
 }
 const stats={nodes:0,rejected:0,depth:0};let witness=null;
 function solve(D,R,w,P,dep=0,tag=""){
  const proof=certificate[tag]={prices:[],split:null};
  if(++stats.nodes>limit)return "limit";stats.depth=Math.max(stats.depth,dep);
  const rows=cells.map((c,i)=>c.cost.map((x,r)=>x+inc[i].reduce((v,[e,sgn],k)=>v+sgn*P[e][c.tuples[r][k]],0)));
  const inf=Infinity;
  function minVal(e,sgn){
   let q=inf;for(const v of D[e])q=Math.min(q,sgn*P[e][v]);return q;
  }
  function esc(i,skip=-1){
   if(!w[i])return inf;
   return cells[i].escape+inc[i].reduce((q,[e,s])=>q+(e===skip?0:minVal(e,s)),0);
  }
  function marginal(i,e,k,sgn){
   const base=esc(i,e);
   const v=new Float64Array(edges[e][2]);v.fill(inf);
   if(base!==inf)for(const s of D[e])v[s]=base+sgn*P[e][s];
   for(const a of R[i]){
    const b=cells[i].tuples[a][k];
    if(D[e].has(b)&&rows[i][a]<v[b])v[b]=rows[i][a];
   }
   return v;
  }
  function remove(e,keep){
   if(!keep.size)return false;
   if(keep.size===D[e].size)return true;
   D[e]=keep;
   const [i,j]=edges[e], [u,v]=pos[e];
   R[i]=R[i].filter(r=>keep.has(cells[i].tuples[r][u]));
   R[j]=R[j].filter(r=>keep.has(cells[j].tuples[r][v]));
   return true;
  }
  function dead(){stats.rejected++;return "unsat";}
  for(let loop=0;loop<8;loop++){
   let changed=false;
   for(let t=0;t<(loop===0?sweeps:1);t++)for(let e=0;e<edges.length;e++){
    const [i,j,k]=edges[e],[u,v]=pos[e];
    const L=marginal(i,e,u,1),R0=marginal(j,e,v,-1);
    const both=new Set([...D[e]].filter(p=>L[p]!==inf&&R0[p]!==inf));
    changed ||= both.size<D[e].size;
    if(!remove(e,both))return dead();
    const dv=new Float64Array(k);let base=null;
    for(const p of D[e]){
     const x=Math.floor((R0[p]-L[p])/2);if(base===null)base=x;
     dv[p]=x-base;
     P[e][p]+=dv[p];if(Math.abs(P[e][p])>2**40)throw Error("price limit");
    }
    for(const x of R[i])rows[i][x]+=dv[cells[i].tuples[x][u]];
    for(const x of R[j])rows[j][x]-=dv[cells[j].tuples[x][v]];
   }
   proof.prices.push(P.map(a=>Array.from(a)));
   const m=cells.map((_,i)=>R[i].reduce((b,r)=>Math.min(b,rows[i][r]),esc(i)));
   const slack=budget-m.reduce((a,b)=>a+b,0);
   if(slack<0)return dead();
   for(let i=0;i<n;i++){
    const q=R[i].filter(r=>rows[i][r]<=m[i]+slack);
    changed ||= q.length<R[i].length; R[i]=q;
    if(w[i]&&esc(i)>m[i]+slack){w[i]=false;changed=true;}
   }
   for(let e=0;e<edges.length;e++){
    const [i,j]=edges[e],[u,v]=pos[e];
    const L=marginal(i,e,u,1),R0=marginal(j,e,v,-1);
    const keep=new Set([...D[e]].filter(p=>L[p]-m[i]+R0[p]-m[j]<=slack));
    changed ||= keep.size<D[e].size;
    if(!remove(e,keep))return dead();
   }
   if(!changed)break;
  }
  const split=cells.map((c,i)=>i).filter(i=>w[i]&&R[i].length);
  let branches;
  function child(){return [D.map(v=>new Set(v)),R.map(v=>v.slice()),w.slice(),P.map(v=>v.slice()),dep+1];}
  if(split.length){
   split.sort((a,b)=>cells[b].escape-cells[a].escape||R[a].length-R[b].length||a-b);
   const i=split[0],a=child(),b=child();proof.split={type:"cell",i};a[1][i]=[];b[2][i]=false;branches=[a,b];
  }else{
   let e=-1;
   for(let i=0;i<D.length;i++)if(D[i].size>1&&(e<0||D[i].size<D[e].size))e=i;
   if(e<0){
    const values=D.map(s=>[...s][0]);
    let cost=0;const local=[];
    for(let i=0;i<n;i++){
     let x=w[i]?cells[i].escape:inf, chosen=null;
     for(const r of R[i])if(inc[i].every(([e],j)=>values[e]===cells[i].tuples[r][j])&&cells[i].cost[r]<=x){x=cells[i].cost[r];chosen=r;}
     cost+=x;local.push([x,chosen]);
    }
    if(cost>budget)return dead();witness={values,local,cost};return "relaxed";
   }
   const a=child(),b=child(),opts=[...D[e]].sort((x,y)=>x-y),k=Math.floor(opts.length/2);
   proof.split={type:"edge",e,left:opts.slice(0,k)};
   a[0][e]=new Set(opts.slice(0,k));b[0][e]=new Set(opts.slice(k));
   const [i,j]=edges[e],[u,v]=pos[e];
   for(const z of [a,b])for(const [i0,k0] of [[i,u],[j,v]])z[1][i0]=z[1][i0].filter(r=>z[0][e].has(cells[i0].tuples[r][k0]));
   branches=[a,b];
  }
  for(const [i,childState] of branches.entries()){const ans=solve(...childState,tag+i);if(ans!=="unsat")return ans;}
  return "unsat";
 }
 const budget=arguments[4];
 if(!Number.isSafeInteger(budget)||budget<0||budget>2**45||n>50||inc.some(a=>a.length>20))throw Error("invalid bounds");
 for(const c of cells)if(c.cost.concat(c.escape===null?[]:[c.escape]).some(x=>!Number.isSafeInteger(x)||x<0||x>2**45))throw Error("invalid price input");
 const status=solve(edges.map(e=>new Set(Array.from({length:e[2]},(_,i)=>i))),cells.map(c=>c.cost.map((_,i)=>i)),cells.map(c=>c.escape!==null),edges.map(e=>new Float64Array(e[2])));
 return {status,...stats,witness,certificate:status==="unsat"?certificate:null};
}


function verifyPriceTree(E,C,budget,certificate) {
 if(!Number.isSafeInteger(budget)||budget<0||budget>2**45||C.length>50)throw Error("invalid budget");
 const I=C.map(()=>[]),J=[];
 E.forEach(([i,j,k],e)=>{if(!(0<=i&&i<j&&j<C.length&&k>0))throw Error("edge input");J[e]=[I[i].length,I[j].length];I[i].push([e,1]);I[j].push([e,-1]);});
 for(const [i,c] of C.entries()){
  if(I[i].length>20||c.tuples.length!==c.cost.length||[...c.cost,...(c.escape===null?[]:[c.escape])].some(x=>!Number.isSafeInteger(x)||x<0||x>2**45))throw Error("cost input");
  for(const a of c.tuples)if(a.length!==I[i].length||a.some((v,k)=>!Number.isInteger(v)||v<0||v>=E[I[i][k][0]][2]))throw Error("tuple input");
 }
 let verified=0;const log={};const INF=Infinity;
 function test(D,R,W,tag){
  function arc(){
   let change=true;
   while(change){
    change=false;
    for(const [i,c] of C.entries()){
     const q=R[i].filter(r=>c.tuples[r].every((v,k)=>D[I[i][k][0]].has(v)));
     if(!q.length&&!W[i])return false;
     change ||= q.length!==R[i].length;R[i]=q;
    }
    for(const [e,[i,j]] of E.entries()){
     const [k,l]=J[e],a=W[i]?null:new Set(R[i].map(r=>C[i].tuples[r][k])),b=W[j]?null:new Set(R[j].map(r=>C[j].tuples[r][l]));
     if(a||b){
      const q=new Set([...D[e]].filter(v=>(a===null||a.has(v))&&(b===null||b.has(v))));
      if(!q.size)return false;
      change ||= q.size!==D[e].size;D[e]=q;
     }else if(!D[e].size)return false;
    }
   }
   return true;
  }
  function price(P){
   if(P.length!==E.length||P.some((p,e)=>p.length!==E[e][2]||p.some(x=>!Number.isSafeInteger(x)||Math.abs(x)>2**40)))throw Error("bad prices");
   const lo=E.map(([,,k],e)=>{let a=INF,b=INF;for(const v of D[e]){a=Math.min(a,P[e][v]);b=Math.min(b,-P[e][v]);}return [a,b];});
   const option=C.map((c,i)=>{const a=new Float64Array(c.cost.length);for(const r of R[i]){let x=c.cost[r];for(const [k,[e,s]] of I[i].entries())x+=s*P[e][c.tuples[r][k]];a[r]=x;}return a;});
   const escape=C.map((c,i)=>W[i]?c.escape+I[i].reduce((v,[e,s])=>v+lo[e][s===1?0:1],0):INF);
   const A=C.map((_,i)=>R[i].reduce((a,r)=>Math.min(a,option[i][r]),escape[i]));
   const sum=A.reduce((a,b)=>a+b,0);if(sum>budget)return false;
   const slack=budget-sum;
   // Trim exact row options and complete escape using the budget envelope.
   for(const [i] of C.entries()){
    R[i]=R[i].filter(r=>option[i][r]<=slack+A[i]);
    if(escape[i]>slack+A[i])W[i]=false;
   }
   // Simultaneously bound each physical interface value from both cells.
   for(const [e,[i,j,k]] of E.entries()){
    const [u,v]=J[e],L=new Float64Array(k).fill(INF),T=new Float64Array(k).fill(INF);
    if(W[i])for(const d of D[e])L[d]=escape[i]-lo[e][0]+P[e][d];
    if(W[j])for(const d of D[e])T[d]=escape[j]-lo[e][1]-P[e][d];
    for(const r of R[i]){const d=C[i].tuples[r][u];L[d]=Math.min(L[d],option[i][r]);}
    for(const r of R[j]){const d=C[j].tuples[r][v];T[d]=Math.min(T[d],option[j][r]);}
    D[e]=new Set([...D[e]].filter(d=>L[d]-A[i]+T[d]-A[j]<=slack));
    if(!D[e].size)return false;
   }
   return true;
  }
  verified++;
  if(!arc())return true;
  const q=certificate[tag];if(!q)return false;
  const size=()=>D.reduce((s,d)=>s+d.size,0)+R.reduce((s,r)=>s+r.length,0)+W.filter(Boolean).length;
  for(const P of q.prices){
   for(;;){const before=size();if(!price(P)||!arc())return true;if(size()===before)break;}
  }
  if(q.split===null){log[tag]=[D.map(x=>x.size),R.map(x=>x.length)];return false;}
  const clone=()=>[D.map(x=>new Set(x)),R.map(x=>x.slice()),W.slice()];
  const a=clone(),b=clone(),s=q.split;
  if(s.type==="cell"&&0<=s.i&&s.i<C.length){a[1][s.i]=[];b[2][s.i]=false;}
  else if(s.type==="edge"&&0<=s.e&&s.e<E.length){
   const x=new Set(s.left);a[0][s.e]=new Set([...D[s.e]].filter(v=>x.has(v)));b[0][s.e]=new Set([...D[s.e]].filter(v=>!x.has(v)));
  }else throw Error("invalid split");
  return test(...a,tag+"0")&&test(...b,tag+"1");
 }
 const ok=test(E.map(([,,k])=>new Set(Array.from({length:k},(_,j)=>j))),C.map(c=>c.cost.map((_,i)=>i)),C.map(c=>c.escape!==null),"");
 return {ok,verified,log};
}

function borrowBatch({rows,prior,finished,limitAnchors,deadline,src,psrc,atlasCache,nodeLimit=70,sweeps=12}){
 const env={};
 const {solveCell,circ}=new Function("process",src.replace('const fs=require("fs");','').split("if(require.main===module)")[0]+"\nreturn {solveCell,circ};")({env});
 const price=new Function(psrc+"\nreturn priceCSP")(),unit=2**20;
 const done=new Set([...prior.filter(x=>["unsat","row-lower"].includes(x.status)).map(x=>x.anchor.join()),...finished.filter(x=>x.status==="unsat").map(x=>x.anchor.join())]);
 const out=[];let hits=0,miss=0;
 for(const d of rows){
  if(out.length>=limitAnchors||Date.now()>=deadline)break;
  const key=d.anchor.join();if(done.has(key))continue;
  const R=d.rows,grouped={},req=new Set(d.required_rows),rid=R.map(r=>r[3].join(",")),A=R.map(()=>[]),lab=R.map(r=>circ(r[3][0].replace(/[06]/g,"")));
  if(new Set(rid).size!==R.length||d.symbols.join()!=="0,6")throw Error("row ID");
  const em=new Map();
  R.forEach((r,i)=>{
    (grouped[lab[i]]??=[]).push(i);
    for(const j of r[2]){A[j].push(i);if(lab[i]!==lab[j])em.set([lab[i],lab[j]].sort().join(":"),1);}
  });
  const labs=Object.keys(grouped).sort(),edges=[...em.keys()].sort();
  const locals=labs.map(l=>{
   const ids=grouped[l],g={};
   const record=ids.slice().sort((i,j)=>rid[i].localeCompare(rid[j])).map(i=>{
    const [gid,cs,aa,pp]=R[i];if(gid>=0)(g[gid]??=[]).push(rid[i]);
    return [rid[i],cs,req.has(i),aa.filter(j=>lab[j]===l).map(j=>rid[j]).sort(),
      [...new Set(aa.filter(j=>lab[j]!==l).map(j=>[lab[j],R[j][3][0],R[j][1][0]].join(":")))].sort(),
      [...new Set(A[i].filter(j=>lab[j]!==l).map(j=>[lab[j],R[j][3].at(-1),R[j][1].at(-1)].join(":")))].sort()];
   });
   return {l,ids,k:JSON.stringify([l,record,Object.keys(g).map(i=>[d.groups[i],g[i]]).sort((a,b)=>JSON.stringify(a).localeCompare(JSON.stringify(b)))])};
  });
  const get=(i,t,cap)=>{
   const x=locals[i], cacheKey=x.k;
   const old=atlasCache.get(cacheKey);if(old&&(old[8].length>=t||cap<=old[9]&&t<=old[10])){hits++;return old;}
   miss++;env.HARUHI_PORT_TIERS=String(t);
   const r=[x.l,...solveCell(x.ids,R,lab,A,d,cap)];
   if(r[3]==="atlas"){
    // A completed prefix is safe to reuse; compare every shared tier.
    if(old&&(r[2]!==old[2]||[r[7],...r[8]].slice(0,1+Math.min(r[8].length,old[8].length)).some((s,k)=>JSON.stringify(s.slice().sort())!==JSON.stringify((k?old[8][k-1]:old[7]).slice().sort()))))throw Error("prefix differs");
    r[9]=cap;r[10]=t;
    if(!old||r[8].length>=old[8].length)atlasCache.set(cacheKey,r);
    else return old;
   }
   return r;
  };
  const atl=locals.map(({l},i)=>l==="12354"?get(i,2,3000000):l==="13452"?get(i,3,3000000):get(i,2,220000));
  const base=atl.reduce((s,r)=>s+r[2],0);
  if(atl.some(r=>r[3]!=="atlas")){out.push({anchor:d.anchor,base,status:"unmodeled",missing:atl.filter(r=>r[3]!=="atlas").map(r=>r.slice(0,4))});continue;}
  const model=()=>{
    const dict=edges.map(()=>new Map([["?",0],["",1]])),inEdge=labs.map(l=>edges.map((e,k)=>e.split(":").includes(l)?k:-1).filter(k=>k>=0));
    function id(k,v){const m=dict[k];if(!m.has(v))m.set(v,m.size);return m.get(v);}
    const cells=atl.map((r,i)=>{
      const tuples=[],cost=[],seen=new Set();
      const ci=inEdge[i],peer=ci.map(k=>edges[k].split(":").find(l=>l!==labs[i]));
      for(const [tier,full] of [r[7],...r[8]].entries()){
       if(tier+base>120)break;
       for(const s of full){
        const parts=peer.map(()=>[]);
        if(s)for(const p of s.split("|")){
         const [a,b]=p.split(":"),l=circ(a.replace(/[06]/g,"")),m=circ(b.replace(/[06]/g,""));
         if(l!==labs[i]&&m!==labs[i])throw Error("nonlocal signature");
         const k=peer.indexOf(l===labs[i]?m:l);if(k<0)throw Error("unknown peer");
         parts[k].push(p);
        }
        const ids=ci.map((e,k)=>id(e,parts[k].sort().join("|"))),key=ids.join();
        if(!seen.has(key)){seen.add(key);tuples.push(ids);cost.push(tier*unit);}
       }
      }
      return {tuples,cost,escape:r[8].length+1+base<=120?(r[8].length+1)*unit:null};
    });
    const es=edges.map((e,k)=>[...e.split(":").map(l=>labs.indexOf(l)),dict[k].size]);
    if(base>120)return {status:"unsat",nodes:0,rejected:1,depth:0,witness:null};
    const B=(120-base)*unit;
    const ans=price(es,cells,nodeLimit,sweeps,B);
    if(ans.status==="unsat"){
     const t=verifyPriceTree(es,cells,B,ans.certificate);
     if(!t.ok)throw Error("independent proof replay failed "+JSON.stringify(t.log));
     ans.independentNodes=t.verified;
     delete ans.certificate;
    }
    return ans;
  };
  const initialTiers=atl.map(r=>[r[0],r[8].length]);const trail=[];let result;
  for(let i=0;i<4;i++){
   result=model();
   const targets=result.witness?.local.flatMap(([c,r],i)=>r===null?[[i,c/unit]]:[])??[];
   const step={status:result.status,nodes:result.nodes,leaves:result.rejected,depth:result.depth,independentNodes:result.independentNodes,targets:targets.map(([i,t])=>[labs[i],t])};trail.push(step);
   if(result.status!=="relaxed"||!targets.length||Date.now()>=deadline||i===3)break;
   step.completed=[];
   for(const [k,t] of targets){
    const r=get(k,t,3000000);
    if(r[3]!== "atlas"||r[8].length<t)continue;
    step.completed.push([labs[k],t,r[8][t-1].length]);atl[k]=r;
   }
   if(!step.completed.length)break;
  }
  out.push({borrow:d.borrow,anchor:d.anchor,base,status:result.status,initialTiers,trail});
 }
 return {out,hits,miss,cache:atlasCache.size};
}

const expected=[
 [
  "1253460",
  3,
  [
   [
    "1253460",
    "2534610"
   ],
   [
    "1253460",
    "2534610",
    "5346120",
    "3461250"
   ]
  ]
 ],
 [
  "1325460",
  3,
  [
   [
    "1325460",
    "3254610"
   ],
   [
    "1325460",
    "3254610",
    "2546130",
    "5461320"
   ]
  ]
 ],
 [
  "1523460",
  3,
  [
   [
    "1523460",
    "5234610"
   ],
   [
    "1523460",
    "5234610",
    "2346150",
    "3461520"
   ]
  ]
 ],
 [
  "1543260",
  3,
  [
   [
    "1543260",
    "5432610"
   ],
   [
    "1543260",
    "5432610",
    "4326150",
    "3261540"
   ]
  ]
 ],
 [
  "6125340",
  3,
  [
   [
    "4612530",
    "6125340"
   ],
   [
    "5346120",
    "3461250",
    "4612530",
    "6125340"
   ]
  ]
 ],
 [
  "6132540",
  3,
  [
   [
    "2546130",
    "5461320",
    "4613250",
    "6132540"
   ],
   [
    "4613250",
    "6132540"
   ]
  ]
 ],
 [
  "6135240",
  3,
  [
   [
    "4613520",
    "6135240"
   ],
   [
    "5246130",
    "2461350",
    "4613520",
    "6135240"
   ]
  ]
 ],
 [
  "6153420",
  3,
  [
   [
    "2615340",
    "6153420"
   ],
   [
    "3426150",
    "4261530",
    "2615340",
    "6153420"
   ]
  ]
 ],
 [
  "6154320",
  3,
  [
   [
    "2615430",
    "6154320"
   ],
   [
    "4326150",
    "3261540",
    "2615430",
    "6154320"
   ]
  ]
 ]
];

function proveBatch(rows,atlasSource,filter=null){
 const e=expected.filter(([k])=>filter===null||filter===k);
 if(!e.length)throw Error("unknown borrow key");
 const want=new Set(e.flatMap(([k,,a])=>a.map(row=>k+":"+row.join(","))));
 const selected=rows.filter(x=>e.some(([k])=>k===x.borrow));
 if(selected.some(x=>x.mask!==8||String(x.symbols)!=="0,6"))throw Error("wrong scope");
 const actual=new Set(selected.map(x=>x.borrow+":"+x.anchor.join(",")));
 if(actual.size!==want.size||selected.length!==want.size||[...want].some(k=>!actual.has(k)))throw Error("literal anchor coverage mismatch");
 const ans=borrowBatch({rows:selected,prior:[],finished:[],limitAnchors:want.size,deadline:Infinity,
  src:atlasSource,psrc:priceCSP.toString(),atlasCache:new Map(),nodeLimit:75,sweeps:12});
 if(ans.out.length!==want.size||ans.out.some(a=>a.status!=="unsat"||!a.trail.at(-1)?.independentNodes||!a.initialTiers?.some(([c,t])=>c==="12354"&&t>=2)||!a.initialTiers?.some(([c,t])=>c==="13452"&&t>=3)))throw Error("not all anchored cases independently closed");
 return ans.out.map(a=>({borrow:a.borrow,anchor:a.anchor,search:a.trail.at(-1).nodes,verified:a.trail.at(-1).independentNodes}));
}

if(typeof require!=="undefined"&&require.main===module){
 const fs=require("node:fs"),path=require("node:path"),cp=require("node:child_process");
 if(process.argv.length>3)throw Error("usage: node verify-residual15-priced-two-anchors.js [borrow]");
 const focus=process.argv[2]??null;
 const e=expected.filter(([k])=>focus===null||focus===k);
 if(!e.length)throw Error("unknown borrow key");
 const g=cp.spawnSync(process.execPath,[path.join(__dirname,"verify-residual15-one-spare.js"),"8"],{
  env:{...process.env,HARUHI_ANCHOR_SCREEN:"1",HARUHI_ANCHOR_DUMP:"1",HARUHI_ANCHOR_DUMP_KEYS:e.map(([k])=>"0:6:"+k).join(",")},
  encoding:"utf8",maxBuffer:48*1024*1024
 });
 if(g.status!==0)throw Error("anchored generator failed");
 const rows=g.stderr.trim().split(/\r?\n/).map(s=>JSON.parse(s));
 const src=fs.readFileSync(path.join(__dirname,"verify-residual15-tier-ports.js"),"utf8");
 for(const x of proveBatch(rows,src,focus))console.log(JSON.stringify(x));
}
