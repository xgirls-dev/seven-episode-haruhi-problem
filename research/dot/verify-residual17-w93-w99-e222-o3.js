const fs=require("node:fs"),crypto=require("node:crypto"),assert=require("node:assert/strict");
const read=(p,want)=>{const b=fs.readFileSync(p);assert.equal(crypto.createHash("sha1").update("blob "+b.length+"\0").update(b).digest("hex"),want);return b.toString("utf8")};
const path=require("node:path");
const solver=path.join(__dirname,"verify-residual17-w93-w99-o2-seven-ones.js");
read(solver,"5cc3de4e8d23e7a85087f2474828ab9b1e3d6a76");
const a=read(process.argv[2],"7a586e78788179679737c6ffa961eb1e7fb00abb");
const b=JSON.parse(read(path.join(__dirname,"defect17-sequence-cap-overlay.json"),"5f762859d927b38abf37bce60ad3496db5334872"));
const quota={e2:3,o3:1},options={reflection:"resource",orientedSuffix:true,capSuffix:true,segmentTrim:true};
const {solveW99Dual}=require(solver);
const one=(t)=>process.stdout.write(JSON.stringify(t)+"\n");
const inv=solveW99Dual(a,b,quota,{...options,listShards:true});
one({inventory:inv});
const tokens=process.argv.slice(3).map(Number);
let first;
for(const literal of [false,true]){
 const z=solveW99Dual(a,b,quota,{...options,...(tokens.length?{firstMarks:tokens}:{}),limit:3200000,literal});
 one({literal,tokens,z});
 if(z.truncated)process.exit(3);
 assert.equal(z.results.length,2);
 assert.ok(z.results.every(y=>y.complete===0));
 if(!literal)first=z;
 else assert.deepEqual(z,first);
}
