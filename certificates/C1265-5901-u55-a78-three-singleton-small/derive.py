from pathlib import Path
from collections import Counter,defaultdict
import sys
bank,out=map(Path,sys.argv[1:]);cnt=Counter()
with bank.open()as f:
 for l in f:
  d,e,q,r,*_=l.split();assert r=='0';cnt[int(d),int(e),int(q)]+=1
assert sum(cnt.values())==6016133
rank=sorted(cnt,key=lambda x:(cnt[x],x));rm={v:i+1 for i,v in enumerate(rank)}
assert rank[6]==(2,0,0)and rank[7]==(4,0,0)and cnt[rank[6]]==cnt[rank[7]]==1
tuples=[]
for b in (53,55,63):
 bd,be,bq=rank[b-1]
 for m in range(4):
  n=3-m
  for c in range(b,len(rank)+1):
   cd,ce,cq=rank[c-1];dd,ee=55-2*m-4*n-bd-cd,15-be-ce
   if min(dd,ee,5-bq-cq)<0:continue
   for dq in range(6-bq-cq):
    d=rm.get((dd,ee,dq),0)
    if d>=c and cnt[rank[b-1]]*cnt[rank[c-1]]*cnt[rank[d-1]]<=1000:tuples.append((b,m,n,c,d))
assert len(tuples)==735and len(set(tuples))==735
need={7,8}|{x[i]for x in tuples for i in (0,3,4)}
rows=defaultdict(list)
with bank.open()as f:
 for off,l in enumerate(f):
  d,e,q,r,cl,w=l.split();prof=(int(d),int(e),int(q));rr=rm[prof]
  if rr in need:rows[rr].append((rr,off,*prof,w))
assert all(len(rows[r])==cnt[rank[r-1]]for r in need)
with (out/'words.tsv').open('w')as f:
 print('rank\toffset\td\te\tq\tword',file=f)
 for r in sorted(rows):
  for row in rows[r]:print(*row,sep='\t',file=f)
with (out/'cases.tsv').open('w')as f:
 print('b_rank\tb_offset\tm7\tm8\tc_rank\td_rank',file=f)
 for b,m,n,c,d in sorted(tuples):
  for x in rows[b]:print(b,x[1],m,n,c,d,sep='\t',file=f)
print('Exact low-cost three-singleton census reconstructed.')
