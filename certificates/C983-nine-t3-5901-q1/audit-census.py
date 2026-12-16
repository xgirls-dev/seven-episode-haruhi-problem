#!/usr/bin/env python3
"""Independent endpoint-pair census for 42/12/1 and ten corridor blocks."""
from collections import Counter
import argparse

parser=argparse.ArgumentParser(description=__doc__)
parser.add_argument("--emit",action="store_true")
args=parser.parse_args()
cap=(42,12,1)
p={}
for l in open('profiles.out'):
    s=l.split()
    if s[0]=='P':
        d,e,q,n=map(int,s[1:])
        assert (d,e,q) not in p and n>0
        p[d,e,q]=n
assert (len(p),sum(p.values()))==(484,7309927)
def sub(a,b):
    return tuple(x-y for x,y in zip(a,b))
layers=[{(0,0,0)}]
for _ in range(9):
    layers.append({(i+d,j+e,k+q) for i,j,k in layers[-1] for d,e,q in p
                   if i+d<=42 and j+e<=12 and k+q<=1})
eligible={a for a in p if sub(cap,a) in layers[9]}
eligible_roots={a for a in eligible if any((p[a],a)<=(p[b],b)
                and sub(sub(cap,a),b) in layers[8] for b in eligible)}
assert (len(eligible),sum(p[a] for a in eligible))==(341,2496167)
assert (len(eligible_roots),sum(p[a] for a in eligible_roots))==(164,7303)
if args.emit:
    for a in sorted(eligible): print(*a)
else:
    observed=Counter()
    normalized=[]
    with open("q1.bank") as f:
        for i,line in enumerate(f):
            d,e,q,word=line.split()
            a=(int(d),int(e),int(q))
            observed[a]+=1
            if a in eligible_roots:
                normalized.append(i)
    assert observed=={a:p[a] for a in eligible}
    with open("oriented-roots.tsv","w") as f:
        for i in normalized: print(i,file=f)
    print("341 eligible profiles, 2,496,167 spellings, 164 oriented profiles and 7,303 starts.")
