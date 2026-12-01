
const canon=q=>[...q].sort().join("+");
const val=t=>Number(t.slice(1));
const odd=t=>t[0]==="o"?1:0;
function profiles(total,parity){
 const types=[];
 for(let d=1;d<=total;d++){types.push("e"+d);if(d>=2)types.push("o"+d);}
 const result=[],q=[];
 function rec(i,left,p){
  if(left===0){if(p===parity)result.push(q.slice());return;}
  for(let j=i;j<types.length;j++){
   const t=types[j],d=val(t);if(d>left)break;
   q.push(t);rec(j,left-d,p^odd(t));q.pop();
  }
 }
 rec(0,total,0);
 if(new Set(result.map(canon)).size!==result.length)throw Error("duplicate profile");
 return result;
}

function verifyW9096Coverage(read){
 const key=q=>q.slice().sort().join("+"),typed=q=>Object.entries(q).flatMap(([x,n])=>{
  if(!/^([eo])[1-6]$/.test(x)||!Number.isInteger(n)||n<1)throw Error("invalid typed mark");
  return Array(n).fill(x);
 });
 const out=new Map();
 function mark(profile,proof){
  const k=key(profile);if(out.has(k))throw Error("duplicate quota "+k);
  out.set(k,proof);
 }
 function verifyPrefixes(x){
  if(x.truncated||x.complete||x.N!==11||x.H!==36||x.R!==121||x.depth[11]||x.depthAfterAll[10])
   throw Error("missing W96/W90 prefix proof");
  mark(typed(x.quota),"arithmetic-prefix");
 }
 const special=read("residual17-w96-single-mark");
 if(JSON.stringify({...special.bits,mode:null})!==JSON.stringify({...special.literal,mode:null}))throw Error("single mark modes disagree");
 const b=special.bits;
 if(b.truncated||b.complete||b.N!==11||b.H!==36||b.R!==121||b.byPosition.length!==11||
    b.byPosition.some((pos,i)=>pos.pos!==i||pos.partial||pos.depth[11]||(i<10&&pos.depth[10])))
   throw Error("single mark prefix scope");
 mark(["e6"],"arithmetic-prefix");
 for(const x of [...read("residual17-w96-two-odd"),...read("residual17-w96-even-two-mark"),
   ...read("residual17-w96-mixed-three-mark").scopes,read("residual17-w96-even-three-equal").scope,
   read("residual17-w96-even-four-mixed"),read("residual17-w96-even-four-balanced").scope])verifyPrefixes(x);
 const full=Array.from({length:8},(_,i)=>2*i).concat([64,66,68,70,72,74]);
 for(const [suffix,quota,tokens] of [["e21111",{e2:1,e1:4},full],["e111111",{e1:6},[0,2,4,6,8,10]]]){
  const e=read("residual17-w96-"+suffix),ref=key(typed(quota));
  const same=(a,b)=>JSON.stringify(a)===JSON.stringify(b);
  if(!same(e.inventory.firstTokens,tokens)||!same(e.shards.flatMap(s=>s.tokens).sort((a,b)=>a-b),tokens))
   throw Error("missing shard coverage");
  for(const s of e.shards){
   const r=s.result;
   if(r.truncated||r.H!==36||key(typed(r.quota))!==ref||r.results.length!==2||
      r.results.some((x,i)=>x.complete||x.size!==(10+i)||x.rows!==(116+5*i)||x.retainedWeight!==(90+6*i)||x.depth[x.size]))
    throw Error("direct-target scope");
  }
  mark(typed(quota),"direct targets");
 }
 const all=profiles(6,0).map(key).sort();
 if(all.length!==16||all.filter(x=>x.includes("o")).length!==5||
   out.size!==16||!all.every(x=>out.has(x)))throw Error("typed quota ledger is incomplete");
 return {targets:[{W:90,V:35,H:36,links:9,rows:116},{W:96,V:35,H:36,links:10,rows:121}],
  coverage:all.map(q=>[q,out.get(q)])};
}
if(typeof module!=="undefined"){
 module.exports={verifyW9096Coverage};
 if(require.main===module){
  const fs=require("node:fs"),path=require("node:path");
  const read=n=>JSON.parse(fs.readFileSync(path.join(__dirname,n+".json"),"utf8"));
  console.log(JSON.stringify(verifyW9096Coverage(read),null,2));
 }
}
