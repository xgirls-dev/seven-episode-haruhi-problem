"use strict";

function generate(D,P,near){
 const c0=D.trim().split(/\r?\n/).find(s=>s.startsWith("0:")).split(":")[1].trim().split(/\s+/).map(Number);
 const opts=[];
 for(let h=0;h<=42;h++)for(let d=h%2?2:0;d<=6;d++){const r=5+2*h-d;if(r<=c0[h])if(!(h%2))opts.push([h,r]);}
 const formal=c=>({groups:c.groups,entries:c.db.map(t=>[t.exit,t.es])});
 const a=near.makeCatalogue(c0,opts,true),b=near.makeCatalogue(c0,opts,false);
 if(JSON.stringify(formal(a))!==JSON.stringify(formal(b)))throw Error("template catalogues disagree");
 if(!a.db.length||a.db.length>8000)throw Error("wrong template count");
 const out=[];
 for(let k=0;k<=10;k++)out.push(Array.from({length:43},(_,h)=>P[k]?.[h]??-99999).join(" "));
 out.push(String(a.db.length));
 for(const g of a.groups)for(const i of g.ids){
  const t=a.db[i],d=5+2*g.h-g.l;
  if(d<0||d>6||(g.h%2&&d<2)||t.es[0]!=="0123456"||t.es.length!==6*g.l-g.h)throw Error("template resources");
  out.push([g.h,d,t.exit,t.es.length,...t.es].join(" "));
 }
 return out.join("\n")+"\n";
}
if(require.main===module){
 const fs=require("node:fs"),crypto=require("node:crypto"),screen=require("./screen-defect17-complements.js"),sat=require("./verify-residual17-max-link-kernels.js"),near=require("./verify-residual17-near-max-kernel.js"),overlay=require("./verify-defect17-sequence-cap-overlay.js");
 const [dPath,rPath,out]=process.argv.slice(2);
 if(!dPath||!rPath||!out)throw Error("usage: node INPUT.js capD.txt capD_r.txt output.txt");
 const D=screen.read(dPath,"7a586e78788179679737c6ffa961eb1e7fb00abb"),RX=screen.read(rPath,"11a13730ed6624e7c5708348976bcbb304bada02");
 const table=D.replace(/^R:.*$/m,RX.match(/^R:.*$/m)[0]),{combined}=overlay.deriveAll(table,D,screen,near,sat),{P}=screen.capRows(table);
 for(const [s,p]of Object.entries(combined))for(const [h,v]of Object.entries(p))P[s][h]=Math.min(P[s][h],+h+5*s+v);
 const data=generate(D,P,near);fs.writeFileSync(out,data);console.log(crypto.createHash("sha256").update(data).digest("hex"));
}
module.exports={generate};
