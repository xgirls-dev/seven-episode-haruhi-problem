const fs=require("fs");
const cat=new Map(JSON.parse(fs.readFileSync(process.argv[2])).map(r=>[r.key,r]));
const list=JSON.parse(fs.readFileSync(process.argv[3]));
const result=[];
for(const x of list){
 const g=cat.get(x.key);
 if(!g||x.R!==g.R)throw Error("mask identity");
 if(x.method!=="dual" || x.A){result.push(x);continue;}
 const Q=5040,E=10080,N=10081,src=10080,adj=Array.from({length:N},()=>[]);
 const W=new Map(x.W),add=(u,v,w)=>adj[u].push([v,w]);
 for(const [q,p,...cs] of g.rows)add(p+Q,q,cs.reduce((s,c)=>s-(W.get(c)??0),x.scale));
 for(const [p,q] of g.links)add(q,p+Q,0);
 for(const q of g.roots)add(q,src,-x.s);
 for(const p of g.terminals)add(src,p+Q,-x.t);
 const d=new Float64Array(N),inQ=new Uint8Array(N),fifo=new Int32Array(N+1);
 let rd=0,wr=0,ops=0;
 function push(i){inQ[i]=1;fifo[wr]=i;wr=(wr+1)%(N+1);}
 for(const q of g.starts)push(q);
 for(const p of g.ends)push(p+Q);
 push(src);
 while(rd!==wr){
   const u=fifo[rd];rd=(rd+1)%(N+1);inQ[u]=0;
   if(++ops>5000000)throw Error("bounded reconstruction exhausted "+x.key);
   for(const [v,w] of adj[u])if(d[u]+w<d[v]){d[v]=d[u]+w;if(!Number.isSafeInteger(d[v]))throw Error("unsafe integer");if(!inQ[v])push(v);}
 }
 const A=g.starts.map(q=>[q,d[q]-d[src]]).filter(([,v])=>v);
 const B=g.ends.map(p=>[p,d[src]-d[p+Q]]).filter(([,v])=>v);
 result.push({...x,A,B});
}
fs.writeFileSync(process.argv[4],JSON.stringify(result));

