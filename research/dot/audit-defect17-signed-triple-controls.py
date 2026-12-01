from itertools import permutations
import json
P=list(permutations(range(7)))
C=[p for p in P if p[0]==0]
def parity(p):
 return sum(a>b for i,a in enumerate(p)for b in p[i+1:])%2
sign={p:parity(p)for p in C}
def relabel(p,t):
 q=tuple(t[a]for a in p);z=q.index(0);return q[z:]+q[:z]
def windows(p,k):
 for i in range(7):yield tuple(p[(i+j)%7]for j in range(k))
def hist(rows,k):
 out={x:[0,0]for x in permutations(range(7),k)}
 for p in rows:
  for w in windows(p,k):out[w][sign[p]]+=1
 return out
assert all(z==[60,60]for z in hist(C,2).values())
assert all(z==[12,12]for z in hist(C,3).values())
def inj(L,R,match):
 if len(L)>len(R):return False
 edges=[tuple(j for j,y in enumerate(R)if match(x,y))for x in L]
 order=sorted(range(len(L)),key=lambda i:len(edges[i]))
 site=[-1]*len(R)
 def augment(i,seen):
  for j in edges[i]:
   if j in seen:continue
   seen.add(j)
   if site[j]<0 or augment(site[j],seen):
    site[j]=i;return True
  return False
 return all(augment(i,set())for i in order)
def fits(A,free,k):
 L=hist(A,k);R=hist(free,k)
 if k==2:
  rows=[(a,)for a in range(7)]
 else:
  rows=list(permutations(range(7),2))
 def table(m,flip):
  return [tuple(tuple(m[p+(c,)][u^flip]for u in (0,1))for c in range(7)if c not in p)for p in rows]
 ll=table(L,0)
 for f in (0,1):
  if any(sum(sign[x]==s for x in A)>sum(sign[x]==(s^f)for x in free)for s in (0,1)):continue
  rr=table(R,f)
  if inj(ll,rr,lambda x,y:inj(x,y,lambda a,b:a[0]<=b[0]and a[1]<=b[1])):return True
 return False
def read(s):return {tuple(map(int,p))for p in s.split()}
A=read("0123456 0351264 0124536")
B=read("0123564 0345126 0124536")
assert all(sign[p]==0 for p in A|B)
assert hist(A,2)==hist(B,2)
T=next(p for p in C if sign[p])
for free in (B,B|{T}):
 assert fits(A,free,2) and not fits(A,free,3)
 assert not any({relabel(p,t)for p in A}<=free for t in P)
 assert fits(B,free,2) and fits(B,free,3)
 # Swapping labels is an odd global parity change, which must be retained.
 odd=P[1];assert parity(odd)==1
 Aodd={relabel(p,odd)for p in B}
 assert fits(Aodd,free,2) and fits(Aodd,free,3)
 print(json.dumps(dict(load=720+len(A)-len(free),signedPair=True,signedTriple=False,positive=True,oddPositive=True)))
