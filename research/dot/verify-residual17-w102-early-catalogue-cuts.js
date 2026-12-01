"use strict";
const fs=require("node:fs"),path=require("node:path"),assert=require("node:assert/strict"),
      crypto=require("node:crypto"),{spawnSync}=require("node:child_process");
const [proof,roles,chains,engine,...requested]=process.argv.slice(2);
assert.ok(proof&&roles&&chains&&engine,"usage: node verify-residual17-w102-early-catalogue-cuts.js CERT ROLE_DIR CHAINS JOIN [split ...]");
const m=JSON.parse(fs.readFileSync(proof,"utf8"));
assert.equal(m.family,"two-odd-max5");assert.equal(m.gap,5);
const ref={
  "-116":{
    1:{early:[1,151,151,210590,74055],join:[1,0,210590,151,53757,1702992,15972,15972,0,0]},
    2:{early:[2,12047,12019,1115374,486810],join:[2,0,1115374,12047,334589,116608992,291357,291357,0,0]},
    5:{early:[5,1853802,12640,1853802,1810972],join:[5,0,1853802,1853802,1030577,164175960,91344,91344,0,0]},
  },
  "-117":{
    5:{early:[5,1312190,8787,1312190,1291141],join:[5,0,1312190,1312190,722613,124817808,74319,74319,0,0]},
  },
};
assert.ok(Object.hasOwn(ref,m.step));
const cases=ref[m.step], splits=requested.length?requested.map(Number):Object.keys(cases).map(Number);
assert.ok(splits.length&&new Set(splits).size===splits.length&&splits.every(s=>Object.hasOwn(cases,s)));
const catalogueHash="e024205c6b0946b0420afad03295db4b40cac180b3e715102512aa9d40c4b2a2";
assert.equal(m.catalogue.sha256,catalogueHash);
async function hash(p) {
 let h=crypto.createHash("sha256");
 for await(const c of fs.createReadStream(p))h.update(c);
 return h.digest("hex");
}
async function main(){
 assert.equal(await hash(chains),catalogueHash);
 const base={...process.env};
 for(const k of Object.keys(base))if(k.startsWith("HARUHI_"))delete base[k];
 Object.assign(base,{HARUHI_DEFERRED_CATALOGUE:chains,HARUHI_DEFERRED_CATALOGUE_JOIN:"1",
                     HARUHI_FILL_LOAD_ROLES:"1",HARUHI_FILL_MIDPOINT:"1"});
 for(const s of splits){
  const info=m.roles.find(v=>v.counts[0]===s), input=path.join(roles,s+".bin");
  assert.ok(info);assert.equal(fs.statSync(input).size,info.bytes);assert.equal(await hash(input),info.sha256);
  const expect=m.joins.find(j=>j[0]===s);
  assert.ok(expect&&expect[8]===0&&expect[9]===0);
  for(const opt of [false,true]){
   const env=opt?{...base,HARUHI_EARLY_ENDPOINT_CAPS:"1",HARUHI_EARLY_MIDPOINT_DEBT:"1"}:base;
   const r=spawnSync(path.resolve(engine),[input,5,m.step,s,0,info.counts[4]].map(String),{env,encoding:"utf8"});
   if(r.error)throw r.error;
   assert.equal(r.status,0,r.stdout+"\n"+r.stderr);
   assert.equal(r.stdout.trim(),"JOIN "+(opt?cases[s].join:expect).join(" "));
   const tail=opt?["EARLY "+cases[s].early.join(" "),"catalogue 0 0"]:["catalogue 0 0"];
   assert.deepEqual(r.stderr.trim().split(/\r?\n/),tail);
   console.log(m.step,s,opt?"cut":"baseline",r.stdout.trim());
  }
 }
}
main().catch(e=>{console.error(e);process.exitCode=1});
