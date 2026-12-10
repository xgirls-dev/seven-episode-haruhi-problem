"use strict";
const fs = require("node:fs");
const path = require("node:path");
const assert = require("node:assert/strict");
const crypto = require("node:crypto");
const root = path.resolve(__dirname, "../..");
const rows = fs.readFileSync(path.join(__dirname,"DEPENDENCIES.tsv"),"utf8").trimEnd().split("\n").map(l=>l.split("\t"));
const expected = new Set([265, ...Array.from({length:226}, (_,i)=>457+i)]);
const scripts={};
for(const [id,rel,sha] of rows) {
  assert(expected.delete(+id), "unexpected or duplicate id "+id);
  assert(new RegExp("^certificates/C"+id+"-[a-z0-9-]+/verify\\.sh$").test(rel), rel);
  const script=fs.readFileSync(path.join(root,rel),"utf8");
  assert.equal(crypto.createHash("sha256").update(script).digest("hex"),sha,rel);
  scripts[id]=script;
}
assert.equal(expected.size,0);
assert(scripts[265].includes("K0.bank"));
delete scripts[265];
// All variable enumeration lines must be precisely the three scope filters.
function skeleton(s) {
  const lines=s.split("\n"),stop=lines.findIndex(l=>l.startsWith("sort -u z12."));
  assert(stop>=0,"no exact twelve-join projection");
  return lines.slice(0,stop).filter(l=>!/^#|^new=|^once\("for\(int j:next\)|^once\("int k=__builtin_ctzll/.test(l)).join("\n");
}
const common=skeleton(scripts[457]);
assert(common.includes("'$1%2==1 && $2<2 {print;exit}' K0.bank"));
assert(common.includes("= 0,1,2,3,4"));
for(const [id,s] of Object.entries(scripts)) {
  assert.equal(skeleton(s),common,"enumeration scaffold differs: "+id);
  assert(s.includes("./cover pure-cycles D12.paths 96 0 >D12.support"),"coverage budget: "+id);
  assert(s.includes('test "$(wc -l < D12.support)" -eq 0'),"nonempty ring support: "+id);
}
const audit = (a)=>{
const domain=[];for(let d=0;d<=24;d++)for(let l=0;l<=9;l++)if(!(d===0&&l>4)&&!((d&1)&&l<2))domain.push([d,l]);
const fn=(x)=>{x=x.replace(/z\[[ij]\]\.d|firstDeficit/g,"D").replace(/z\[[ij]\]\.l/g,"L");if(!/^[DLdk0-9 ()!<>=&|]+$/.test(x)||/(?:[^=!<>]|^)(?:=)(?![=])/.test(x))throw Error("bad expr "+x);return Function("D","L","d","k","return ("+x+")")};
const pred=(s)=>Array.from(s.matchAll(/if\((.+?)\)continue;/g),m=>fn(m[1]));
const rows=Object.entries(a).map(([n,s])=>{if(!s.includes("timeout 240s ./zero K0.bank 24 9 72 0 0 0 0 4 z12 4 0 4 1")||!s.includes(`'$3==12' >D12.paths`))throw Error("run scope "+n);
const fst=s.split("\n").find(l=>l.startsWith('new="for(int i:order)'));if(!fst)throw Error("no first "+n);
const other=s.split("\n").find(l=>l.startsWith('once("for(int j:next){",'))??"", corr=s.split("\n").find(l=>l.startsWith('once("int k=__builtin_ctzll(kMask);'))??"";
const f=pred(fst),j=pred(other),k=pred(corr);
if(f.length!==1||j.length!==(other.match(/continue;/g)?.length??0)||k.length!==(corr.match(/continue;/g)?.length??0))throw Error("missing condition "+n);
const first=(D,L)=>!f.some(g=>g(D,L,-1,-1));const later=(D,L,d)=>!j.some(g=>g(D,L,d,-1));
const c=(d,k0)=>!k.some(g=>g(-1,-1,d,k0));if(Array.from({length:11},(_,i)=>i+1).some(d=>Array.from({length:8},(_,k)=>k).some(k=>!c(d,k))))throw Error("later corridor "+n);
let max=1;for(let d=0;d<12;d++)if(domain.some(([D,L])=>!later(D,L,d)))max=d+2;
return {n:+n,first,later,c,max};});
if(rows.length!==226)throw Error("rows");
let states=0,leaves=0;const hits={};let fail;const dfs=(i,path,rows,cor,ds,ls)=>{states++;if(i>1){const match=rows.find(r=>r.max<i);if(match){leaves++;hits[match.n]=(hits[match.n]??0)+1;return;}}if(!rows.length||i>13){fail={path,cor,ds,ls};return;}for(const [D,L] of domain){if(i===1&&D>12||ds+D+(i===1?D:path[0][0])>24||ls+L>9)continue;
if(i===1&&(cor===1||cor===7)&&D===0&&L<=1){leaves++;hits[265]=(hits[265]??0)+1;continue;}
dfs(i+1,[...path,[D,L]],rows.filter(r=>i===1?r.first(D,L):r.later(D,L,i-2)),cor,ds+D,ls+L);if(fail)return;}};
for(let c=0;c<8&&!fail;c++)dfs(1,[],rows.filter(r=>r.c(0,c)),c,0,0);
return {states,leaves,certificatesUsed:Object.keys(hits).length,fail:fail??null,unused:rows.filter(r=>!hits[r.n]).map(r=>r.n)};
};
const result=audit(scripts);
assert.deepEqual(result,{states:65212,leaves:64780,certificatesUsed:227,fail:null,unused:[]});
console.log("C683: 65,212 prefix states; 64,780 covered terminal prefixes; no gap.");
