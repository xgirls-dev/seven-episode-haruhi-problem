#!/usr/bin/env bash
# Replay C167 from the pinned source files in a full checkout.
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
test "$(awk '$1==0 {print $2}' K0.bank | sort -nu | paste -sd, -)" = 0,1,2,3,4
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
printf '%s\n'  'db91aa5a8f62075c05f9a494d18a21beb3eb4f3fe290a3978889c38f8d88f512  K0.bank'  '2f31575e43bd9082bde504600d47b9d3212835bb0cefab4f5bef1661e2fec5f6  pure-cycles' | sha256sum -c -
python3 - <<'PY_SYMMETRY'
from itertools import permutations
from pathlib import Path
def rc(p):
    i=p.index('0')
    return p[i:]+p[:i]
def swap(p):
    return p.translate(str.maketrans('56','65'))
def distinct(p):
    return len(p)==len(set(p))
p='0123456'
prefix={rc(p)}
for j,digit in enumerate('55555'):
    for _ in range(int(digit)):
        p=p[1:6]+p[0]+p[6]
        prefix.add(rc(p))
    if j<4:
        p=''.join(p[i] for i in [2,3,4,5,1,0,6])
        prefix.add(rc(p))
assert p=='5401236' and len(prefix)==30 and {rc(swap(w)) for w in prefix}==prefix
start='012345'
targets=[]
for n in range(7**3):
    w=start+''.join(str((n//(7**i))%7) for i in range(3))
    t=w[3:]
    if distinct(t) and all(not distinct(w[i:i+6]) and start[i:]!=t[:6-i] for i in range(1,3)):
        q=''.join(p[int(i)] for i in t)
        targets.append(q+next(c for c in p if c not in q))
assert len(targets)==8 and targets[0]!=targets[6] and swap(targets[0])==targets[6] and swap(targets[6])==targets[0]
classes=list(dict.fromkeys(rc(''.join(w)) for w in permutations('0123456')))
index={w:i for i,w in enumerate(classes)}
pi=[index[rc(swap(w))] for w in classes]
assert len(pi)==720 and all(pi[pi[i]]==i for i in range(720))
rings={int(h,16) for k,h in map(str.split,Path('pure-cycles').read_text().splitlines()) if k=='0'}
assert len(rings)==840
assert all(sum(1<<pi[i] for i in range(720) if (m>>i)&1) in rings for m in rings)
print('Corridors 0 and 6 have relabelled continuations and identical fill feasibility.')
PY_SYMMETRY
python3 - "$src/verify-u24-pure-zero-tight.cpp" <<'PY'
from pathlib import Path
import sys
s=Path(sys.argv[1]).read_text()
old="for(int i:order){firstDeficit=z[i].d;dfs(0,i,z[i].d,z[i].l,0,Mask{},false);}"
if s.count(old)!=1: raise SystemExit("unexpected starting-chain loop")
new="for(int i:order){firstDeficit=z[i].d;if(firstDeficit!=0 || z[i].l!=0)continue;dfs(0,i,z[i].d,z[i].l,0,Mask{},false);}"
needle="int k=__builtin_ctzll(kMask);kMask&=kMask-1;"
if s.count(needle)!=1: raise SystemExit("unexpected first-join filter target")
s=s.replace(needle,needle+"if(d==0 && k!=0)continue;")
n2="for(int j:next){"
if s.count(n2)!=1: raise SystemExit("unexpected second-chain filter target")
s=s.replace(n2,n2+"if(d==0 && (z[j].d!=0 || z[j].l!=0))continue;if(d==1 && (z[j].d!=0 || z[j].l!=0))continue;if(d==2 && (z[j].d!=0 || z[j].l!=0))continue;if(d==3 && (z[j].d<4 || z[j].d>7))continue;")
Path("zero-sliced.cpp").write_text(s.replace(old,new))
PY
compile zero-sliced.cpp zero
# 48 is solely the path enumeration depth cap (48/6=8).
# The physical ring budget uses the original base 96 below.
# With one shard, ticket % jobs is always zero, so the split guard rejects nothing.
timeout 240s ./zero K0.bank 24 9 48 0 0 0 0 1 z8 3 0 1 1
sort -u z8.0 | awk -F: '$3==8' >D8.paths
test "$(wc -l < D8.paths)" -eq 0
echo 'e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855  D8.paths' | sha256sum -c -
./cover pure-cycles D8.paths 96 0 >D8.support
test "$(wc -l < D8.support)" -eq 0
echo 'e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855  D8.support' | sha256sum -c -
fill_result=$(timeout 120s ./fill pure-cycles D8.support 96 0)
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
for row in Path("D8.paths").read_text().splitlines():
    f,k,d,h=row.split(":")
    p=int(h,16)
    if (f,k,d)!=("0","0","8") or p>>720 or p.bit_count()!=480 or p in seen:
        raise SystemExit("invalid path mask")
    seen.add(p)
    cover=p
    for r in rings:
        if (p&r).bit_count()<=1:
            cover|=r
    if cover==full: passed.append(row)
if len(seen)!=0: raise SystemExit("incorrect unique mask count")
if passed!=Path("D8.support").read_text().splitlines(): raise SystemExit("coverage implementations disagree")
PY
echo 'C167 verified: first deficit and loss 0, corridors 0 and 6 with the first four chains at deficit and loss 0 and fifth deficit 4–7, yield no path in the scoped eight-join case.'
