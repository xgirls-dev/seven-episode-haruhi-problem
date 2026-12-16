"""Independent resource and reversal census for W8/D6."""
from collections import Counter
import sys

u=int(sys.argv[1])
max_e,max_q=u-40,54-u
rows=[]
for line in open(sys.argv[2]):
    d,e,q,r,close,word=line.split()
    d,e,q,r=map(int,(d,e,q,r))
    if d<=u and e<=max_e and q<=max_q and r==0:
        rows.append((d,e,q,word))
profiles=Counter(row[:3] for row in rows)
ranks={p:i for i,p in enumerate(sorted(profiles,key=lambda x:(profiles[x],x)),1)}
checks={(0,0,0)}
for _ in range(5):
    checks={(d+dd,e+ee,q+qq) for d,e,q in checks for dd,ee,qq in profiles
            if d+dd<=u and e+ee<=max_e and q+qq<=max_q}
unoriented,oriented=set(),set()
for a in profiles:
    for b in profiles:
        d,e,q=[x-y-z for x,y,z in zip((u,max_e,max_q),a,b)]
        if any((d,e,k) in checks for k in range(q+1)):
            unoriented.add(a)
            if ranks[a]<=ranks[b]:
                oriented.add(a)
root_entries=[(i,*row) for i,row in enumerate(rows) if row[:3] in oriented]
for p,(i,d,e,q,word) in enumerate(root_entries):
    print("root",p,i,d,e,q,ranks[d,e,q],word)
print("root census",sum(profiles[p] for p in unoriented),len(root_entries))
