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
import csv
here=Path(__file__).resolve().parent
tuples=[];modes=set()
for x in csv.DictReader((here/'selection.tsv').open(),delimiter='\t'):
 m,n,b,c,d=map(int,(x['m7'],x['m8'],x['b_rank'],x['c_rank'],x['d_rank']))
 assert m+n==2 and b<=c<=d
 ds=sum(rank[t-1][0]for t in (b,c,d))+2*m+4*n
 es=sum(rank[t-1][1]for t in (b,c,d))
 qs=sum(rank[t-1][2]for t in (b,c,d))
 anchors=[a for a in (53,55)if a<=b and rank[a-1][0]+ds==55 and rank[a-1][1]+es==15 and rank[a-1][2]+qs<=5]
 assert anchors
 modes.update((a,m,n,b,c,d)for a in anchors)
 tuples.append((b,m,n,c,d))
assert len(tuples)==len(set(tuples))==100 and len(modes)==100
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
print('One hundred exact selected two-singleton rank triples reconstructed.')
