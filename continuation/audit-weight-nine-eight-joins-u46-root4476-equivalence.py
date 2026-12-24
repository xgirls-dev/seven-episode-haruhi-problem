from itertools import permutations
from collections import defaultdict
from hashlib import sha256
from pathlib import Path
import sys
raw=Path(sys.argv[1]).read_bytes()
assert sha256(raw).hexdigest()=="67cf0b37edc48a30e99014f611126473be51818e0bd947e51c3a9015deabe08c"
row=raw.decode().splitlines()[5+4476].split()
assert row[:3]==["root","4476","3193864"]
def rot(t):
    z=t.index(0)
    return t[z:]+t[:z]
end=tuple(range(7)); occupied={rot(end)}
for op in row[-1]:
    if op=="A":
        end=end[2:6]+(end[1],end[0],end[6]); occupied.add(rot(end))
    elif op=="B":
        end=end[2:6]+(end[1],end[6],end[0]); occupied.add(rot(end))
    elif op=="q":
        end=end[1:]+end[:1]
    else:
        assert op in "012345"
        for _ in range(int(op)):
            end=end[1:6]+(end[0],end[6]); occupied.add(rot(end))
assert len(occupied)==30+11*int(row[3])-6*int(row[4])+5*int(row[5])
groups=defaultdict(list)
states=list(permutations(range(7)))
for j,expected in [(3,8),(4,44)]:
    arr=[]
    for t in states:
        if t[:6-j]!=end[j:6]: continue
        w=end[:6]+t[6-j:6]
        if all(len(set(w[i:i+6]))<6 for i in range(1,j)): arr.append(t)
    assert len(arr)==expected
    for k,t in enumerate(arr):
        inv={a:i for i,a in enumerate(t)}
        normalized=frozenset(rot(tuple(inv[a] for a in c)) for c in occupied)
        groups[j,normalized].append((j,k,states.index(t)))
assert len(groups)==26 and all(len(g)==2 for g in groups.values())
lines=Path(sys.argv[2]).read_text().splitlines()
rows={}
valid={tuple(x[:2]):x[2] for g in groups.values() for x in g}
for l in lines[1:]:
    a=list(map(int,l.split("\t")))
    assert len(a)==14 and a[:2]==[4476,3193864] and a[4]==valid[tuple(a[2:4])] and a[5]==1 and a[-1]==0
    key=tuple(a[2:4]); assert key not in rows
    rows[key]=a
print(lines[0])
for g in groups.values():
    matched=[rows[(j,k)] for j,k,t in g if (j,k) in rows]
    if not matched:
        print("remaining",g,file=sys.stderr); continue
    a=matched[0]
    assert all(b[5:]==a[5:] for b in matched)
    for j,k,t in g:
        b=[4476,3193864,j,k,t,*a[5:]]
        print("\t".join(map(str,b)))
print("direct",len(rows),file=sys.stderr)
