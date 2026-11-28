"use strict";
// Verify the finite search at U=17, q=B=0, as derived in README.md.
const shapeTable=function run(nmax,lossmax){
const P=s=>s?[...s].flatMap((a,i)=>P(s.slice(0,i)+s.slice(i+1)).map(x=>a+x)):[""],W=P("123456"),ix=new Map(W.map((x,i)=>[x,i])),O=W.map(x=>ix.get(x.slice(1)+x[0])),A=W.map(x=>ix.get(x.slice(2)+x[1]+x[0]));
const vs=new Uint8Array(720),steps=[],keep=[];let best=Array(nmax+1).fill(-1),calls=0;vs[0]=1;
function f(x,u,len){calls++;let v=x;const rem=[];for(let l=0;l<=5;l++){if(l&&vs[v])break;if(l){vs[v]=1;rem.push(v)}
const d=u+5-l;if(d<=nmax){best[d]=Math.max(best[d],len);const loss=4+2*d-len;if(loss<=lossmax)keep.push({deficit:d,n:len,loss,steps:[...steps,l],start:W[0],end:W[v],closes:A[v]===0});if(!vs[A[v]]){vs[A[v]]=1;steps.push(l);f(A[v],d,len+1);steps.pop();vs[A[v]]=0}}v=O[v]}for(const v of rem)vs[v]=0}
f(0,0,0);return {calls,best,keep};};
const searchPaths=function search(z,targetDef,targetLoss,maxD) {
const alpha="1234567",p=s=>s?[...s].flatMap((x,i)=>p(s.slice(0,i)+s.slice(i+1)).map(y=>x+y)):[""];
const classes=p("234567").map(t=>"1"+t),classBits=new Map;
classes.forEach((c,i)=>{for(let j=0;j<7;j++)classBits.set((c+c).slice(j,j+6),1n<<BigInt(i))});
const K=["231","237","312","317","321","327","371","372"],O=s=>s.slice(1)+s[0],A=s=>s.slice(2)+s[1]+s[0],start="123456";
const cache=z.map(()=>new Map);
function link(s,t){const a=s+[...alpha].find(x=>!s.includes(x));return (s+[...t].map(v=>a[+v-1]).join("")).slice(-6)}
function group(s,i){
 let r=cache[i].get(s);if(r)return r;
 let t=s,m=classBits.get(s);
 z[i].steps.forEach((d,j)=>{for(let k=0;k<d;k++){t=O(t);m|=classBits.get(t)}if(j+1<z[i].steps.length){t=A(t);m|=classBits.get(t)}});
 r={m,t,next:K.map(k=>link(t,k))};cache[i].set(s,r);return r
}
const compatibility=z.map((_,i)=>z.map((_,j)=>group(start,i).next.map((s,k)=>((group(start,i).m&group(s,j).m)===0n)?k:-1).filter(k=>k>=0)));
const paths=new Map,byD={},cur=[];let calls=0,tries=0;
function visit(s,id,u,l,D,mask){
 calls++;const g=group(s,id);mask|=g.m;
 if(u===targetDef&&l===targetLoss){byD[D]=(byD[D]||0)+1;const q=D+":"+mask.toString(16);if(!paths.has(q))paths.set(q,{D,mask:mask.toString(16),trace:cur.slice()});}
 if(D===maxD)return;
 for(let j=0;j<z.length;j++){const uu=u+z[j].deficit,ll=l+z[j].loss;
 if(uu>targetDef||ll>targetLoss)continue;
 for(const k of compatibility[id][j]){const v=g.next[k];tries++;if(mask&group(v,j).m)continue;
 cur.push([j,k]);visit(v,j,uu,ll,D+1,mask);cur.pop();}
 }
}
for(let i=0;i<z.length;i++){cur.push([i,-1]);visit(start,i,z[i].deficit,z[i].loss,0,0n);cur.pop()}
return {calls,tries,profiles:[...paths.values()],byD};
};
const {best,keep}=shapeTable(17,2);
const expected=[4,4,8,8,12,12,15,15,19,19,23,23,26,26,30,30,33,33];
if(best.join()!==expected.join())throw Error("Unexpected chain table");
if(keep.some(x=>x.loss<0 || (x.deficit%2===1 && x.loss<2)))throw Error("Loss/parity premise failed");
const shapes=keep.filter(x=>x.loss===0 || (x.loss===2&&x.deficit%2===1)).sort((a,b)=>a.loss-b.loss||a.deficit-b.deficit);
if(shapes.length!==12)throw Error("Unexpected shape count");
const {profiles,byD}=searchPaths(shapes,17,2,17);
const full=(1n<<720n)-1n, bit=s=>1n<<BigInt(s);
const perm=s=>s?[...s].flatMap((x,i)=>perm(s.slice(0,i)+s.slice(i+1)).map(t=>x+t)):[""];
const classes=perm("234567").map(x=>"1"+x),stateToClass=new Map;
classes.forEach((c,i)=>{for(let k=0;k<7;k++)stateToClass.set((c+c).slice(k,k+6),bit(i))});
const rings=new Set;
for(const s of stateToClass.keys()){
  let t=s,r=0n;
  for(let k=0;k<6;k++){r|=stateToClass.get(t);t=t.slice(1)+t[0]}
  rings.add(r)
}
if(rings.size!==840||profiles.length!==196)throw Error("Unexpected ring/profile count");
const pop=n=>{let count=0;while(n){n&=n-1n;count++}return count};
const failedByD={};
for(const {D,mask} of profiles){
  const path=BigInt("0x"+mask),miss=full^path,slots=103-6*D;
  if(pop(miss)!==5*slots)throw Error("Path count does not match zero-slack budget");
  let coverable=0n;
  for(const r of rings){const used=r&path;if((used&(used-1n))===0n)coverable|=r}
  if((miss&~coverable)===0n)throw Error("A profile passed the coverage filter");
  failedByD[D]=(failedByD[D]||0)+1;
}
console.log(JSON.stringify({shapeCount:shapes.length,pathSpellingsByD:byD,profiles:profiles.length,failedByD}));
