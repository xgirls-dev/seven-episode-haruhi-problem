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
const assert=require("node:assert/strict");
const {pathFrom,corridorCatalogue}=require(process.argv[2]);
const a=[[-1,"5555"],[0,"55555"]], b=[[-1,"5555"],[6,"55555"]];
const x=pathFrom(a), y=pathFrom(b);
assert.deepEqual([x.tail,y.tail],["6412357","7412356"]);
const key=p=>p.ids.slice().sort((i,j)=>i-j).join(",");
assert.equal(x.ids.length,54);assert.equal(key(x),key(y));
const ends=corridorCatalogue().to.slice(0,8).map(v=>v.map(i=>i+1).join(""));
const mate=ends.map(s=>ends.indexOf(s.replace(/[17]/g,c=>c==="1"?"7":"1")));
assert.deepEqual(mate,[6,7,5,4,3,2,0,1]);
console.log(x.tail+" "+y.tail+" "+x.ids.length);
for(let i=0;i<8;i++){
  const j=mate[i];
  const u=pathFrom([...a,[i,"0"]]),w=pathFrom([...b,[j,"0"]]);
  assert.equal(u.tail,w.tail);assert.equal(key(u),key(w));
  const m=pathFrom([...a,[i,"55555"]]),n=pathFrom([...b,[j,"55555"]]);
  assert.equal(m.tail,n.tail);assert.equal(key(m),key(n));
  console.log([i,j,u.tail,m.tail,m.ids.length].join(" "));
}
JS
python3 - > "$work/py" <<'PY'
from itertools import product
labels="1234567"
initial=labels[:6]
targets=[]
for rev in product(labels,repeat=3):
    z=initial+"".join(reversed(rev))
    y=z[3:]
    if len(set(y))==6 and all(len(set(z[i:i+6]))<6 and initial[i:]!=y[:6-i] for i in (1,2)):
        targets.append(y)
assert len(targets)==8
mate=[targets.index(t.translate(str.maketrans("17","71"))) for t in targets]
assert mate==[6,7,5,4,3,2,0,1]
def jump(s,k):
    y="".join(s[int(i)-1] for i in targets[k])
    return y+next(c for c in labels if c not in y)
def chain(s,n):
    out=[s]
    for i in range(n):
        for _ in range(5):
            s=s[1:6]+s[0]+s[6]
            out.append(s)
        if i+1<n:
            s=s[2:6]+s[1]+s[0]+s[6]
            out.append(s)
    return out
def classes(path):
    return {s[s.index("1"):]+s[:s.index("1")] for s in path}
first=chain(labels,4)
a=first+chain(jump(first[-1],0),5)
b=first+chain(jump(first[-1],6),5)
assert len(a)==len(b)==len(classes(a))==len(classes(b))==54
assert classes(a)==classes(b)
assert (a[-1],b[-1])==("6412357","7412356")
print(a[-1],b[-1],len(classes(a)))
for i,j in enumerate(mate):
    u,w=jump(a[-1],i),jump(b[-1],j)
    assert u==w and classes(a+[u])==classes(b+[w])
    m,n=chain(u,5),chain(w,5)
    assert m[-1]==n[-1] and classes(a+m)==classes(b+n)
    print(i,j,u,m[-1],len(classes(a+m)))
PY
diff -u "$work/js" "$work/py"
cat "$work/py"
echo 'C279 verified: paired second joins synchronize both flat-second-chain prefixes.'
