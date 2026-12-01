"use strict";
const crypto=require("node:crypto"),assert=require("node:assert/strict");
const pre=require("./verify-defect17-exact-shortfall.js");
const d7=require("./verify-defect17-priority-shortfall7-input.js");
function generate(dPath,rPath,grid7Path){
const {D,near,scope}=pre.prepare(dPath,rPath);
const c0=require("./screen-defect17-complements.js").capRows(D).cap[0];
for(let h=43;h<=67;h++)assert.ok(c0[h]<2*h-3);
const low={drops:require("./defect17-priority-shortfall7-and-repairs.json").rowDrops};
const hlist=low.drops.map(([s,h,_,r])=>{assert.equal(s,4);assert.equal(25+2*h-r,8);return h;});
assert.deepEqual(hlist,[33,34,35,36,37,38,39,41]);
const loose=[];
for(let h=0;h<=41;h++)for(let d=0;d<=8;d++){const r=5+2*h-d;if(r>0&&r<=c0[h])loose.push({h,d,r});}
const R=Array.from({length:6},()=>Array(9).fill(0n));R[0][0]=1n;
const mask=(1n<<42n)-1n;
for(let k=1;k<=5;k++)for(let d=0;d<=8;d++)for(const q of loose)if(q.d<=d)R[k][d]=(R[k][d]|R[k-1][d-q.d]<<BigInt(q.h))&mask;
const opt=loose.filter(q=>hlist.some(h=>h>=q.h&&!!(R[4][8-q.d]&(1n<<BigInt(h-q.h)))));
assert.ok(opt.length&&opt.length<loose.length);
const opts=opt.map(q=>[q.h,q.r]);
const a=near.makeCatalogue(c0,opts,true),b=near.makeCatalogue(c0,opts,false),plain=x=>[x.groups,x.db.map(t=>[t.exit,t.es])];
assert.deepEqual(plain(a),plain(b));
const prior=require("./defect17-shortfall-budget6.json");
const cap=Array.from({length:18},(_,s)=>Array.from({length:103},(_,h)=>scope.P[s]?.[h]??-1000));
for(const [s,h,r,R]of prior.drops){assert.equal(cap[s][h],r);cap[s][h]=R;}
for(const [s,h,r,R]of low.drops){assert.equal(cap[s][h],r);cap[s][h]=R;}
const grid=cap.slice(0,11).map(r=>r.slice(0,43).join(" "));grid.push(String(a.db.length));
const nBy=Array(9).fill(0),eight=new Set();
for(const g of a.groups)for(const i of g.ids){
 const t=a.db[i],d=5+2*g.h-g.l;nBy[d]++;
 if(d===8)eight.add(g.h);
 assert.equal(t.es[0],"0123456");assert.equal(t.es.length,6*g.l-g.h);
 grid.push([g.h,d,t.exit,t.es.length,...t.es].join(" "));
}
const {stitch:stitch7}=d7.generate(dPath,rPath,grid7Path);
const sha=x=>crypto.createHash("sha256").update(x).digest("hex");
assert.equal(sha(stitch7),"b34ce6493ff105bc94c3b10e8aeb16d6f8a8ab96d27bd658f7088cd7d80b415d");
const m=stitch7.trimEnd().split("\n").map(row=>row.split(" ").map(Number));
assert.equal(m.length,19*103);
const at=(k,h,d)=>h>=0&&h<=102&&!!m[k*103+h][d];
function final(k,h){
 if(k===0||h+6*(k-1)>102)return 0;
 for(let l=1;l<k;l++)for(let j=1;j<=7;j++)for(let x=0;x<=h;x++)if(at(l,x,j)&&at(k-l,h-x,8-j))return 1;
 for(let l=0;l<k;l++)for(let x=0;x<=h;x++)if(at(l,x,0))for(const y of eight)if(at(k-l-1,h-x-y,0))return 1;
 return 0;
}
let S=[];
for(let k=0;k<=18;k++)for(let h=0;h<=102;h++){
 const a=m[k*103+h].slice();
 if(k===5&&hlist.includes(h))a[7]=0;
 a.push(final(k,h));
 S.push(a.join(" "));
}
const data={
 grid:grid.join("\n")+"\n",
 goals:[...cap.map(row=>row.join(" ")),String(hlist.length),...hlist.map(h=>"5 "+h)].join("\n")+"\n",
 stitch:S.join("\n")+"\n"
};
return {data,loose:loose.length,options:opts.length,templates:a.db.length,byDebt:nBy,sha:Object.fromEntries(Object.entries(data).map(([k,s])=>[k,sha(s)]))};
}
module.exports={generate};
