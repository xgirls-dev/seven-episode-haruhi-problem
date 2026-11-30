
"use strict";
const W100={H:34,L:124,N:12,capSum:128,shapes:38};
const W100parts={
 odd:{chains:12,prefixes:118091,deepest:9,atDepth:80},
 one:{chains:226,prefixes:217684,deepest:10,atDepth:16},
 four:{chains:18,prefixes:835610,deepest:10,atDepth:13844},
};
function checkW100(text,mode,tool){
 const want=W100parts[mode];if(!want)throw Error("expected odd, one, or four");
 const cap=text.trim().split(/\r?\n/).find(s=>s.startsWith("0:")).split(":")[1].trim().split(/\s+/).map(Number);
 if(cap.length<35||cap.some(x=>!Number.isSafeInteger(x)))throw Error("invalid cap table");
 const shapes=tool.shapeOptions(cap,W100),deficit=(h,l)=>5+2*h-l;
 if(shapes.some(([h,l])=>deficit(h,l)<0||h%2&&deficit(h,l)!==2))throw Error("slack envelope changed");
 const use=([h,l])=>{const d=deficit(h,l);return mode==="odd"?d===0||h%2===1:h%2===0&&(d===0||d===(mode==="one"?4:1));};
 const opts=shapes.filter(use),a=tool.makeCatalogue(cap,opts,true),b=tool.makeCatalogue(cap,opts,false);
 if(a.db.length!==want.chains||JSON.stringify(a.db.map(x=>x.es))!==JSON.stringify(b.db.map(x=>x.es)))throw Error("local literal mismatch");
 const x=tool.splice(a,true,W100),y=tool.splice(b,false,W100);
 if(JSON.stringify(x)!==JSON.stringify(y)||x.full!==0||x.depth.reduce((a,b)=>a+b,0)!==want.prefixes||x.depth[want.deepest]!==want.atDepth||x.depth.some((v,i)=>i>want.deepest&&v))throw Error("splice mismatch");
 return {mode,shapes:a.groups.map(g=>[g.h,g.l,g.ids.length]),chains:a.db.length,...x};
}
if(typeof require!=="undefined"&&require.main===module){
 const fs=require("node:fs"),crypto=require("node:crypto"),tool=require("./verify-residual17-near-max-kernel.js"),raw=fs.readFileSync(process.argv[2]);
 const id=crypto.createHash("sha1").update("blob "+raw.length+"\0").update(raw).digest("hex");
 if(id!=="7a586e78788179679737c6ffa961eb1e7fb00abb")throw Error("unexpected source table");
 for(const mode of process.argv[3]?[process.argv[3]]:Object.keys(W100parts))console.log(JSON.stringify(checkW100(raw.toString("utf8"),mode,tool)));
}
if(typeof module!=="undefined")module.exports={checkW100};
