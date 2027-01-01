from pathlib import Path
from collections import Counter,defaultdict
import csv,sys
bank,out=map(Path,sys.argv[1:]);here=Path(__file__).resolve().parent
cnt=Counter()
with bank.open()as f:
 for l in f:
  d,e,q,r,*_=l.split();assert r=='0';cnt[int(d),int(e),int(q)]+=1
assert sum(cnt.values())==18150641 and len(cnt)==994
rank=sorted(cnt,key=lambda x:(cnt[x],x));rm={v:i+1 for i,v in enumerate(rank)}
tuples=[tuple(int(x[f'r{i}'])for i in range(6))for x in csv.DictReader((here/'tuples.tsv').open(),delimiter='\t')]
assert len(tuples)==len(set(tuples))==100
for t in tuples:
 assert t[0]==102 and tuple(sorted(t))==t and t[-1]<=994
 assert sum(rank[z-1][0]for z in t)==56 and sum(rank[z-1][1]for z in t)==16 and sum(rank[z-1][2]for z in t)<=4
need={r for t in tuples for r in t};rows=defaultdict(list)
with bank.open()as f:
 for off,l in enumerate(f):
  d,e,q,r,cl,w=l.split();prof=(int(d),int(e),int(q));rr=rm[prof]
  if rr in need:rows[rr].append((rr,off,*prof,w))
assert all(len(rows[r])==cnt[rank[r-1]]for r in need)
with (out/'words.tsv').open('w')as f:
 print('rank\toffset\td\te\tq\tword',file=f)
 for r in sorted(rows):
  for row in rows[r]:print(*row,sep='\t',file=f)
# Metadata only needs count and profile; no offsets used in resource enumeration.
with (out/'meta.tsv').open('w')as f:
 start=0
 for prof in sorted(cnt):
  print(*prof,start,cnt[prof],file=f);start+=cnt[prof]
assert start==18150641
print('Complete U56 rank and word census reconstructed.')
