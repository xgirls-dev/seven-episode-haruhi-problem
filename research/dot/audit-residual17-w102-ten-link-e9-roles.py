import itertools,mmap,struct,sys
from functools import lru_cache
P=[(0,)+r for r in itertools.permutations(range(1,7))]
ids={t:i for i,t in enumerate(P)}
@lru_cache(maxsize=5040)
def exact_map(e):
 w=[0]*7
 for j in range(6,-1,-1):w[j]=e%7;e//=7
 assert sorted(w)==list(range(7))
 inv=[w.index(i)for i in range(7)]
 z=[]
 for p in P:
  a=tuple(inv[i]for i in p);k=a.index(0)
  z.append(1<<ids[a[k:]+a[:k]])
 return z
def role_rows(f):
 with open(f,'rb') as raw,mmap.mmap(raw.fileno(),0,access=mmap.ACCESS_READ) as base:
  k=4*(43+11*43);counts=[]
  for n in range(11):
   nr=struct.unpack_from('<i',base,k)[0];k+=4
   np=n+1;length=12+8*np+96
   R=set();L=set()
   for i in range(nr):
    end,q,nc=struct.unpack_from('<iii',base,k)
    assert q==np and nc>=0 and nc<=720
    p0=base[k+12:k+12+8*np];msk=base[k+12+8*np:k+length]
    x=int.from_bytes(msk,'little')
    assert x.bit_count()==nc
    R.add((p0,msk))
    if n<=5 or n==10:
     y=0;mp=exact_map(end) if x else []
     while x:
      t=x&-x;x^=t;y|=mp[t.bit_length()-1]
     L.add((p0,y))
    k+=length
   counts.append([nr,len(L),len(R)])
  assert k==len(base)
 return [[s,counts[s][0],counts[s][1],counts[10-s][0],counts[10-s][2]] for s in (1,2,3,4,5,10)]
if __name__=='__main__':
 for x in role_rows(sys.argv[1]):print(*x)
