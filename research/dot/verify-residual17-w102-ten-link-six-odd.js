"use strict";
function verifySixOdd(D,P,near,spliceQuota){
 const cap=D.trim().split(/\r?\n/).find(x=>x.startsWith("0:")).split(":")[1].trim().split(/\s+/).map(Number);
 const target={H:42,L:127,N:11};
 if(cap.length<=target.H)throw Error("missing zero-link cap");
 const shapes=[];
 for(let h=0;h<=target.H;h++){
  const d=h%2?2:0,l=5+2*h-d;
  if(cap[h]>l)throw Error("parity envelope");
  if(cap[h]===l)shapes.push([h,l]);
 }
 const a=near.makeCatalogue(cap,shapes,true),b=near.makeCatalogue(cap,shapes,false);
 const eq=(x,y)=>JSON.stringify(x)===JSON.stringify(y);
 if(!eq(a.db.map(t=>t.es),b.db.map(t=>t.es))||!eq(a.groups,b.groups))throw Error("literal catalogue");
 if(!eq(a.groups.map(g=>[g.h,g.l,g.ids.length]),[[0,5,1],[1,5,2],[2,9,1],[3,9,3],[4,13,1],[5,13,4]]))throw Error("shape catalogue");
 for(const c of [a,b])c.groups=c.groups.map(g=>({...g,d:g.h%2}));
 const flags={rows:P,ends:true,future:true,futureDP:true},init=Array(6).fill(1);
 const x=spliceQuota(a,true,target,init,flags),y=spliceQuota(b,false,target,init,flags);
 const key=t=>[t.depth,Object.entries(t.tails).sort(),t.intervalCuts,t.endCuts,t.futureCuts,t.suffixDPReject];
 for(const a of [x,y])if(a.limited||a.full||!eq(key(a),[[1,12,245,2252,7338,5891,785,0,0,0,0,0],[],[0,0,0,16,34,42,6,0,0,0,0,0],[0,0,0,0,0,0,0,0,0,0,0,0],[0,0,0,0,0,0,0,0,0,0,0,0],108]))throw Error("splice replay");
 return {nodes:x.nodes,depth:x.depth,full:x.full};
}
if(typeof require!=="undefined"&&require.main===module){
 const screen=require("./screen-defect17-complements.js"),sat=require("./verify-residual17-max-link-kernels.js"),near=require("./verify-residual17-near-max-kernel.js"),overlay=require("./verify-defect17-sequence-cap-overlay.js"),{spliceQuota}=require("./verify-residual17-w102-e3-shards.js");
 if(!process.argv[2]||!process.argv[3])throw Error("usage: node verify-residual17-w102-ten-link-six-odd.js capD.txt capD_r.txt");
 const D=screen.read(process.argv[2],"7a586e78788179679737c6ffa961eb1e7fb00abb"),RX=screen.read(process.argv[3],"11a13730ed6624e7c5708348976bcbb304bada02");
 const table=D.replace(/^R:.*$/m,RX.match(/^R:.*$/m)[0]),{combined}=overlay.deriveAll(table,D,screen,near,sat),{P}=screen.capRows(table);
 for(const [s,p]of Object.entries(combined))for(const [h,v]of Object.entries(p))P[s][h]=Math.min(P[s][h],+h+5*s+v);
 console.log(JSON.stringify(verifySixOdd(D,P,near,spliceQuota)));
}
if(typeof module!=="undefined")module.exports={verifySixOdd};
