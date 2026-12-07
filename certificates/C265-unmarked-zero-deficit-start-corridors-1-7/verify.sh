#!/usr/bin/env bash
# Replay C265 from the pinned source files in a full checkout.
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
./shapes 14 14 >halves.tsv
./bank9 halves.tsv >high.tsv
./shapes 19 9 >direct.tsv
diff -u <(awk '$1==19 {print $1,$2,$3}' direct.tsv | sort -u) <(grep '^19 ' high.tsv | sort -u)
{ awk '$1<=18 {print $1,$2,$3}' direct.tsv; cat high.tsv; } | awk '$1<=24 && $2<=9 && ($1%2==0 || $2<=7)' | sort -u >K0.bank
test "$(wc -l < K0.bank)" -eq 43779
echo 'db91aa5a8f62075c05f9a494d18a21beb3eb4f3fe290a3978889c38f8d88f512  K0.bank' | sha256sum -c -
test -z "$(awk '$1%2==1 && $2<2 {print;exit}' K0.bank)"
test "$(awk '$1==0 {print $2}' K0.bank | sort -nu | paste -sd, -)" = 0,1,2,3,4
node - "$src/verify-u22-ring.js" K0.bank <<'NODE'
const assert=require("node:assert/strict");
const {pathFrom,corridorCatalogue}=require(process.argv[2]);
const rows=require("fs").readFileSync(process.argv[3],"utf8").trim().split("\n").map(s=>s.split(" "));
const {to}=corridorCatalogue(), names="1234567";
for(const loss of [0,1]){
  const starts=rows.filter(([d,l])=>+d===0&&+l===loss);
  const next=rows.filter(([d,l])=>+d<=24&&+l<=9-loss);
  assert.equal(starts.length,1);
  assert.equal(next.length,loss===0?43779:20301);
  for(const k of [1,7])for(const [,,word] of starts){
    const {tail,ids}=pathFrom([[-1,word]]);
    const seen=new Set(ids),head=to[k].map(i=>tail[i]).join("");
    const norm=head+[...names].find(x=>!head.includes(x));
    let allowed=0;
    for(const [,,w] of next)if(!pathFrom([[-1,w]],norm).ids.some(i=>seen.has(i)))allowed++;
    assert.equal(allowed,0);
    console.log("JS",loss,k,next.length,allowed);
  }
}
NODE
python3 - <<'PY'
from pathlib import Path
names="1234567"
start=names[:6]
targets=[]
for n in range(7**3):
    digits=[]
    for _ in range(3):
        digits.append(names[n%7])
        n//=7
    w=start+"".join(digits)
    t=w[3:]
    if len(set(t))==6 and all(len(set(w[i:i+6]))<6 and start[i:]!=t[:6-i] for i in (1,2)):
        targets.append(t)
assert len(targets)==8

def cls(s):
    i=s.index("1")
    return s[i:]+s[:i]

def walk(s,word):
    covered={cls(s)}
    for i,n in enumerate(map(int,word)):
        for _ in range(n):
            s=s[1:6]+s[0]+s[6]
            covered.add(cls(s))
        if i+1<len(word):
            s=s[2:6]+s[1]+s[0]+s[6]
            covered.add(cls(s))
    return covered,s

rows=[(int(d),int(l),w) for d,l,w in map(str.split,Path("K0.bank").read_text().splitlines())]
for loss in (0,1):
    initial=[w for d,l,w in rows if d==0 and l==loss]
    nxt=[w for d,l,w in rows if d<=24 and l<=9-loss]
    assert len(initial)==1 and len(nxt)==(43779 if loss==0 else 20301)
    occupied,tail=walk(names,initial[0])
    for k in (1,7):
        head="".join(tail[int(ch)-1] for ch in targets[k])
        seed=head+next(c for c in names if c not in head)
        allowed=sum(not (occupied & walk(seed,w)[0]) for w in nxt)
        assert allowed==0,(loss,k,allowed)
        print("Python",loss,k,len(nxt),allowed)
PY
echo 'C265 verified: no disjoint second chain in corridors 1 or 7, first deficit 0 and loss 0 or 1, without a depth restriction.'
