"use strict";
const fs=require("node:fs"),os=require("node:os"),path=require("node:path"),assert=require("node:assert/strict");
const {spawnSync}=require("node:child_process");
const tmp=fs.mkdtempSync(path.join(os.tmpdir(),"har-frontier-"));
const full=path.join(tmp,"full"),input=path.join(tmp,"chain-data");
function run(bin,args,out){
 const fd=out?fs.openSync(out,"w"):null;
 try{
  let r;
  for(let i=0;i<7;i++){
   r=spawnSync(bin,args.map(String),{encoding:"utf8",maxBuffer:8*1024*1024,stdio:["ignore",fd??"pipe","pipe"]});
   if(r.error?.code!=="ETXTBSY"||i===6)break;
   Atomics.wait(new Int32Array(new SharedArrayBuffer(4)),0,0,50*(i+1));
  }
  if(r.error||r.status!==0)throw Error(r.error||r.stderr?.slice(0,1600)||(`failed ${bin}: ${r.status}/${r.signal}`));
  return r.stdout?.trim()||"";
 }finally{if(fd!==null)fs.closeSync(fd)}
}
function values(o){return o.split(/\s+/).map(Number)}
function choose(types,H,U){
 const out=[];
 function walk(i,u,e,k){
  out.push([u,e,k]);
  for(let j=i;j<types.length;j++){
   const [d,m]=types[j];
   if(u+d<=U&&e+m+k+1<=H)walk(j,u+d,e+m,k+1);
  }
 }
 walk(0,0,0,0);
 const uniq=new Map(out.map(x=>[x.join(":"),x]));
 return [...uniq.values()];
}
function conv(a,b,u){
 return a.map((_,i)=>Math.min(...Array.from({length:i+1},(_,j)=>a[j]+b[i-j])));
}
function windingControls(){
 const O=s=>s.slice(1,6)+s[0]+s[6],Q=s=>s.slice(1)+s[0],B=s=>s.slice(2,6)+s[1]+s[6]+s[0];
 const q="1234567", steps={o:O,q:Q,b:B};
 function apply(word){let s=q,seen=[];for(const x of word){seen.push(s);s=steps[x](s);}return [s,seen];}
 assert.equal(apply("ooooboooo")[0],apply("qqqqq")[0]);
 assert.equal(apply("oooooqooooo")[0],apply("qqqqqq")[0]);
 const cls=x=>{const i=x.indexOf("1");return x.slice(i)+x.slice(0,i)};
 for(const [word,len,n] of [["oooobooooqq",11,9],["oooooqoooooq",12,10]]){
  const [s,states]=apply(word);
  assert.equal(s,q);assert.equal(new Set(states).size,len);
  const old=new Set(states.map(cls));
  assert.equal(old.size,n);
  const seed1="6123457",seed2=word.includes("b")?"7123465":"7123456";
  const ring=(seed)=>{
   const seen=new Set();let s=seed;
   for(let i=0;i<6;i++){seen.add(cls(s));s=O(s);}
   assert.equal(s,seed);assert.equal(seen.size,6);return seen;
  };
  const a=ring(seed1),b=ring(seed2);
  assert([...a].some(x=>b.has(x)));
  assert([...old].every(x=>a.has(x)||b.has(x)));
 }
 const w=d=>d===0?0:d===1?4:5;
 const Z=[1,1,5];
 const intrinsic=Z.reduce((a,d)=>a+4+4*d-2*w(d),0);
 const unused=w(1)+w(1)+2*(w(1)+w(5)-4);
 assert.equal(intrinsic+unused,32);
 assert.equal(32-5,27);
}
windingControls();
try{
 const source={shapes:"verify-frontier-shapes",path:"verify-frontier-path",mix:"verify-frontier-mixed",exact:"verify-frontier-small-exact",marked:"verify-frontier-marked",shared:"verify-frontier-shared",closed:"verify-frontier-closed"};
 const bin={};
 const flags=(process.env.HARUHI_CXX_FLAGS||"").trim().split(/\s+/).filter(Boolean);
 for(const [k,v] of Object.entries(source)){
  bin[k]=path.join(tmp,k);
  run(process.env.CXX||"g++",["-O3","-std=c++20",...flags,path.join(__dirname,v+".cpp"),"-o",bin[k]]);
 }
 const args=process.argv.slice(2).map(Number);
 const targets=args.length?args:[13,14,15,16,17,18];
 for(const U of targets){
  assert(Number.isInteger(U)&&U>=13&&U<=18);
  const H=3*U-15;
  run(bin.shapes,[U,H],full);
  const rows=fs.readFileSync(full,"utf8").trim().split("\n").map(l=>l.split(" "));
  const bucket=new Map();
  for(const [ds,ms,word,closes] of rows){
   const d=+ds, e=2*d+(+ms);
   if(closes==="1"&&e<H){
    const k=d+":"+e;
    bucket.set(k,1+(bucket.get(k)||0));
    if(d===0&&e===0)assert.equal(word,"55555");
   }
  }
  const types=[...bucket.keys()].map(s=>s.split(":").map(Number)).filter(([d,e])=>d||e);
  for(const [d,e] of types)assert(d>0&&e>0);
  const multisets=choose(types,H,U);
  fs.writeFileSync(input,rows.map(r=>r.slice(0,3).join(" ")).join("\n")+"\n");
  console.log("U",U,"shape rows",rows.length,"cycle census",JSON.stringify([...bucket]),"multisets",multisets.length);
  let pathCalls=0,mixCases=0,fallback=0,pathFrontier=0,closureFallback=0;
  for(const [d,e,k] of multisets){
   for(let x=0;x<=H-e-k;x++){
    const params=[input,U,858,x+k,k,d,e],marked=U>=16&&d===0&&x<=1;
    let out=values(run(marked?bin.marked:bin.path,params));
    if(U>=16&&!marked&&out[5]<=out[4])out=values(run(bin.marked,params));
    assert.deepEqual(out.slice(0,5),[U-d,858,x+k,k,H-e-x-k]);
    if(out[5]<=out[4]&&U===18){
     assert.deepEqual([d,e,k,x,out[5]],[0,0,0,0,38]);
     pathFrontier++;
    }else assert(out[5]>out[4],JSON.stringify({U,d,e,k,x,out}));
    pathCalls++;
   }
  }
  const memo=new Map(), exactMemo=new Map();
  for(const [d,e,k] of multisets){
   for(let P=1;P<=Math.floor(H/6);P++)for(let b=0;b<=P;b++){
    const rem=U-d-7*b;if(rem<0)continue;
    for(let S=P+k;S<=H-5*P-27*b-e;S++){
     const E=H-S-5*P-27*b-e,X=S-P-k;
     if(U>=16){
      function table(cyclic){
       const id=[rem,E,X,cyclic].join(":");
       if(!memo.has(id)){
        const rows=run(bin.shared,[input,rem,E,X,cyclic]).split("\n").filter(Boolean).map(s=>s.split(":").map(Number));
        assert(rows.every(a=>a.length===3&&a.every(Number.isInteger)));
        memo.set(id,rows);
       }
       const a=memo.get(id);
       if(cyclic)assert(a.some(r=>r[0]===0&&r[1]===0&&r[2]===0));
       return a;
      }
      function accepts(closed){
       let m=new Map([["0:0",0]]);
       for(let i=0;i<=P-b;i++){
        const next=new Map();
        for(const [key,v] of m){const [u,r]=key.split(":").map(Number);
         for(const [du,rr,w] of (closed&&i!==0?closed:table(i!==0?1:0))){
          if(u+du>rem||r+rr>X||v+w>E)continue;
          const key=(u+du)+":"+(r+rr);
          next.set(key,Math.min(next.get(key)??Infinity,v+w));
         }
        }
        m=next;
       }
       return [...m.keys()].some(k=>k.startsWith(rem+":"));
      }
      if(accepts(null)){
       // A q-only winding can be replaced without changing U.
       // A B-winding lowers U; U<=17 has already been excluded.
       // It suffices to treat winding-free representatives here.
       assert(U===18&&P===1&&!b,JSON.stringify({U,d,e,k,P,b,S,E,X}));
       const closed=run(bin.closed,[input,rem,E,X,1]).split("\n").filter(Boolean).map(s=>s.split(":").map(Number));
       assert(closed.every(a=>a.length===3&&a.every(Number.isInteger)));
       assert(!accepts(closed),JSON.stringify({U,d,e,k,P,S,E,X,closed}));
       closureFallback++;
      }
      mixCases++;
      continue;
     }
     function get(cyclic){
      const id=[rem,E,X,cyclic].join(":");
      if(!memo.has(id))memo.set(id,values(run(bin.mix,[input,rem,E,X,cyclic])));
      const a=memo.get(id);
      assert(a.length===rem+1&&a.every(Number.isInteger));
      return a;
     }
     let a=get(0);
     if(P>b){
      const c=get(1);assert.equal(c[0],0);
      for(let i=0;i<P-b;i++)a=conv(a,c,rem);
     }
     if(a[rem]<=E){
      assert(E<=6,JSON.stringify({U,d,e,k,P,b,S,E,lower:a[rem]}));
      function getExact(cyclic){
       const id=[rem,E,X,cyclic].join(":");
       if(!exactMemo.has(id)){
        const raw=run(bin.exact,[input,E,X,cyclic,rem]);
        const costs=Array(rem+1).fill(9999);
        for(const row of raw.split("\n").filter(Boolean)){
         const [u,e,rep,bon,count]=row.split(":").map(Number);
         assert(Number.isInteger(u)&&u>=0&&u<=rem);
         costs[u]=Math.min(costs[u],e+5*count-bon);
        }
        if(cyclic)costs[0]=0;
        exactMemo.set(id,costs);
       }
       return exactMemo.get(id);
      }
      const firstLower=a[rem];
      a=getExact(0);
      for(let q=0;q<P-b;q++)a=conv(a,getExact(1),rem);
      assert(a[rem]>E,JSON.stringify({U,d,e,k,P,b,S,E,firstLower,exactLower:a[rem]}));
      fallback++;
      console.log("Exact local fallback",JSON.stringify({U,d,e,k,P,b,S,E,X,firstLower,exactLower:a[rem]}));
     }
     mixCases++;
    }
   }
  }
  if(U===18)assert.deepEqual([rows.length,multisets.length,pathCalls,pathFrontier,mixCases,memo.size,closureFallback],[1317928,17,199,1,260,509,2]);
  console.log(U===18?"Classified":"Excluded",U,"path checks",pathCalls,"mixed checks",mixCases,"table evaluations",memo.size,"fallback checks",fallback,"open cases",pathFrontier,"closure cuts",closureFallback);
 }
}finally{fs.rmSync(tmp,{recursive:true,force:true})}
