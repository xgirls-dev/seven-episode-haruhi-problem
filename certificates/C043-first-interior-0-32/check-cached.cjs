"use strict";
const assert=require("node:assert/strict"),fs=require("node:fs"),crypto=require("node:crypto"),path=require("node:path");
const ABC="0123456";
const cls=p=>{const x=p.indexOf("0");return p.slice(x)+p.slice(0,x);};
const tau=p=>p.slice(1,-1)+p[0]+p.at(-1),inverse=p=>p.at(-1)+p.slice(0,-1);
const rename=(e,p)=>[...e].map(c=>p[+c]).join("");
function permutations(p,t,cb){if(!t){cb(p);return;}for(let j=0;j<t.length;j++)permutations(p+t[j],t.slice(0,j)+t.slice(j+1),cb);}
function weight(a,b){for(let j=1;j<=7;j++)if(a.slice(j)===b.slice(0,7-j))return j;}
function successors(a,w){const out=[];permutations(a.slice(w),a.slice(0,w),p=>{if(weight(a,p)!==w)throw Error("bad seam");out.push(p);});return out;}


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



const pins=["7a586e78788179679737c6ffa961eb1e7fb00abb","5f762859d927b38abf37bce60ad3496db5334872","95ba51bfeb074a4788b0d0eb085bd7ac720b812d"];
const files=[process.argv[2],path.join(__dirname,"defect17-sequence-cap-overlay.json"),path.join(__dirname,"defect17-shortfall-budget6.json")];
const [raw,ov,bd]=files.map((p,i)=>{
 const b=fs.readFileSync(p),got=crypto.createHash("sha1").update("blob "+b.length+"\x00").update(b).digest("hex");
 assert.equal(got,pins[i]);return b.toString("utf8");
});
const D=raw.trim().split(/\r?\n/).slice(0,10).map((l,i)=>{
 const [k,v]=l.split(":");assert.equal(Number(k),i);return v.trim().split(/\s+/).map(Number);
});
for(const [s,h,_,z] of JSON.parse(bd).drops)if(s<10)D[s][h]=Math.min(D[s][h],z);
for(const [i,t] of Object.entries(JSON.parse(ov).combined))if(+i<10)for(const [h,v]of Object.entries(t))D[i][h]=Math.min(D[i][h],v+ +h+5* +i);
const options=[];
for(const d of [0,3])for(let h=0;h<=48;h+=2){const r=5+2*h-d;if(r>=1&&r<=D[0][h])options.push([h,r]);}
const flat=x=>[x.groups,x.db.map(t=>[t.es,t.exit])];
const a=flat(makeCatalogue(D[0],options,true)),b=flat(makeCatalogue(D[0],options,false));
assert.deepEqual(a,b);
assert.deepEqual(a[0].map(g=>g.ids.length),[1,1,1,1,6,11,14,14,14,10,8,3]);


