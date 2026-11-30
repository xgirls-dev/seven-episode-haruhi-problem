
const fs=require("fs");
function circ(w){let best=w;for(let i=1;i<w.length;i++){const t=w.slice(i)+w.slice(0,i);if(t<best)best=t;}return best;}
function cells(data,cap=150000){
 const R=data.rows,colors=new Set(data.symbols.map(String)),cell=p=>circ([...p].filter(c=>!colors.has(c)).join(""));
 const labels=R.map(r=>cell(r[3][0])),map=new Map(),ain=R.map(()=>[]);
 const groups=new Map();
 for(let i=0;i<R.length;i++){
  const [g,c,aa,pp]=R[i],lab=labels[i];if(pp.some(p=>cell(p)!==lab))throw Error("row crosses cell");
  if(!map.has(lab))map.set(lab,[]);map.get(lab).push(i);
  if(g>=0){if(groups.has(g)&&groups.get(g)!==lab)throw Error("group crosses cell");groups.set(g,lab);}
  for(const j of aa)ain[j].push(i);
 }
 if(map.size!==24)throw Error("cell count");
 
 const focus=process.env.HARUHI_PORT_CELL;
 if(focus&&!map.has(focus))throw Error("unknown target cell");
 return [...map].filter(([c])=>!focus||c===focus).sort((x,y)=>x[0].localeCompare(y[0])).map(([c,ids])=>[c,...solveCell(ids,R,labels,ain,data,cap)]);
}
function solveCell(ids,R,labels,ain,data,cap){
 const ci=new Map(),gi=new Map(),ii=new Map(ids.map((v,i)=>[v,i])),c0=labels[ids[0]];
 for(const i of ids){
  for(const c of R[i][1])if(!ci.has(c))ci.set(c,ci.size);
  const g=R[i][0];if(g>=0&&!gi.has(g))gi.set(g,gi.size);
 }
 const n=ci.size;if(n>30)throw Error("class mask");
 const lows=new Uint8Array(gi.size);for(const [g,i] of gi)lows[i]=data.groups[g];
 const required=new Set(data.required_rows||[]);
 const rs=ids.map((i,z)=>{
  const [g,cs,aa]=R[i];
  let mask=0;for(const c of cs)mask|=1<<ci.get(c);
  const out=[],inn=[],eo=new Set(),ei=new Set(),zo=new Map(),zi=new Map();
  for(const j of aa){
   if(labels[j]===c0)out.push(ii.get(j));
   else {eo.add(R[j][1][0]);zo.set(R[i][3].at(-1)+":"+R[j][3][0],labels[j]);}
  }
  for(const j of ain[i]){
   if(labels[j]===c0)inn.push(ii.get(j));
   else {ei.add(R[j][1].at(-1));zi.set(R[j][3].at(-1)+":"+R[i][3][0],labels[j]);}
  }
  if(eo.size>1||ei.size>1||zo.size>1||zi.size>1)throw Error("cross-port uniqueness");
  return {z,mask,size:cs.length,g:g<0?-1:gi.get(g),out,inn,eo:eo.size?[...eo][0]:-1,ei:ei.size?[...ei][0]:-1,must:required.has(i),zo:[...zo][0],zi:[...zi][0]};
 });
 const by=Array.from({length:n},()=>[]),full=(1<<n)-1;
 const bits=n0=>{let j=0;while(n0){n0&=n0-1;j++;}return j;};
 for(const r of rs)for(let c=0;c<n;c++)if(r.mask&(1<<c))by[c].push(r);
 for(const r of by)r.sort((a,b)=>b.size-a.size||a.z-b.z);
 const S=[],G=new Uint8Array(gi.size),W=new Uint8Array(rs.length);
 let base=0;
 for(const r of rs)if(r.must){if(base&r.mask)throw Error("bad fixed rows");S.push(r);W[r.z]=1;base|=r.mask;if(r.g>=0)G[r.g]++;}
 let enumeration=false,pathCalls=0,hitCap=false;
 const neighbors=[...new Set(rs.flatMap(r=>[r.zo?.[1],r.zi?.[1]].filter(Boolean)))];
 const fullSignatures=new Set();
 const signatures=Object.fromEntries(neighbors.map(c=>[c,new Set()]));
 function paths(){
  const usedIn=new Uint8Array(rs.length),next=new Int16Array(rs.length);next.fill(-1);
  const outs=new Set(),external=[];
  const s=S.slice().sort((a,b)=>(a.eo>=0)+a.out.filter(i=>W[i]).length-(b.eo>=0)-b.out.filter(i=>W[i]).length);
  function rec(k){
   if(enumeration&&++pathCalls>cap){hitCap=true;return false;}
   if(k===s.length){
    const ends=new Set();
    for(const q of s)if(!usedIn[q.z]){
     if(q.ei<0||ends.has(q.ei))return false;
     ends.add(q.ei);
    }
    if(enumeration){
     const used=Object.fromEntries(neighbors.map(c=>[c,[]]));
     for(const q of s)if(!usedIn[q.z])used[q.zi[1]].push(q.zi[0]);
     for(const z of external)used[z[1]].push(z[0]);
     for(const c of neighbors)signatures[c].add(used[c].sort().join("|"));
     fullSignatures.add(Object.values(used).flat().sort().join("|"));
     return false;
    }
    return true;
   }
   const r=s[k];
   if(r.eo>=0&&!outs.has(r.eo)){
    outs.add(r.eo);external.push(r.zo);
    if(rec(k+1))return true;
    external.pop();outs.delete(r.eo);
   }
   for(const j of r.out)if(W[j]&&!usedIn[j]){
    let z=j;while(z>=0&&z!==r.z)z=next[z];
    if(z===r.z)continue;
    next[r.z]=j;usedIn[j]=1;
    if(rec(k+1))return true;
    next[r.z]=-1;usedIn[j]=0;
   }
   return false;
  }
  return rec(0);
 }
 let nodes=0,enough=0, first=null;
 const additional=[];
 const more=+(process.env.HARUHI_PORT_TIERS||0);
 let known=Math.max(Math.ceil(n/6),[...lows].reduce((a,b)=>a+b,0),S.length);
 for(let b=known;b<=n;b++){
  function search(mask){
   if(++nodes>cap||hitCap)return -1;
   const rem=full^mask,left=b-S.length;
   if(bits(rem)>6*left)return 0;
   let need=0;for(let j=0;j<lows.length;j++)need+=Math.max(0,lows[j]-G[j]);
   if(need>left)return 0;
   for(const r of S){
    if(r.eo<0&&!r.out.some(j=>W[j]||!(rs[j].mask&mask)))return 0;
    if(r.ei<0&&!r.inn.some(j=>W[j]||!(rs[j].mask&mask)))return 0;
   }
   if(!rem){
    if(need||left)return 0;
    enough++;
    return paths()?1:0;
   }
   let v=null;
   for(let t=rem;t;t&=t-1){
    const c=31-Math.clz32(t&-t),a=by[c].filter(r=>!(r.mask&mask)&&bits(rem)-r.size<=6*(left-1));
    if(!a.length)return 0;
    if(v===null||a.length<v.length)v=a;
    if(v.length===1)break;
   }
   for(const r of v){
    S.push(r);W[r.z]=1;if(r.g>=0)G[r.g]++;
    const z=search(mask|r.mask);
    if(r.g>=0)G[r.g]--;S.pop();W[r.z]=0;
    if(z)return z;
   }
   return 0;
  }
  if(first){
   nodes=0;enough=0;pathCalls=0;hitCap=false;
   fullSignatures.clear();
   for(const x of Object.values(signatures))x.clear();
  }
  const test=search(base);
  if(test<0){
   if(first)break;
   return [n,b,"cap",nodes,enough];
  }
  if(test>0 || first){
   enumeration=true;
   const z=search(base);
   const complete=z>=0&&!hitCap;
   if(!first){
    first=[n,b,complete?"atlas":"atlas-cap",nodes,enough,Object.fromEntries(neighbors.map(c=>[c,[...signatures[c]]])),[...fullSignatures],additional];
    if(!complete)break;
   } else {
    if(!complete)break;
    additional.push([...fullSignatures]);
   }
   enumeration=false;
   if(b>=first[1]+more)break;
  }
 }
 return first??[n,n+1,"infeasible",nodes,enough];
}

