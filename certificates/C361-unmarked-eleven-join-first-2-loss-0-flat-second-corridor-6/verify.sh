#!/usr/bin/env bash
# Replay C361 from the pinned source files in a full checkout.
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
compile "$src/verify-u24-bank9.cpp" bank9
./shapes 14 14 >halves.tsv
./bank9 halves.tsv >high.tsv
./shapes 19 9 >direct.tsv
diff -u <(awk '$1==19 {print $1,$2,$3}' direct.tsv | sort -u) <(grep '^19 ' high.tsv | sort -u)
{ awk '$1<=18 {print $1,$2,$3}' direct.tsv; cat high.tsv; } | awk '$1<=24 && $2<=9 && ($1%2==0 || $2<=7)' | sort -u >K0.bank
test "$(wc -l < K0.bank)" -eq 43779
echo 'db91aa5a8f62075c05f9a494d18a21beb3eb4f3fe290a3978889c38f8d88f512  K0.bank' | sha256sum -c -
test -z "$(awk '$1%2==1 && $2<2 {print;exit}' K0.bank)"
test "$(awk '$1==0 {print $2}' K0.bank | sort -nu | paste -sd, -)" = 0,1,2,3,4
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
new="for(int i:order){firstDeficit=z[i].d;if(firstDeficit!=2||z[i].l!=0)continue;dfs(0,i,z[i].d,z[i].l,0,Mask{},false);}"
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
   if(binsize[x][y]&&suffix[n-1][u-x][l-y])suffix[n][u][l]=true;
 cache.resize(cacheSize);""")
once(" for(int j:next){"," for(int j:next){if(d==0&&(z[j].d!=0||z[j].l!=0))continue;")
once("int k=__builtin_ctzll(kMask);kMask&=kMask-1;","int k=__builtin_ctzll(kMask);kMask&=kMask-1;if(d==0&&k!=6)continue;")
Path("zero-sliced.cpp").write_text(s)
PY
compile zero-sliced.cpp zero
# 66 is solely the path enumeration depth cap (66/6=11).
# The physical ring budget uses the original base 96 below.
# Prefix tickets partition independently of worker count.
check_shard(){
test "$(wc -l < D11.paths)" -eq "$1"
printf '%s  D11.paths\n' "$2" | sha256sum -c -
./cover pure-cycles D11.paths 96 0 >D11.support
test "$(wc -l < D11.support)" -eq 0
echo 'e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855  D11.support' | sha256sum -c -
fill_result=$(timeout 120s ./fill pure-cycles D11.support 96 0)
test "$fill_result" = ''
python3 - "$1" <<'PY'
import sys
from collections import Counter
from pathlib import Path
rows=[(int(k),int(h,16)) for k,h in map(str.split,Path("pure-cycles").read_text().splitlines())]
if Counter(k for k,_ in rows)!={0:840,1:504,2:1260}: raise SystemExit("wrong cycle catalogue")
rings=[m for k,m in rows if k==0]
if len(set(rings))!=840 or any(m.bit_count()!=6 or m>>720 for m in rings): raise SystemExit("invalid ordinary rings")
full=(1<<720)-1
seen=set()
passed=[]
for row in Path("D11.paths").read_text().splitlines():
    f,k,d,h=row.split(":")
    p=int(h,16)
    if (f,k,d)!=("0","0","11") or p>>720 or p.bit_count()!=570 or p in seen:
        raise SystemExit("invalid path mask")
    seen.add(p)
    cover=p
    for r in rings:
        if (p&r).bit_count()<=1:
            cover|=r
    if cover==full: passed.append(row)
if len(seen)!=int(sys.argv[1]): raise SystemExit("incorrect unique mask count")
if passed!=Path("D11.support").read_text().splitlines(): raise SystemExit("coverage implementations disagree")
PY
}
while read -r mod shard count digest; do
  timeout 300s ./zero K0.bank 24 9 66 0 0 0 0 "$mod" z10 4 "$shard" 1 1
  sort -u "z10.$shard" | awk -F: '$3==11' >D11.paths
  check_shard "$count" "$digest"
done <<'SHARDS'
8 0 45 183aabd694173f4db0cc3b10c36b816815ab2ff8c0895cb5f537d340f066e68e
8 1 164 6b1d9babb9661b52a4bfbe7ae0e91ea0a94e5dd5254c5f11d01f6905749d70d2
8 2 159 8b9109fb781c5ce10d98bc4d95c3c4665bc6b1a29f2025a925b867d725d201c0
8 3 93 e3d7a426e2255385f484faba96660ade792dcb58062ceb950c965b790f75d7e9
8 4 41 d03c151590659b007fc58ee94586633c70aae8de6fd0a4f08cd571cfd8cf13f6
8 5 58 93e2e3a21b477cb172184fbd07acc2bd37d3f4c6da18532278746d6a57513d60
8 6 119 5bbee67fa489a39584c71fff6cb2d8ef27406b11604f02a261bd023ed39b7177
8 7 60 a695816ca36bf1baa41f74b709220b123b9ed5b2312dead97e9ab91a2782997c
SHARDS
echo 'C361 verified: all eight batches for first corridor 6 fail ordinary-ring coverage.'
