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
const {pathFrom}=require(process.argv[2]);
const alphabet="1234567";
const key=p=>p.ids.slice().sort((a,b)=>a-b).join(",");
const flat="55555", short="5555";
const walk=(w,joins,start)=>pathFrom([[-1,w],...joins.map(k=>[k,flat])],start);
function state(w,joins,start,n){
 const p=walk(w,joins,start);assert.equal(p.ids.length,n);
 return p;
}
for(const [a,b] of [[[6,0],[0,6]],[[6,6],[0,0]]]){
 const x=state(short,a,alphabet,84),y=state(short,b,alphabet,84);
 assert.equal(x.tail,y.tail);
 assert.equal(key(x),key(y));
 console.log(a.join("")+" "+b.join("")+" "+x.tail+" "+x.ids.length);
}
const flipped="1234576";
const x=state(flat,[0],alphabet,60),y=state(flat,[6],flipped,60);
assert.equal(x.tail,y.tail);assert.equal(key(x),key(y));
console.log("loss0 "+x.tail+" "+x.ids.length);
const u=state(short,[0],alphabet,54),w=state(short,[6],flipped,54);
assert.equal(u.tail,w.tail);
const overlap=u.ids.filter(i=>w.ids.includes(i)).length;
assert.equal(overlap,50);
console.log("loss1-control "+u.tail+" "+overlap);
JS
python3 - > "$work/py" <<'PY'
from itertools import product
symbols="1234567"
init=symbols[:6]
targets=[]
for rev in product(symbols, repeat=3):
    raw=init+"".join(reversed(rev))
    y=raw[3:]
    if len(set(y))==6 and all(len(set(raw[i:i+6]))<6 and init[i:]!=y[:6-i] for i in (1,2)):
        targets.append(tuple(int(c)-1 for c in y))
assert len(targets)==8
def chain(s,strands):
    yield s
    for i in range(strands):
        for _ in range(5):
            s=s[1:6]+s[0]+s[6]
            yield s
        if i+1<strands:
            s=s[2:6]+s[1]+s[0]+s[6]
            yield s
def state(strands,joins,seed,n):
    trace=list(chain(seed,strands))
    for k in joins:
        y="".join(trace[-1][i] for i in targets[k])
        trace.extend(chain(y+next(c for c in symbols if c not in y),5))
    classes={s[s.index("1"):]+s[:s.index("1")] for s in trace}
    assert len(trace)==len(classes)==n
    return trace[-1],classes
for a,b in (((6,0),(0,6)),((6,6),(0,0))):
    x=state(4,a,symbols,84)
    assert x==state(4,b,symbols,84)
    print("".join(map(str,a)), "".join(map(str,b)), x[0],len(x[1]))
flipped="1234576"
x=state(5,(0,),symbols,60)
assert x==state(5,(6,),flipped,60)
print("loss0",x[0],len(x[1]))
u,w=state(4,(0,),symbols,54),state(4,(6,),flipped,54)
assert u[0]==w[0]
overlap=len(u[1]&w[1])
assert overlap==50
print("loss1-control",u[0],overlap)
PY
diff -u "$work/js" "$work/py"
cat "$work/py"
echo 'C278 verified: the asserted prefix states have equivalent continuations.'
