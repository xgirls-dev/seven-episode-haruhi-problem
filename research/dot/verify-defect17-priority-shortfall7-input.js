"use strict";
const fs=require("node:fs"),assert=require("node:assert/strict"),crypto=require("node:crypto");
const prev=require("./verify-defect17-exact-shortfall.js"),scr=require("./screen-defect17-complements.js"),old=require("./defect17-shortfall-budget6.json");
const target=[[2,27],[2,29],[3,31],[4,31],[4,33],[5,32],[5,31],[5,33],[5,34],[5,35],[5,36],[5,37],[5,38],[5,39],[5,41]];
function generate(dPath,rPath,gridPath){
 const {D,scope}=prev.prepare(dPath,rPath),c=scr.capRows(D).cap[0];
 for(let h=0;h<=66;h++){
  assert.ok(c[h]<=5+2*h);
  if(h>42)assert.ok(c[h]<2*h-2);
 }
 const caps=Array.from({length:18},(_,s)=>Array.from({length:103},(_,h)=>scope.P[s]?.[h]??-1000));
 for(const [s,h,r,b]of old.drops){assert.equal(caps[s][h],r);caps[s][h]=b;}
 for(const [k,h]of target){
  const r=caps[k-1][h];
  assert.equal(5*k+2*h-r,7);assert.ok(h+6*(k-1)<=102&&6*r-h<=720);
 }
 const goals=caps.map(x=>x.join(" ")).join("\n")+"\n"+target.length+"\n"+target.map(x=>x.join(" ")).join("\n")+"\n";
 const H=Array.from({length:19},()=>Array.from({length:7},()=>new Set()));H[0][0].add(0);
 assert.equal(old.histogram.length,1796);
 for(const k of old.histogram.slice(1,-1)){
  const [a,h,d]=k.split("=")[0].split(":").map(Number);
  assert.ok(a>=1&&a<=18&&h>=0&&h+6*(a-1)<=102&&d>=0&&d<=6);
  H[a][d].add(h);
 }
 const sha=x=>crypto.createHash("sha256").update(x).digest("hex");
 const raw=fs.readFileSync(gridPath);
 assert.equal(sha(raw),"9e8566acdd54810ee1efb2bf4cc710a7163033b755bb5ecbb185f536aa603cd8");
 const templateH=new Set(raw.toString("utf8").trimEnd().split("\n").slice(12).map(l=>l.split(" ",2).map(Number)).filter(z=>z[1]===7).map(z=>z[0]));
 function possible(k,h){
  if(!k||h+6*(k-1)>102)return false;
  for(let i=1;i<k;i++)for(let d=1;d<=6;d++)for(const l of H[i][d])if(H[k-i][7-d].has(h-l))return true;
  for(let l=0;l<k;l++)for(const x of H[l][0])for(const t of templateH)if(H[k-l-1][0].has(h-x-t))return true;
  return false;
 }
 const lines=[];
 for(let k=0;k<=18;k++)for(let h=0;h<=102;h++)lines.push([...H[k].map(z=>+z.has(h)),+possible(k,h)].join(" "));
 const stitch=lines.join("\n")+"\n";
 assert.equal(sha(goals),"833ec2b85ecfbd9a1eb4451f77f7912ba5afc7439953f851b0111ce90a5bcf84");
 assert.equal(sha(stitch),"b34ce6493ff105bc94c3b10e8aeb16d6f8a8ab96d27bd658f7088cd7d80b415d");
 return {goals,stitch,target};
}
if(require.main===module){
 const [d,r,g,goal,pin]=process.argv.slice(2);assert.ok(d&&r&&g&&goal&&pin);
 const m=generate(d,r,g);
 fs.writeFileSync(goal,m.goals);fs.writeFileSync(pin,m.stitch);
}
module.exports={generate};
