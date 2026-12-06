#!/usr/bin/env bash
# Replay C102 from the pinned source files in a full checkout.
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
compile "$src/verify-u24-bank9.cpp" bank9
compile "$src/verify-u22-cover.cpp" cover
compile "$src/verify-u22-fill.cpp" fill
./shapes 14 14 >halves.tsv
./bank9 halves.tsv >high.tsv
./shapes 19 9 >direct.tsv
diff -u <(awk '$1==19 {print $1,$2,$3}' direct.tsv | sort -u) <(grep '^19 ' high.tsv | sort -u)
{ awk '$1<=18 {print $1,$2,$3}' direct.tsv; cat high.tsv; } |
  awk '$2<=9 && ($1%2==0 || $2<=7)' | sort -u >K0.bank
test "$(wc -l < K0.bank)" -eq 43779
node - "$src/verify-u22-ring.js" <<'NODE' >pure-cycles
const assert=require("node:assert/strict");
const {rings,rotors,pathFrom}=require(process.argv[2]);
function* perms(s,p=""){if(!s)yield p;else for(let i=0;i<s.length;i++)yield* perms(s.slice(0,i)+s.slice(i+1),p+s[i]);}
const mask=g=>g.reduce((m,i)=>m|1n<<BigInt(i),0n).toString(16);
const extra=new Set([...perms("1234567")].map(s=>mask(pathFrom([[-1,"3555355535553555"]],s).ids)));
assert.equal(extra.size,1260);
for(const [k,seq] of [[0,rings.map(mask)],[1,rotors.map(mask)],[2,extra]])for(const m of seq)console.log(k,m);
NODE
printf '%s\n'  'db91aa5a8f62075c05f9a494d18a21beb3eb4f3fe290a3978889c38f8d88f512  K0.bank'  '2f31575e43bd9082bde504600d47b9d3212835bb0cefab4f5bef1661e2fec5f6  pure-cycles' | sha256sum -c -
python3 - "$src/verify-u24-pure-zero-tight.cpp" <<'PY'
from pathlib import Path
import sys
s=Path(sys.argv[1]).read_text()
old="for(int i:order){firstDeficit=z[i].d;dfs(0,i,z[i].d,z[i].l,0,Mask{},false);}"
if s.count(old)!=1: raise SystemExit("unexpected starting-chain loop")
new="for(int i:order){firstDeficit=z[i].d;if(firstDeficit<4||firstDeficit>5)continue;dfs(0,i,z[i].d,z[i].l,0,Mask{},false);}"
Path("zero-sliced.cpp").write_text(s.replace(old,new))
PY
compile zero-sliced.cpp zero
# 36 is solely the path enumeration depth cap (36/6=6).
# The physical ring budget uses the original base 96 below.
timeout 240s ./zero K0.bank 24 9 36 0 0 0 0 4 z6 3 0 4 1
sort -u z6.{0,1,2,3} | awk -F: '$3==6' >D6.paths
test "$(wc -l < D6.paths)" -eq 114232
echo '6de6359510d1573f7c9fffa4778d5519a38a784a0e64c16c1af7cd6ab85d99d2  D6.paths' | sha256sum -c -
./cover pure-cycles D6.paths 96 0 >D6.support
test "$(wc -l < D6.support)" -eq 6
echo '873a48ed4dd602eebc49782b40ce4983968875b5d7262bf102f08b644dffc553  D6.support' | sha256sum -c -
test "$(timeout 120s ./fill pure-cycles D6.support 96 0)" = '0 6 19 5'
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
for row in Path("D6.paths").read_text().splitlines():
    f,k,d,h=row.split(":")
    p=int(h,16)
    if (f,k,d)!=("0","0","6") or p>>720 or p.bit_count()!=420 or p in seen:
        raise SystemExit("invalid path mask")
    seen.add(p)
    cover=p
    for r in rings:
        if (p&r).bit_count()<=1:
            cover|=r
    if cover==full: passed.append(row)
if len(seen)!=114232: raise SystemExit("incorrect unique mask count")
if passed!=Path("D6.support").read_text().splitlines(): raise SystemExit("coverage implementations disagree")
PY
echo 'C102 verified: all 114232 path masks in the canonical D=6 first-deficit 4..5 slice fail exact completion.'
