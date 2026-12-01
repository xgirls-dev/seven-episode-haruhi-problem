
function w96Descent(text,overlay){
 const raw=new Map(text.trim().split(/\r?\n/).map(l=>{
  const [s,t]=l.split(":");return [Number(s),t.trim().split(/\s+/).map(Number)];
 }));
 const old=(s,h)=>{
  const r=raw.get(s)?.[h];
  if(r===undefined)return Infinity;
  const v=overlay.combined[s]?.[h]??r-h-5*s;
  if(v>r-h-5*s)throw Error("bad inherited cap");
  return v;
 };
 const zerocap=raw.get(0);if(zerocap.length<38||zerocap.slice(0,38).some((r,h)=>r>5+2*h))throw Error('invalid constituent cap');
 const trim=[];
 for(const H of [36,37])for(let x=1;x<=5;x++){
  const c=old(10,H-x),least=34+x;
  const impossible=H===37&&x===1?true:least>c;
  if(!impossible)throw Error("nonfull end not excluded");
  trim.push({H,x,h:H-x,old:c,least,rule:H===37&&x===1?"new W96 cap":"pinned cap"});
 }
 const cfg=[];
 for(const H of [36,37])for(let v=36;v<=5+H;v++){
  const d=5+H-v,atMostOne=Math.floor(d/4)<=1;
  if(!atMostOne)throw Error("two singleton ends not excluded");
  cfg.push({H,V:v,shortfall:d,maxSingleRows:Math.floor(d/4),to:v-1});
 }
 function propagate(fresh){
  const A=[];
  for(let s=0;s<=12;s++){
   const hi=102-6*s,row=[];
   for(let h=0;h<=hi;h++){
    let r=Math.min(old(s,h)+h+5*s,Math.floor((720+h)/6));
    if(s===11&&h===36)r=Math.min(r,125);
    if(fresh&&s===10&&h===36)r=Math.min(r,120);
    for(let i=0;i<s;i++){
     const j=s-1-i;let max=-Infinity;
     for(let u=0;u<=h;u++)max=Math.max(max,(A[i][u]??Infinity)+(A[j][h-u]??Infinity));
     r=Math.min(r,max);
    }
    row.push(r);
   }
   A.push(row);
  }
  return A;
 }
 const before=propagate(false),after=propagate(true),drops=[];
 for(let s=0;s<after.length;s++)for(let h=0;h<after[s].length;h++){
  if(after[s][h]>before[s][h])throw Error("cap increases");
  if(after[s][h]<before[s][h])drops.push({s,h,weight:h+6*s,old:before[s][h]-h-5*s,new:after[s][h]-h-5*s});
 }
 return {w96Old:old(10,36),view:"max retained value",w96New:34,trim,descents:cfg,drops};
}

if(typeof module!=="undefined"){
 module.exports={w96Descent};
 if(require.main===module){
  const fs=require("node:fs"),crypto=require("node:crypto"),path=require("node:path");
  const {verifyW9096Coverage}=require("./verify-residual17-w90-w96-coverage.js");
  const read=n=>JSON.parse(fs.readFileSync(path.join(__dirname,n+".json"),"utf8"));
  const cap=fs.readFileSync(process.argv[2]),overlay=fs.readFileSync(path.join(__dirname,"defect17-sequence-cap-overlay.json"));
  const sha=b=>crypto.createHash("sha1").update("blob "+b.length).update(Buffer.from([0])).update(b).digest("hex");
  if(sha(cap)!=="7a586e78788179679737c6ffa961eb1e7fb00abb"||sha(overlay)!=="5f762859d927b38abf37bce60ad3496db5334872")
   throw Error("pinned source mismatch");
  if(verifyW9096Coverage(read).coverage.length!==16)throw Error("incomplete W96 basis");
  const r=w96Descent(cap.toString("utf8"),JSON.parse(overlay.toString("utf8")));
  if(JSON.stringify(r)!==JSON.stringify(read("residual17-w96-value-descent")))throw Error("certificate mismatch");
  console.log(JSON.stringify(r,null,2));
 }
}