function conflict(z){
 const cells=Object.fromEntries(z.map(r=>[r[0],r])),labels=Object.keys(cells),G={};const pairs=[];
 for(const a of labels)G[a]=[];
 function odd(c){let p=0;for(let i=0;i<c.length;i++)for(let j=i+1;j<c.length;j++)if(c[i]>c[j])p^=1;return p;}
 for(const a of labels)for(const b of labels)if(a<b&&cells[a][3]==="atlas"&&cells[b][3]==="atlas"){
  const x=cells[a][6],y=cells[b][6];
  if(!(b in x)&&!(a in y))continue;
  const h=new Set(x[b]??[""]);
  if(!(y[a]??[""]).some(v=>h.has(v))){
   if(odd(a)===odd(b))throw Error("not parity");
   G[odd(a)?b:a].push(odd(a)?a:b);
   pairs.push([a,b]);
  }
 }
 const M=new Map();
 function aug(a,seen){for(const b of G[a])if(!seen.has(b)){seen.add(b);if(!M.has(b)||aug(M.get(b),seen)){M.set(b,a);return true;}}return false;}
 for(const a of labels)if(!odd(a))aug(a,new Set());
 return {pairs,matching:[...M].map(([b,a])=>[a,b])};
}
if(require.main===module){
 (async()=>{let i=0;
 const rd=require("readline").createInterface({input:process.argv[2]==="-"?process.stdin:fs.createReadStream(process.argv[2]),crlfDelay:Infinity});
 for await (const line of rd){
  if(!line.trim())continue;
  const d=JSON.parse(line),z=cells(d,+(process.argv[3]||150000)),c=conflict(z);
  const L=z.reduce((n,r)=>n+r[2],0),tight=L+c.matching.length<=120;
  console.log(JSON.stringify([i++,d.symbols,d.borrow,d.anchor,d.bound,L,c,z.map(r=>tight?[...r.slice(0,6),r[7],r[8]||[]]:r.slice(0,6))]));
 }
 })().catch(e=>{console.error(e);process.exitCode=1;});
}
