"use strict";
const fs=require("node:fs"), crypto=require("node:crypto"), assert=require("node:assert/strict");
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



const geometry=((flat,mode,depth,lim,useGrammar)=>{
 const [groups,templates]=flat, ABC="0123456", W=13;
 const p=[],ix=new Map(),ci=new Map();
 const permute=(s,r,f)=>{if(!r){f(s);return;}for(let j=0;j<r.length;j++)permute(s+r[j],r.slice(0,j)+r.slice(j+1),f);};
 permute("",ABC,u=>{ix.set(u,p.length);p.push(u);});permute("0","123456",u=>ci.set(u,ci.size));
 const cls=s=>{let j=s.indexOf("0");return s.slice(j)+s.slice(0,j);};
 const ren=(s,u)=>[...s].map(c=>u[+c]).join("");
 const fast=p.map(a=>{const x=[];permute(a.slice(4),a.slice(0,4),b=>{let k=1;while(a.slice(k)!==b.slice(0,7-k))k++;if(k!==4)throw Error("weight");x.push(ix.get(b));});if(x.length!==24)throw Error("permutations");return x;});
 const index=new Map();for(const [i,s] of p.entries()){const k=s.slice(0,3);if(!index.has(k))index.set(k,[]);index.get(k).push(i);}
 const slow=p.map(a=>index.get(a.slice(4)).filter(i=>{const b=p[i];for(let k=1;k<4;k++)if(a.slice(k)===b.slice(0,7-k))return false;return true;}));
 for(let k=0;k<p.length;k++)if(fast[k].slice().sort((a,b)=>a-b).join()!==slow[k].join())throw Error("seam census disagreement");
 const succ=fast;
 const bit=Array.from({length:720},(_,j)=>1n<<BigInt(j)),maps=templates.map(([es,ex])=>p.map(u=>{
   const a=es.map(s=>ci.get(cls(ren(s,u))));if(new Set(a).size!==es.length)throw Error("class");
   return {a,b:a.reduce((m,j)=>m|bit[j],0n),ex:ix.get(ren(ex,u))};
 }));
 const complete=new Map(),k=(n,s,last)=>n+":"+s+":"+last;
 function next(last,s){return last.length<3||[...last].reduce((x,d)=>x+ +d,s)<=6;}
 function can(n,s,last){
   if(s<0||s>2*n)return false;if(n===0)return s===0;
   const key=k(n,s,last);if(!complete.has(key)){let b=false;for(let j=0;j<3;j++)if(next(last,j)&&can(n-1,s-j,(last+j).slice(-3))){b=true;break;}complete.set(key,b);}
   return complete.get(key);
 }
 const by=Array(W+1).fill(0),masks=new Uint8Array(720),first=[],countByWord={},pair=Array.from({length:3},()=>Array(3).fill(0));let trials=0,truncated=false;
 for(let j=0;j<3;j++)for(let q=0;q<3;q++)for(const l of succ[maps[j][0].ex])if(!(maps[j][0].b & maps[q][l].b))pair[j][q]++;
 function dfs(d,s,last,used,ex,word){
   by[d]++;if(d===depth){countByWord[word]=(countByWord[word]??0)+1;if(first.length<4)first.push(word);return;}
   for(let j=0;j<3;j++){
    const end=(last+j).slice(-3);
    if(useGrammar&&(!next(last,j)||!can(W-d-1,s-j,end)))continue;
    for(const l of d?succ[ex]:[0]){
     if(++trials>lim){truncated=true;return;}
     const a=maps[j][l];
     if(mode==="literal"){
       if(a.a.some(x=>masks[x]))continue;
       for(const x of a.a)masks[x]=1;
       dfs(d+1,s-j,end,0n,a.ex,word+j);
       for(const x of a.a)masks[x]=0;
     }else{
       if(used & a.b)continue;
       dfs(d+1,s-j,end,used|a.b,a.ex,word+j);
     }
     if(truncated)return;
    }
   }
 }
 dfs(0,15,"",0n,0,"");
 return {by:by.slice(0,depth+1),trials,truncated,first,pair,countByWord};
});
function verify(raw){
 const D=raw.trim().split(/\r?\n/).slice(0,12).map((line,i)=>{
  const [tag,t]=line.split(":");assert.equal(Number(tag),i);
  const xs=t.trim().split(/\s+/).map(Number);assert.equal(xs.length,97);return xs;
 });
 const side=(s,h)=>{assert.ok(s>=0&&s<=11&&h+6*s<=96);return D[s][h];};
 const target=125,H=30,N=13,domains=[[0]];
 for(let i=1;i<N;i++)domains.push(Array.from({length:H+1},(_,j)=>j).filter(j=>side(i-1,j)+side(N-i-1,H-j)>=target));
 domains.push([H]);
 assert.ok(domains.every(d=>d.length&&d.every(h=>h%2===0)));
 for(let h=0;h<=H;h+=2){assert.ok(D[0][h]<=5+2*h);assert.equal(D[0][h]===5+2*h,h<=4);}
 const options=[[0,5],[2,9],[4,13]],flat=x=>[x.groups,x.db.map(t=>[t.es,t.exit])];
 const t=flat(makeCatalogue(D[0],options,true)),u=flat(makeCatalogue(D[0],options,false));
 assert.deepEqual(t,u);
 assert.deepEqual(t[0].map(g=>[g.h,g.l,g.ids.length]),[[0,5,1],[2,9,1],[4,13,1]]);
 const counts=[1,3,18,75,256,613,1293,2292,3172,4408,3776,736,400,0];
 const a=geometry(t,"bit",13,3200000,false),b=geometry(t,"literal",13,3200000,false);
 assert.deepEqual(a,b);assert.equal(a.truncated,false);assert.deepEqual(a.by,counts);assert.equal(a.trials,1227027);
 const targeted=geometry(t,"literal",13,3200000,true);
 assert.equal(targeted.truncated,false);assert.deepEqual(targeted.by,[1,3,18,75,248,429,789,636,96,0,0,0,0,0]);
 return {domains,catalogue:[1,1,1],unrestrictedSaturatedChainDepth:counts,fullTrials:a.trials,weight102Depth:targeted.by};
}
if(require.main===module){
 const buf=fs.readFileSync(process.argv[2]), blob=crypto.createHash("sha1").update("blob "+buf.length+"\x00").update(buf).digest("hex");
 assert.equal(blob,"7a586e78788179679737c6ffa961eb1e7fb00abb");
 console.log(JSON.stringify(verify(buf.toString("utf8"))));
}
module.exports=verify;
