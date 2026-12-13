from collections import defaultdict

START = tuple(range(7))
def O(x): return x[1:6]+x[:1]+x[6:]
def Q(x): return x[1:]+x[:1]
def cls(x):
    i=x.index(0)
    return x[i:]+x[:i]

def evaluate(shorts):
    m={cls(START)}
    d=sum(shorts.values())
    paid=0
    t=START
    words=[]
    # A strand has >=3 O steps, and each adds a new class except the
    # last step of a closing strand, which can revisit the initial slot.
    # There are only 720 classes, so 241 strands are more than enough.
    for j in range(241):
        deficit=shorts.get(j,0)
        length=5-deficit
        paid+=deficit
        words.append(length)
        for i in range(length):
            t=O(t)
            c=cls(t)
            if c in m and not (i==length-1 and Q(t)==START and paid==d):
                return None
            m.add(c)
        t=Q(t)
        if t==START:
            return tuple(words), frozenset(m)
    raise AssertionError("not enough class bound")

cases={0:[{}],1:[{0:1}],2:[{0:2}]+[{0:1,k:1} for k in range(1,241)]}
by=defaultdict(list)
for d, configs in cases.items():
    for s in configs:
        q=evaluate(s)
        if q is not None:
            by[d].append(q)
    print(d,len(configs),[(w,len(m)) for w,m in by[d]])
assert len(by[0])==1 and len(by[0][0][1])==10 and not by[1]

assert not by[2]
