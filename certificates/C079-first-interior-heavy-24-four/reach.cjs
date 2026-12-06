const fs=require('node:fs'),a=require('node:assert/strict');
const D=JSON.parse(fs.readFileSync(process.argv[2]??'pilot.json'));
a.ok([6,8].includes(D.pair[0])&&D.pair[1]===24);a.equal(D.hit,false);a.equal(D.endpointY,'0123456');const ROWS=2*D.pair[1]-10, OUTSIDE=720-(6*ROWS-D.pair[1]);
function perm(s,l,f){if(!l){f(s);return;}for(let i=0;i<l.length;i++)perm(s+l[i],l.slice(0,i)+l.slice(i+1),f);}
const p=[],c=[],ix=new Map(),ci=new Map(),abc='0123456',cls=s=>{const i=s.indexOf('0');return s.slice(i)+s.slice(0,i);},ren=(s,q)=>[...s].map(v=>q[+v]).join(''),inv=s=>s.at(-1)+s.slice(0,-1),tau=s=>s.slice(1,-1)+s[0]+s.at(-1);
function w(x,y){for(let i=1;i<=7;i++)if(x.slice(i)===y.slice(0,7-i))return i;}
perm('',abc,x=>{ix.set(x,p.length);p.push(x);});perm('0','123456',x=>{ci.set(x,c.length);c.push(x);});
const bits=c.map((_,i)=>1n<<BigInt(i)),cl=p.map(x=>ci.get(cls(x))),out=p.map(()=>[]),inn=p.map(()=>[]),Q=[];
for(let i=0;i<p.length;i++){
 const x=inv(p[i]),j=ix.get(tau(p[i]));if(w(x,abc)===4)Q.push(i);out[i].push(j);inn[j].push(i);
 perm(x.slice(3),x.slice(0,3),y=>{const j=ix.get(y);a.equal(w(x,y),3);if(cl[i]!==cl[j]){out[i].push(j);inn[j].push(i);}});
}
a.equal(Q.length,24);
const group=[],roots=new Set(Q);perm('012','3456',q=>{
 const map=p.map(x=>ix.get(ren(x,q))),m=c.map(x=>ci.get(cls(ren(x,q))));
 for(let i=0;i<p.length;i++){
  a.equal(m[cl[i]],cl[map[i]]);a.equal(roots.has(i),roots.has(map[i]));
  a.deepEqual(out[i].map(j=>map[j]).sort((x,y)=>x-y),out[map[i]].slice().sort((x,y)=>x-y));
 }
 group.push([q,m.map(i=>i>>>5),m.map(i=>1<<(i&31))]);
});
const reps=new Map(),raw=new Set(),exits=new Set(),byMask=new Map();
for(const [k,n] of D.records){
 a.ok(!raw.has(k)&&Number.isSafeInteger(n)&&n>0);raw.add(k);
 const [s,x]=k.split(':');a.ok(ix.has(x));const suffix=x.slice(4);
 if(!exits.has(x)){a.deepEqual(p.filter(y=>w(x,y)===4),p.filter(y=>y.startsWith(suffix)));exits.add(x);}
 if(!byMask.has(s))byMask.set(s,[]);
 byMask.get(s).push([suffix,n]);
}
const words=new Uint32Array(23), padded=new Array(23);
for(const [s,rows] of byMask){
 const m=BigInt('0x'+s),ids=[];
 for(let i=0;i<c.length;i++)if(m&bits[i])ids.push(i);
 a.equal(ids.length,OUTSIDE);
 const best=new Array(rows.length);
 for(const [q,moveWords,moveBits] of group){
  words.fill(0);
  for(const j of ids)words[moveWords[j]]|=moveBits[j];
  let top=words.length-1;while(!words[top])top--;
  padded[0]=words[top].toString(16);
  for(let w=top-1;w>=0;w--)padded[top-w]=words[w].toString(16).padStart(8,'0');
  const b=padded.slice(0,top+1).join('');
  for(let i=0;i<rows.length;i++){
   const r=b+':'+ren(rows[i][0],q);
   if(best[i]===undefined||r<best[i])best[i]=r;
  }
 }
 best.forEach((k,i)=>reps.set(k,(reps.get(k)??0)+rows[i][1]));
}
const suffixEndpoints=new Map();
for(let i=0;i<p.length;i++){
 const t=p[i].slice(0,3);
 if(!suffixEndpoints.has(t))suffixEndpoints.set(t,[]);
 suffixEndpoints.get(t).push(i);
}
a.equal(suffixEndpoints.size,210);
const closed=[],open=[],queue=new Uint16Array(p.length);
const clMask=Uint8Array.from({length:c.length},()=>0);
const left=new Uint8Array(p.length),right=new Uint8Array(p.length);
const hit=new Uint8Array(c.length);
function spread(starts,g,seen){
 seen.fill(0);let n=0;
 for(const i of starts)if(clMask[cl[i]]){seen[i]=1;queue[n++]=i;}
 for(let k=0;k<n;k++)for(const j of g[queue[k]])if(clMask[cl[j]]&&!seen[j]){seen[j]=1;queue[n++]=j;}
}
let previous;
for(const [key,count] of [...reps].sort()){
 const [mask,suffix]=key.split(':'),R=ROWS,T=suffixEndpoints.get(suffix);a.equal(T.length,24);
 if(mask!==previous){
  const m=BigInt('0x'+mask);
  for(let j=0;j<c.length;j++)clMask[j]=!(m&bits[j]);
  spread(Q,inn,right);previous=mask;
 }
 spread(T,out,left);hit.fill(0);
 for(let i=0;i<p.length;i++)if(left[i]&&right[i])hit[cl[i]]=1;
 const missing=clMask.findIndex((v,j)=>v&&!hit[j]);
 const liveQ=Q.filter(i=>left[i]&&clMask[cl[i]]),liveT=T.filter(i=>right[i]&&clMask[cl[i]]);
 const g={key,mask,suffix,count,R,roots:liveQ,terminals:liveT};
 if(missing>=0)closed.push({...g,missing});else open.push(g);
}
const count=x=>[x.length,x.reduce((s,r)=>s+r.count,0)];
a.equal(count(closed)[1]+count(open)[1],D.legal);
const r={pair:D.pair,raw:D.records.length,orbits:reps.size,closed,open};
fs.writeFileSync('reach.json',JSON.stringify(r));console.log(JSON.stringify({pair:r.pair,raw:r.raw,orbits:r.orbits,closed:count(closed),open:count(open),q:Q.length}));
