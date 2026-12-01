"use strict";
const assert=require("node:assert/strict"),fs=require("node:fs"),crypto=require("node:crypto"),
      {spawnSync}=require("node:child_process"),path=require("node:path");
const [chain,out,bin,...requested]=process.argv.slice(2);
assert.ok(chain&&out&&bin, "usage: node verify-residual17-w102-seam-frame.js CHAINS NEW_ROLES BUILDER [seam literal incidence]");
assert.ok(!fs.existsSync(out),"the replay requires a fresh output directory");
assert.equal(crypto.createHash("sha256").update(fs.readFileSync(chain)).digest("hex"),
 "e024205c6b0946b0420afad03295db4b40cac180b3e715102512aa9d40c4b2a2");
const base={...process.env};
for(const flag of ["HARUHI_BUILD_SEAM_FRAME","HARUHI_BUILD_SEAM_INCIDENCE","HARUHI_COMPARE_PACKED",
                  "HARUHI_NO_ARITHMETIC_PRUNE","HARUHI_COUNT_ONLY"])delete base[flag];
const foot="1 151 151 3626496 295634";
for(const mode of ["packed",...(requested.length?requested:["seam","literal","incidence"])]){
 assert.ok(["packed","seam","literal","incidence"].includes(mode));
 let env={...base};
 if(mode!=="packed")env.HARUHI_COMPARE_PACKED="1";
 if(mode==="seam"||mode==="incidence")env.HARUHI_BUILD_SEAM_FRAME="1";
 if(mode==="incidence")env.HARUHI_BUILD_SEAM_INCIDENCE="1";
 const r=spawnSync(path.resolve(bin),[chain,out,mode==="literal"?"literal":"bits","1","5","-116","10"],
   {env,encoding:"utf8"});
 if(r.error)throw r.error;
 assert.equal(r.status,0,r.stderr);
 assert.equal(r.stdout.trim(),foot);
 console.log(mode+": "+foot);
}
assert.equal(crypto.createHash("sha256").update(fs.readFileSync(path.join(out,"1.bin"))).digest("hex"),
 "f8ef27b4af09bfe6257bff0c53f172ddc12037ef00446a6745687884f540b9e8");
console.log("Coarse role bytes match the sealed fixed-W102 control.");
