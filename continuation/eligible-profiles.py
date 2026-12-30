"""Resource-only eligible five-block profiles, given complete monotone-filtered bank census."""
from pathlib import Path
import sys
u,e,q=map(int,sys.argv[1:4])
p={}
for line in Path(sys.argv[4]).read_text().splitlines():
 d,x,k,n=map(int,line.split())
 assert (d,x,k) not in p and min(d,x,k)>=0 and n>0
 if d<=u and x<=e and k<=q:p[d,x,k]=n
s={(0,0,0)}
for _ in range(4):
 s={(a+d,b+x,c+k) for a,b,c in s for d,x,k in p if a+d<=u and b+x<=e and c+k<=q}
eligible=sorted(a for a in p if any((u-a[0],e-a[1],k) in s for k in range(q-a[2]+1)))
print("eligible",len(eligible),sum(p[x] for x in eligible),file=sys.stderr)
for a in eligible: print(*a)
