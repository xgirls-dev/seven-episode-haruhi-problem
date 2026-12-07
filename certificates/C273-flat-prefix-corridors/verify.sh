#!/usr/bin/env bash
set -euo pipefail
export LC_ALL=C
here=$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)
src=$(cd "$here/../../research/dot" && pwd)
(cd "$src"; sha256sum -c "$here/SOURCE-SHA256SUMS")
work=$(mktemp -d)
trap 'rm -rf -- "$work"' EXIT
"${CXX:-g++}" -O2 -std=c++20 "$src/verify-u22-shapes.cpp" -o "$work/shapes"
"$work/shapes" 0 1 | awk '{print $1,$2,$3}' | sort -u > "$work/words"
diff -u <(printf '%s\n' '0 0 55555' '0 1 5555') "$work/words"
node - "$src/verify-u22-ring.js" > "$work/js" <<'JS'
const {pathFrom}=require(process.argv[2]);
for(const w of ["55555","5555"]){
 for(let a=0;a<8;a++){
  const pair=[[-1,w],[a,"55555"]];
  const n=pathFrom(pair).ids.length;
  const m=Array.from({length:8},(_,b)=>pathFrom([...pair,[b,"55555"]]).ids.length);
  console.log([w,a,n,...m].join(" "));
 }
}
JS
python3 - > "$work/py" <<'PY'
from itertools import product
symbols="1234567"
initial=symbols[:6]
targets=[]
for rev in product(symbols,repeat=3):
    raw=initial+"".join(reversed(rev))
    y=raw[3:]
    if len(set(y))==6 and all(len(set(raw[i:i+6]))<6 and initial[i:]!=y[:6-i] for i in (1,2)):
        targets.append(tuple(int(c)-1 for c in y))
assert len(targets)==8
def chain(s,w):
    ans=[s]
    for i,c in enumerate(w):
        for _ in range(int(c)):
            s=s[1:6]+s[0]+s[6]
            ans.append(s)
        if i+1<len(w):
            s=s[2:6]+s[1]+s[0]+s[6]
            ans.append(s)
    return ans
def join(s,k):
    y="".join(s[i] for i in targets[k])
    return y+next(c for c in symbols if c not in y)
def count(states):
    return len({s[s.index("1"):]+s[:s.index("1")] for s in states})
expected={
    ("55555",0): [90,60,78,78,78,78,90,60],
    ("55555",6): [90,60,78,78,78,78,90,60],
    ("5555",0): [84,54,73,72,73,72,84,54],
    ("5555",6): [84,54,72,73,72,73,84,54],
}
for w in ("55555","5555"):
    first=chain(symbols,w)
    assert len(first)==count(first)==6*len(w)
    allowed=[]
    allowed_first=[]
    for a in range(8):
        pair=first+chain(join(first[-1],a),"55555")
        n=count(pair)
        m=[count(pair+chain(join(pair[-1],b),"55555")) for b in range(8)]
        print(w,a,n,*m)
        if n==len(first)+30:
            allowed_first.append(a)
            assert m==expected[w,a]
        allowed.extend((a,b) for b,x in enumerate(m) if x==len(first)+60)
    assert allowed_first==[0,6]
    assert allowed==[(0,0),(0,6),(6,0),(6,6)]
PY
diff -u "$work/js" "$work/py"
echo 'C273 verified: both joins are in corridors {0,6} for both starting words.'
