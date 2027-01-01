from pathlib import Path
from collections import Counter,defaultdict
import sys,mmap
bank,out=map(Path,sys.argv[1:]);cnt=Counter()
with bank.open() as f:
 for l in f:
  d,e,q,r,*_=l.split();assert r=='0';cnt[int(d),int(e),int(q)]+=1
assert sum(cnt.values())==6016133
rank=sorted(cnt,key=lambda x:(cnt[x],x));assert len(rank)>810 and rank[6]==(2,0,0)and rank[7]==(4,0,0)and cnt[rank[6]]==cnt[rank[7]]==1
rm={v:i+1 for i,v in enumerate(rank)}
tuples=[]
for b in (53,55,63):
 bd,be,bq=rank[b-1]
 for m in range(5):
  n=4-m;dd,ee=55-2*m-4*n-bd,15-be
  for q in range(6-bq):
   c=rm.get((dd,ee,q),0)
   if c>=b:tuples.append((b,m,n,c))
assert len(tuples)==47
sel=[x for x in tuples if 200<cnt[rank[x[0]-1]]*cnt[rank[x[3]-1]]<=1500];assert len(sel)==10
need={7,8}|{x[i]for x in sel for i in (0,3)}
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
 print('b_rank\tb_offset\tm7\tm8\tc_rank\tc_offset',file=f)
 for b,m,n,c in sorted(sel):
  for x in rows[b]:
   for y in rows[c]:print(b,x[1],m,n,c,y[1],sep='\t',file=f)
print('10 exact feasible selected high-multiplicity rank tuples.')
