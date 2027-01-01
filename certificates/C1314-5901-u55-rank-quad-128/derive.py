from pathlib import Path
from collections import Counter,defaultdict
import csv,sys
bank,out=map(Path,sys.argv[1:]);here=Path(__file__).resolve().parent;cnt=Counter()
with bank.open()as f:
 for l in f:
  d,e,q,r,*_=l.split();assert r=='0';cnt[int(d),int(e),int(q)]+=1
assert sum(cnt.values())==6016133
rank=sorted(cnt,key=lambda x:(cnt[x],x));rm={v:i+1 for i,v in enumerate(rank)}
pairs=[tuple(int(x[k])for k in ('a_rank','b_rank','c_rank','d_rank'))for x in csv.DictReader((here/'quads.tsv').open(),delimiter='\t')]
assert len(pairs)==len(set(pairs))==128 and all(1<=a<=b<=c<=d<=len(rank)for a,b,c,d in pairs)
need={r for v in pairs for r in v};rows=defaultdict(list)
with bank.open()as f:
 for off,l in enumerate(f):
  d,e,q,r,cl,w=l.split();prof=(int(d),int(e),int(q));rr=rm[prof]
  if rr in need:rows[rr].append((rr,off,*prof,w))
assert all(len(rows[r])==cnt[rank[r-1]]for r in need)
with (out/'words.tsv').open('w')as f:
 print('rank\toffset\td\te\tq\tword',file=f)
 for r in sorted(rows):
  for row in rows[r]:print(*row,sep='\t',file=f)
print('128 rank quadruples and complete word census reconstructed.')
