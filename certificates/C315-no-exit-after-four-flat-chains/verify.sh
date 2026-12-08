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
assert.deepEqual(cat.d.slice(0,8),Array(8).fill(3));
function key(ids,t){
  const normalized=ids.map(id=>{
    const x=[...labels[id]].map(c=>alphabet[t.indexOf(c)]).join("");
    const j=x.indexOf("1");
    return x.slice(j)+x.slice(0,j);
  });
  return [...new Set(normalized)].sort().join(" ");
}
const expected=[[1,[0,1,2,3,3,2,0,1]],[2,[0,1,2,3,3,2,0,1]],[4,[0,1,2,3,3,2,0,1]],[8,[0,1,0,0,0,0,0,1]]];
let level=[[[-1,word]]];
for(let n=1;n<=4;n++){
  const [count,bins]=expected[n-1];
  assert.equal(level.length,count);
  const next=[], signatures=new Set();
  for(const trace of level){
    const p=pathFrom(trace);
    assert.equal(p.ids.length,30*n);
    signatures.add(key(p.ids,p.tail));
    const keys=[];
    for(let k=0;k<8;k++){
      const h=cat.to[k].map(i=>p.tail[i]).join("");
      const t=h+[...alphabet].find(c=>!h.includes(c));
      keys.push(key(p.ids,t));
      if(n===4){
        // A one-vertex chain exposes the destination class of the corridor.
        const probe=pathFrom([[k,"0"]],p.tail);
        assert.equal(probe.tail,t);
        assert(probe.ids.every(id=>p.ids.includes(id)));
      }
      const q=[...trace,[k,word]];
      const path=pathFrom(q);
      if(path.ids.length===30*(n+1))next.push(q);
    }
    assert.deepEqual(keys.map(k=>keys.indexOf(k)),bins);
  }
  assert.equal(signatures.size,1);
  console.log(n,count,next.length,bins.join(","),[...signatures][0]);
  level=next;
}
assert.equal(level.length,0);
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
expected=[(1,[0,1,2,3,3,2,0,1]),(2,[0,1,2,3,3,2,0,1]),(4,[0,1,2,3,3,2,0,1]),(8,[0,1,0,0,0,0,0,1])]
level=[chain(alphabet)]
for n,(count,bins) in enumerate(expected,1):
    assert len(level)==count
    future=[]
    signatures=set()
    for states in level:
        tail=states[-1]
        normalized=key(states,tail)
        assert len(normalized)==30*n
        signatures.add(" ".join(normalized))
        heads=[join(tail,k) for k in range(8)]
        keys=[key(states,head) for head in heads]
        if n==4:
            # Verify the reached rotation class itself, independent of any fifth word.
            covered=set(key(states,alphabet))
            assert all(key([head],alphabet)[0] in covered for head in heads)
        assert [keys.index(x) for x in keys]==bins
        for head in heads:
            q=states+chain(head)
            if len(key(q,q[-1]))==30*(n+1):
                future.append(q)
    assert len(signatures)==1
    print(n,count,len(future),",".join(map(str,bins)),*signatures)
    level=future
assert not level
PY
diff -u "$work/js" "$work/py"
echo 'C315 verified: all eight destinations from each four-flat prefix repeat a visited class.'
