from pathlib import Path
from hashlib import sha256
from collections import Counter,defaultdict
import csv,sys
here=Path(__file__).resolve().parent;bank=Path(sys.argv[1])
h=sha256();p=Counter();n=0
with bank.open('rb') as f:
 for l in f:
  h.update(l);d,e,q,r,c,w=l.split();assert int(r)==0;p[int(d),int(e),int(q)]+=1;n+=1
assert n==6016133 and h.hexdigest()=='b814753fcce8c94036bb2861567bc702fd0ebb9fe3af367122c15a9b917d536c'
ranked=sorted(p,key=lambda k:(p[k],k));assert len(ranked)==863 and ranked[6:8]==[(2,0,0),(4,0,0)]
rank={k:i+1 for i,k in enumerate(ranked)}
claimed=defaultdict(set)
for v in csv.DictReader((here/'cases.tsv').open(),delimiter='\t'):
 b,x,y,a,c,d,e=map(int,(v['b_rank'],v['n_rank7'],v['n_rank8'],v['r1'],v['r2'],v['r3'],v['r4']))
 assert (x,y,a,c,d,e) not in claimed[b];claimed[b].add((x,y,a,c,d,e))
need={108,113,118,131};assert set(claimed)==need
for b in sorted(need):
 db,eb,qb=ranked[b-1]
 singles=defaultdict(list);pairs=defaultdict(list)
 for i,(d,e,q) in enumerate(ranked[b-1:],b):
  if d+db>55 or e+eb>15 or q+qb>5:continue
  singles[d,e].append((i,q))
  for j,(dd,ee,qq) in enumerate(ranked[i-1:],i):
   if d+dd+db<=55 and e+ee+eb<=15 and q+qq+qb<=5:pairs[d+dd,e+ee].append((i,j,q+qq))
 exp=set()
 for x in range(6):
  for y in range(6-x):
   if not x+y:continue
   d=55-db-2*x-4*y;e=15-eb;q=5-qb;count=5-x-y
   if min(d,e,q)<0:continue
   if count==0:vals=[()] if d==e==0 else []
   elif count==1:vals=[(i,) for i,z in singles[d,e] if z<=q]
   elif count==2:vals=[(i,j) for i,j,z in pairs[d,e] if z<=q]
   elif count==3:
    vals=[(i,j,k) for (dd,ee),lst in singles.items() if dd<=d and ee<=e for i,z in lst for j,k,zz in pairs.get((d-dd,e-ee),[]) if i<=j and z+zz<=q]
   else:
    assert count==4
    vals=[(i,j,k,l) for (dd,ee),lst in pairs.items() if dd<=d and ee<=e for i,j,z in lst for k,l,zz in pairs.get((d-dd,e-ee),[]) if j<=k and z+zz<=q]
   exp.update((x,y,*v,*([0]*(4-len(v)))) for v in vals)
 assert exp==claimed[b],(b,len(exp),len(claimed[b]))
offsets=set()
with bank.open() as f:
 for i,l in enumerate(f):
  d,e,q,r,c,w=l.split();b=rank[int(d),int(e),int(q)]
  if b in need:offsets.add((b,i))
rs=list(csv.DictReader((here/'ledger.tsv').open(),delimiter='\t'))
assert len(rs)==len(offsets) and {(int(x['b_rank']),int(x['b_offset'])) for x in rs}==offsets and all(x['status']=='excluded' for x in rs)
print('Independent pair-sum resource audit:',len(need),'ranks',sum(map(len,claimed.values())),'tuples',len(rs),'B words')
