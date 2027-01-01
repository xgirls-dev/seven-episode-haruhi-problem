from pathlib import Path
from collections import Counter,defaultdict
import csv,sys
bank,out=map(Path,sys.argv[1:]);here=Path(__file__).resolve().parent;cnt=Counter()
with bank.open()as f:
 for l in f:
  d,e,q,r,*_=l.split();assert r=='0';cnt[int(d),int(e),int(q)]+=1
assert sum(cnt.values())==6016133
rank=sorted(cnt,key=lambda x:(cnt[x],x));rm={v:i+1 for i,v in enumerate(rank)}
assert rank[6]==(2,0,0)and rank[7]==(4,0,0)and cnt[rank[6]]==cnt[rank[7]]==1
sel={};need={7,8};modes=set()
for a,n in ((7,46),(8,54)):
 s=[tuple(int(x[k])for k in ('b_rank','c_rank','d_rank','e_rank'))for x in csv.DictReader((here/f'a{a}-good-keys.tsv').open(),delimiter='\t')]
 assert len(s)==len(set(s))==n
 for rs in s:
  assert tuple(sorted(rs))==rs and min(rs)>=53
  d,e,q=map(sum,zip(*(rank[z-1]for z in (a,*rs))))
  anchors=[b for b in (53,55)if b<=min(rs)and d+rank[b-1][0]==55 and e+rank[b-1][1]==15 and q+rank[b-1][2]<=5];assert anchors
  modes.update((b,a,*rs)for b in anchors);need.update(rs)
 sel[a]=s
assert len(modes)==100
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
for a,s in sel.items():
 with (out/f'a{a}-cases.tsv').open('w')as f:
  print('b_rank\tb_offset\tc_rank\td_rank\te_rank',file=f)
  for b,c,d,e in sorted(s):
   for x in rows[b]:print(b,x[1],c,d,e,sep='\t',file=f)
print('100 selected resource tuples and complete word census independently reconstructed.')
