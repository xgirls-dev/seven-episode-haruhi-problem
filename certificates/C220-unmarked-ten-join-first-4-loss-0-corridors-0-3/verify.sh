#!/usr/bin/env bash
# Replay C220 from the pinned source files in a full checkout.
set -euo pipefail
export LC_ALL=C
here=$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)
src=$(cd "$here/../../research/dot" && pwd)
(cd "$src"; sha256sum -c "$here/SOURCE-SHA256SUMS")
work=$(mktemp -d)
trap 'rm -rf -- "$work"' EXIT
cd "$work"
compile(){ "${CXX:-g++}" -O3 -std=c++20 "$1" -o "$2"; }
compile "$src/verify-u22-shapes.cpp" shapes
compile "$src/verify-u22-cover.cpp" cover
compile "$src/verify-u22-fill.cpp" fill
./shapes 20 9 | awk '{print $1,$2,$3}' | sort -u >K0.bank
test "$(wc -l < K0.bank)" -eq 69729
echo '962f063bc1ead307ec277170d1d679938089235633a4f8329dec0e72a6a8210f  K0.bank' | sha256sum -c -
test -z "$(awk '$1%2==1 && $2<2 {print;exit}' K0.bank)"
node - "$src/verify-u22-ring.js" <<'NODE' >pure-cycles
const assert=require("node:assert/strict");
const {rings,rotors,pathFrom}=require(process.argv[2]);
function* perms(s,p=""){if(!s)yield p;else for(let i=0;i<s.length;i++)yield* perms(s.slice(0,i)+s.slice(i+1),p+s[i]);}
const mask=g=>g.reduce((m,i)=>m|1n<<BigInt(i),0n).toString(16);
const extra=new Set([...perms("1234567")].map(s=>mask(pathFrom([[-1,"3555355535553555"]],s).ids)));
assert.equal(extra.size,1260);
for(const [k,seq] of [[0,rings.map(mask)],[1,rotors.map(mask)],[2,extra]])for(const m of seq)console.log(k,m);
NODE
printf '%s\n'  '2f31575e43bd9082bde504600d47b9d3212835bb0cefab4f5bef1661e2fec5f6  pure-cycles' | sha256sum -c -
python3 - "$src/verify-u24-pure-zero-tight.cpp" <<'PY'
from pathlib import Path
import sys
s=Path(sys.argv[1]).read_text()
old="for(int i:order){firstDeficit=z[i].d;dfs(0,i,z[i].d,z[i].l,0,Mask{},false);}"
if s.count(old)!=1: raise SystemExit("unexpected starting-chain loop")
new="for(int i:order){firstDeficit=z[i].d;if(firstDeficit!=4 || z[i].l!=0)continue;dfs(0,i,z[i].d,z[i].l,0,Mask{},false);}"
s=s.replace(old,new)
def once(a,b):
    global s
    assert s.count(a)==1,a
    s=s.replace(a,b)
once("int minChain[32][12];","int minChain[32][12]; bool suffix[17][25][10];")
once("if(((U-u)&1)&&L-l<2)return;","if(!suffix[depthLimit-d][U-u][L-l] || (((U-u)&1)&&L-l<2))return;")
once("if(minChain[U-a][L-b]>=remaining", "if(!suffix[remaining-1][U-a][L-b] || minChain[U-a][L-b]>=remaining")
once(" cache.resize(cacheSize);", """ suffix[0][0][0]=true;
 for(int n=1;n<=depthLimit;n++)for(int u=0;u<=U;u++)for(int l=0;l<=L;l++)
  for(int x=0;x<=u;x++)for(int y=0;y<=l;y++)
   if(binsize[x][y]&&(n>1||x>=4)&&suffix[n-1][u-x][l-y])suffix[n][u][l]=true;
 cache.resize(cacheSize);""")
once("int k=__builtin_ctzll(kMask);kMask&=kMask-1;", "int k=__builtin_ctzll(kMask);kMask&=kMask-1;if(d==0&&k>3)continue;")
Path("zero-sliced.cpp").write_text(s)
PY
compile zero-sliced.cpp zero
# 60 is solely the path enumeration depth cap (60/6=10).
# The physical ring budget uses the original base 96 below.
timeout 240s ./zero K0.bank 24 9 60 0 0 0 0 4 z10 3 0 4 1
sort -u z10.{0,1,2,3} | awk -F: '$3==10' >D10.paths
test "$(wc -l < D10.paths)" -eq 281
echo '7fc80c2dff06c7637bd7c1fcada998c238e6548694e028a5f57717b7011c65d6  D10.paths' | sha256sum -c -
./cover pure-cycles D10.paths 96 0 >D10.support
test "$(wc -l < D10.support)" -eq 0
echo 'e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855  D10.support' | sha256sum -c -
fill_result=$(timeout 120s ./fill pure-cycles D10.support 96 0)
test "$fill_result" = ''
python3 - <<'PY'
from collections import Counter
from pathlib import Path
rows=[(int(k),int(h,16)) for k,h in map(str.split,Path("pure-cycles").read_text().splitlines())]
if Counter(k for k,_ in rows)!={0:840,1:504,2:1260}: raise SystemExit("wrong cycle catalogue")
rings=[m for k,m in rows if k==0]
if len(set(rings))!=840 or any(m.bit_count()!=6 or m>>720 for m in rings): raise SystemExit("invalid ordinary rings")
full=(1<<720)-1
seen=set()
passed=[]
for row in Path("D10.paths").read_text().splitlines():
    f,k,d,h=row.split(":")
    p=int(h,16)
    if (f,k,d)!=("0","0","10") or p>>720 or p.bit_count()!=540 or p in seen:
        raise SystemExit("invalid path mask")
    seen.add(p)
    cover=p
    for r in rings:
        if (p&r).bit_count()<=1:
            cover|=r
    if cover==full: passed.append(row)
if len(seen)!=281: raise SystemExit("incorrect unique mask count")
if passed!=Path("D10.support").read_text().splitlines(): raise SystemExit("coverage implementations disagree")
PY
echo 'C220 verified: all 281 path masks in the canonical D=10 first-deficit 4 loss 0 corridors 0–3 slice fail completion.'
