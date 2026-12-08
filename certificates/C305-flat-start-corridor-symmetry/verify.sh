#!/usr/bin/env bash
set -euo pipefail
export LC_ALL=C
here=$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)
src=$(cd "$here/../../research/dot" && pwd)
(cd "$src"; sha256sum -c "$here/SOURCE-SHA256SUMS")
work=$(mktemp -d)
trap 'rm -rf -- "$work"' EXIT
"${CXX:-g++}" -O2 -std=c++20 "$src/verify-u22-shapes.cpp" -o "$work/shapes"
"$work/shapes" 0 0 | awk '{print $1,$2,$3}' | sort -u > "$work/words"
diff -u <(printf '%s\n' '0 0 55555') "$work/words"
node - "$src/verify-u22-ring.js" > "$work/js" <<'JS'
const assert=require("node:assert/strict");
const {pathFrom,labels,corridorCatalogue}=require(process.argv[2]);
const word="55555", alphabet="1234567", cat=corridorCatalogue();
const first=pathFrom([[-1,word]]);
const pairs=[[0,0],[0,6],[6,0],[6,6]];
function key(ids,t){
  const normalized=ids.map(id=>{
    const x=[...labels[id]].map(c=>alphabet[t.indexOf(c)]).join("");
    const j=x.indexOf("1");
    return x.slice(j)+x.slice(0,j);
  });
  return [...new Set(normalized)].sort().join(" ");
}
assert.equal(first.ids.length,30);
const keys=[];
for(let k=0;k<8;k++){
  assert.equal(cat.d[k],3);
  const h=cat.to[k].map(i=>first.tail[i]).join("");
  const t=h+[...alphabet].find(c=>!h.includes(c));
  const s=key(first.ids,t); keys.push(s); console.log(k,t,s);
}
assert.deepEqual(keys.map(k=>keys.indexOf(k)),[0,1,2,3,3,2,0,1]);
const triple=pairs.map(([a,b])=>{
  const x=pathFrom([[-1,word],[a,word],[b,word]]);
  assert.equal(x.ids.length,90);
  const s=key(x.ids,x.tail); console.log(a,b,x.tail,s); return s;
});
assert.equal(new Set(triple).size,1);
JS
python3 - > "$work/py" <<'PY'
from itertools import product
alphabet="1234567"
initial=alphabet[:6]
targets=[]
for rev in product(alphabet,repeat=3):
    raw=initial+"".join(reversed(rev))
    y=raw[3:]
    if len(set(y))==6 and all(len(set(raw[i:i+6]))<6 and initial[i:]!=y[:6-i] for i in (1,2)):
        targets.append(tuple(int(c)-1 for c in y))
assert len(targets)==8
def chain(s):
    ans=[s]
    for j in range(5):
        for _ in range(5):
            s=s[1:6]+s[0]+s[6]
            ans.append(s)
        if j!=4:
            s=s[2:6]+s[1]+s[0]+s[6]
            ans.append(s)
    return ans
def join(s,k):
    y="".join(s[i] for i in targets[k])
    return y+next(c for c in alphabet if c not in y)
def key(states,head):
    f=str.maketrans(head,alphabet)
    return sorted({min(x[i:]+x[:i] for i in range(7)) for p in states for x in (p.translate(f),)})
first=chain(alphabet)
keys=[]
for k in range(8):
    h=join(first[-1],k)
    s=key(first,h)
    assert len(s)==30
    keys.append(s)
    print(k,h,*s)
assert [keys.index(k) for k in keys]==[0,1,2,3,3,2,0,1]
triple=[]
allowed=[]
for a,b in product(range(8),repeat=2):
    y=chain(join(first[-1],a))
    z=chain(join(y[-1],b))
    s=key(first+y+z,z[-1])
    if len(s)==90:
        allowed.append((a,b))
        triple.append(s)
        print(a,b,z[-1],*s)
assert allowed==[(0,0),(0,6),(6,0),(6,6)]
assert all(s==triple[0] for s in triple)
PY
diff -u "$work/js" "$work/py"
echo 'C305 verified: four exact corridor-entry equivalence classes; all valid flat triples share one continuation state up to relabeling.'