const hL=Number(process.argv[3]),hH=Number(process.argv[4]),limit=Number(process.argv[5]??2500000);
assert.ok(Number.isSafeInteger(limit)&&limit>=1);
const prof=[],hs=[0],rs=[0],hspec=[];
for(let light=0;light<10;light++)if(light!==1){
 const opt=Array.from({length:10},(_,i)=>i===1?[hH]:i===light?[hL]:[0,2,4]);
 const min=Array(11).fill(0),max=Array(11).fill(0);
 for(let i=9;i>=0;i--){min[i]=min[i+1]+opt[i][0];max[i]=max[i+1]+opt[i].at(-1);}
 function gen(i){
  if(i===10){assert.equal(hs[i],48);assert.equal(rs[i],128);prof.push([light,hspec.slice()]);return;}
  const d=i===1?15:i===light?3:0;
  for(const h of opt[i]){
   const H=hs[i]+h,r=5+2*h-d,R=rs[i]+r,rem=48-H;
   if(r<1||rem<min[i+1]||rem>max[i+1])continue;
   let ok=true;for(let j=0;j<=i;j++)if(R-rs[j]>D[i-j][H-hs[j]]){ok=false;break;}
   if(!ok)continue;hs[i+1]=H;rs[i+1]=R;hspec[i]=h;gen(i+1);
  }
 }
 gen(0);
}
const P=[],C=[],pi=new Map(),ci=new Map();permutations("",ABC,p=>{pi.set(p,P.length);P.push(p);});permutations("0","123456",p=>{ci.set(p,C.length);C.push(p);});
const bits=C.map((_,i)=>1n<<BigInt(i));
const S=P.map(p=>successors(p,4)), wide=new Map();
const prefix3=new Map();for(const q of P){const k=q.slice(0,3);if(!prefix3.has(k))prefix3.set(k,[]);prefix3.get(k).push(q);}
function literalNext(e){if(!wide.has(e))wide.set(e,(prefix3.get(e.slice(4))??[]).filter(q=>weight(e,q)===4));return wide.get(e);}
for(const x of P.slice(0,24))assert.deepEqual(S[pi.get(x)].slice().sort(),literalNext(x).slice().sort());
const catalogue=new Map(a[0].map(g=>[g.h+":"+g.l,g.ids]));
const db=a[1], tt=prof.map(([light,hs])=>hs.map((h,i)=>i===1?[]:catalogue.get(h+":"+(5+2*h-(i===light?3:0)))??[]));
const modeCache={bit:db.map(()=>new Map()),literal:db.map(()=>new Map())};
function place(id,q,mode){
 const k=pi.get(q),cache=modeCache[mode][id];if(cache.has(k))return cache.get(k);
 const [u,e]=db[id],classes=u.map(p=>ci.get(cls(rename(p,q)))),x=rename(e,q);
 assert.ok(classes.every(i=>i!==undefined));
 const z={classes,bits:classes.reduce((m,i)=>m|bits[i],0n),x};
 cache.set(k,z);
 return z;
}
function run(mode){
 let work=0,hit=false,joins=0,legal=0,rightCount=0;const out=new Map(),details=[];
 const mark=new Uint8Array(720),usedBits=(b,z)=>Boolean(b&z.bits);
 function one(profile){
  let n=0,from=work,old=rightCount;
  const ids=tt[profile];let left=null,blocks=null,leftFlags=null,lookup=null,all=0n;
  function dfs(i,e,b){
   if(++work>limit){hit=true;return;}
   if(i===10){
    rightCount++;
    if(process.env.RIGHT_ONLY==='1'){n++;return;}
    if(!left){left=[];for(const id of ids[0])for(const q of P)left.push(place(id,q,mode));}
    const r=mode==='bit'?b:mark.reduce((u,x,c)=>x?u|bits[c]:u,0n);
    if(mode==="bit"&&work+left.length<=limit){
     if(!blocks){blocks=C.map(()=>0n);leftFlags=left.map((_,j)=>1n<<BigInt(j));lookup=new Map(leftFlags.map((v,j)=>[v,j]));all=(1n<<BigInt(left.length))-1n;
      for(let j=0;j<left.length;j++)for(const c of left[j].classes)blocks[c]|=leftFlags[j];
     }
     let w=0n;for(let c=0;c<C.length;c++)if(r&bits[c])w|=blocks[c];
     let active=all&~w;
     while(active){const k=active&(-active),z=left[lookup.get(k)];assert.equal(r&z.bits,0n);const key=(r|z.bits).toString(16)+":"+z.x;out.set(key,(out.get(key)??0)+1);legal++;n++;active^=k;}
     work+=left.length;joins+=left.length;return;
    }
    for(const z of left){
     if(++work>limit){hit=true;return;}joins++;
     if(mode==="bit"?usedBits(b,z):z.classes.some(c=>mark[c]))continue;
     const key=(r|z.bits).toString(16)+":"+z.x;
     out.set(key,(out.get(key)??0)+1);legal++;n++;
    }return;
   }
   for(const id of ids[i])for(const q of (i===2?[ABC]:mode==="literal"?literalNext(e):S[pi.get(e)])){
    const z=place(id,q,mode);
    if(mode==="bit"){if(usedBits(b,z))continue;dfs(i+1,z.x,b|z.bits);}
    else{if(z.classes.some(c=>mark[c]))continue;for(const c of z.classes)mark[c]=1;dfs(i+1,z.x,0n);for(const c of z.classes)mark[c]=0;}
    if(hit)return;
   }
  }
  dfs(2,null,0n);
  details.push({profile,work:work-from,right:rightCount-old,placements:n});
 }
 for(let i=0;i<prof.length;i++){one(i);if(hit)break;}
 return {mode,work,hit,joins,legal,rightCount,details,out};
}
const p=run("bit"),q=run("literal"),out=[...p.out].sort();assert.ok(!p.hit&&!q.hit,"capped census");assert.deepEqual(out,[...q.out].sort());assert.deepEqual([p.work,p.hit,p.joins,p.legal,p.rightCount,p.details],[q.work,q.hit,q.joins,q.legal,q.rightCount,q.details]);
const expectedOutside=720-(6*(5+2*hH-15)-hH);
for(const [k]of out){let m=BigInt("0x"+k.split(":")[0]),n=0;while(m){m&=m-1n;n++;}assert.equal(n,expectedOutside);}
const result={pair:[hL,hH],profiles:prof,hit:p.hit,work:p.work,joinAttempts:p.joins,legal:p.legal,rightCount:p.rightCount,details:p.details,signatures:out.length,endpointY:ABC,records:out};
fs.writeFileSync("pilot.json",JSON.stringify(result));console.log(JSON.stringify({...result,records:undefined}));


