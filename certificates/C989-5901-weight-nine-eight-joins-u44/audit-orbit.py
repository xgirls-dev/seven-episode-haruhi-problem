"""Independent exact equivalence of the occupied masks after the first bridge."""
from collections import defaultdict
from itertools import permutations
from pathlib import Path
import sys
import json
which=int(sys.argv[1])
record=next(l for l in Path(sys.argv[2]).read_text().splitlines() if l.startswith(f"root {which} "))
word=record.split()[-1]
s=tuple(range(7))
def cls(s):
    k=s.index(0)
    return s[k:]+s[:k]
used={cls(s)}
for c in word:
    if c=='q':
        s=s[1:]+s[:1]
        assert cls(s) in used
    elif c=='A':
        s=s[2:6]+(s[1],s[0],s[6])
        assert cls(s) not in used;used.add(cls(s))
    elif c=='B':
        s=s[2:6]+(s[1],s[6],s[0])
        assert cls(s) not in used;used.add(cls(s))
    else:
        for _ in range(int(c)):
            s=s[1:6]+(s[0],s[6])
            assert cls(s) not in used;used.add(cls(s))
def targets(j):
    pre=s[j:6]
    for tail in permutations(tuple(i for i in range(7) if i not in pre)):
        combined=s[:6]+tail[:j]
        if all(len(set(combined[k:k+6]))<6 for k in range(1,j)):
            yield pre+tail
proof={}
for j,n in [(3,8),(4,44)]:
    ts=sorted(targets(j))
    assert len(ts)==n
    groups=defaultdict(list)
    for i,t in enumerate(ts):
        rel={a:b for b,a in enumerate(t)}
        key=frozenset(cls(tuple(rel[x] for x in c)) for c in used)
        groups[key].append(i)
    proof[j]={"groups":list(groups.values()),
              "collisions":[i for i,t in enumerate(ts) if cls(t) in used]}
    if "--json" not in sys.argv:
        print("bridge",j,"groups",len(groups),[v for v in groups.values() if len(v)>1],
              "colliding initial class",proof[j]["collisions"])
if "--json" in sys.argv:
    print(json.dumps(proof,sort_keys=True))
