#!/usr/bin/env bash
# Replay C456 from the pinned source files in a full checkout.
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
new="for(int i:order){firstDeficit=z[i].d;if(firstDeficit!=0||z[i].l!=0)continue;dfs(0,i,z[i].d,z[i].l,0,Mask{},false);}"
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
once("int k=__builtin_ctzll(kMask);kMask&=kMask-1;","int k=__builtin_ctzll(kMask);kMask&=kMask-1;if(d==0&&k!=3)continue;")
Path("zero-sliced.cpp").write_text(s)
PY
python3 - <<'PREFIXCHECK'
#!/usr/bin/env python3
from itertools import product

START = "1234567"
RAW = START[:6]

def rotation_class(s):
    i = s.index("1")
    return s[i:] + s[:i]

def walk(word, s):
    yield s
    for i, run in enumerate(word):
        for _ in range(int(run)):
            s = s[1:6] + s[0] + s[6]
            yield s
        if i + 1 < len(word):
            s = s[2:6] + s[1] + s[0] + s[6]
            yield s

def targets():
    # Least-significant appended digit first matches the pinned enumerator.
    for rev in product(range(7), repeat=3):
        w = RAW + "".join(str(j + 1) for j in rev[::-1])
        t = w[3:]
        if len(set(t)) != 6:
            continue
        if any(len(set(w[i:i+6])) == 6 or RAW[i:] == t[:6-i]
               for i in (1, 2)):
            continue
        yield tuple(int(c) - 1 for c in t)

first = list(walk("55555", START))
assert len(set(map(rotation_class,first))) == len(first) == 30
groups = {}
ts = list(targets())
assert len(ts) == 8
for k, t in enumerate(ts):
    h = "".join(first[-1][i] for i in t)
    h += next(c for c in START if c not in h)
    key = frozenset(rotation_class(s.translate(str.maketrans(h, START))) for s in first)
    groups.setdefault(key, []).append(k)
assert list(groups.values()) == [[0,6],[1,7],[2,5],[3,4]], groups
print("First corridor normalized states: 0=6, 1=7, 2=5, 3=4.")
def jump(tail, k):
    stem = "".join(tail[i] for i in ts[k])
    return stem + next(c for c in START if c not in stem)
prefixes = {}
for k, m in product(range(8), repeat=2):
    second = list(walk("55555", jump(first[-1], k)))
    third = list(walk("55555", jump(second[-1], m)))
    joined = first + second + third
    if len(set(map(rotation_class, joined))) != 90:
        continue
    rename = str.maketrans(third[-1], START)
    prefixes[k,m] = frozenset(rotation_class(s.translate(rename)) for s in joined)
assert set(prefixes) == {(0,0),(0,6),(6,0),(6,6)}, prefixes.keys()
assert len(set(prefixes.values())) == 1
print("Three-flat corridor pairs share the same normalized 90-class state and tail.")
for k in (3,4):
    joined = first + list(walk("55555", jump(first[-1], k)))
    assert len(joined) == 60 and len(set(map(rotation_class, joined))) < 60, k
print("Both two-flat prefixes at first corridors 3 and 4 repeat a rotation class.")
PREFIXCHECK
compile zero-sliced.cpp zero
# 66 is solely the path enumeration depth cap (66/6=11).
# The physical ring budget uses the original base 96 below.
timeout 240s ./zero K0.bank 24 9 66 0 0 0 0 4 z10 4 0 4 1
sort -u z10.{0,1,2,3} | awk -F: '$3==11' >D11.paths
test "$(wc -l < D11.paths)" -eq 0
echo 'e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855  D11.paths' | sha256sum -c -
./cover pure-cycles D11.paths 96 0 >D11.support
test "$(wc -l < D11.support)" -eq 0
echo 'e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855  D11.support' | sha256sum -c -
fill_result=$(timeout 120s ./fill pure-cycles D11.support 96 0)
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
if len(seen)!=0: raise SystemExit("incorrect unique mask count")
if passed!=Path("D11.support").read_text().splitlines(): raise SystemExit("coverage implementations disagree")
PY
echo 'C456 verified: No class-disjoint exact-budget paths exist.'
