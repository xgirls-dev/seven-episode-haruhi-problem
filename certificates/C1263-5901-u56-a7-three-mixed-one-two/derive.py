#!/usr/bin/env python3
from pathlib import Path
import csv,struct,mmap,sys,collections,hashlib
bank,meta,index,p=map(Path,sys.argv[1:]);rank=sorted([tuple(map(int,l.split()))for l in meta.read_text().splitlines()],key=lambda x:(x[-1],x[:3]));rm={r[:3]:i+1 for i,r in enumerate(rank)};assert len(rank)==994
a=7;ad,ae,aq=rank[a-1][:3];assert (ad,ae,aq)==(2,0,0)
s=list(csv.DictReader((p/'scope.tsv').open(),delimiter='\t'));f=list(csv.DictReader((p/'scope-fast.tsv').open(),delimiter='\t'));o=list(csv.DictReader((p/'scope-oracle.tsv').open(),delimiter='\t'))
fields=('rank','kept_offset','placements','union_size','status')
assert len(s)==len(f)==len(o)and all(all(x[k]==y[k]for k in fields) and x['status']in ('excluded','possible')for x,y in zip(f,o))
active=collections.defaultdict(set)
keys=set()
for x,y in zip(s,f):
 b,bo,m=int(x['rank']),int(x['kept_offset']),int(x['min_a']);assert (b,bo)==(int(y['rank']),int(y['kept_offset']));keys.add((b,bo,m))
 if y['status']=='possible':active[b,m].add(bo)
assert len({(b,bo)for b,bo,m in keys})==10
from functools import lru_cache
@lru_cache(None)
def asc(lo,n,d,e,q):
 if min(d,e,q)<0:return set()
 if n==1:return {(r,)for z in range(q+1)if (r:=rm.get((d,e,z),0))>=lo}
 return {(r,*t)for r in range(lo,995)for dr,er,qr,*_ in [rank[r-1]]if dr<=d and er<=e and qr<=q for t in asc(r,n-1,d-dr,e-er,q-qr)}
@lru_cache(None)
def desc(lo,hi,n,d,e,q):
 if min(d,e,q)<0:return set()
 if n==1:return {(r,)for z in range(q+1)if lo<=(r:=rm.get((d,e,z),0))<=hi}
 return {(*t,r)for r in range(lo,hi+1)for dr,er,qr,*_ in [rank[r-1]]if dr<=d and er<=e and qr<=q for t in desc(lo,r,n-1,d-dr,e-er,q-qr)}
tuples={}
for b,m in sorted(active):
 bd,be,bq=rank[b-1][:3];n=5-m;d,e,q=56-m*ad-bd,16-m*ae-be,4-m*aq-bq
 left=asc(b,n,d,e,q);right=desc(b,994,n,d,e,q);assert left==right and left;tuples[b,m]=left
with (p/'tuples.tsv').open('w')as f:
 print('b_rank\tm\tranks',file=f)
 for (b,m),ts in sorted(tuples.items()):
  for t in sorted(ts):print(b,m,','.join(map(str,t)),sep='\t',file=f)
for m in (1,2):
 bs={bo:b for (b,mm),offs in active.items()if m==mm for bo in offs}
 need={7:{16123695}};n=0
 with (p/f'm{m}-cases.tsv').open('w')as f,index.open('rb')as ix:
  print('b_rank\tb_offset\tc_rank\tc_offset',file=f)
  for bo,b in sorted(bs.items()):
   need.setdefault(b,set()).add(bo)
   for c in sorted({r for t in tuples[b,m]for r in t}):
    cn=rank[c-1][-1];ix.seek(8*rank[c-1][3]);raw=ix.read(8*cn);assert len(raw)==cn*8
    for co,_ in struct.iter_unpack('<II',raw):need.setdefault(c,set()).add(co);print(b,bo,c,co,sep='\t',file=f);n+=1
 assert n==sum(rank[c-1][-1]for bo,b in bs.items()for c in {r for t in tuples[b,m]for r in t})
 loc=[]
 with index.open('rb')as ix:
  for r,offsets in sorted(need.items()):
   dr,er,qr,start,cn=rank[r-1];ix.seek(start*8);raw=ix.read(cn*8);assert len(raw)==cn*8;matched=set()
   for off,byte in struct.iter_unpack('<II',raw):
    if off in offsets:loc.append((byte,r,off,dr,er,qr));matched.add(off)
   assert matched==offsets
 assert len(loc)==sum(map(len,need.values())) and len({t[0]for t in loc})==len(loc)
 rows=[]
 with bank.open('rb')as f,mmap.mmap(f.fileno(),0,access=mmap.ACCESS_READ)as mm:
  for byte,r,off,dr,er,qr in sorted(loc):
   d0,e0,q0,rep,c,w=mm[byte:mm.find(b'\n',byte)].decode().split();assert rep=='0' and (int(d0),int(e0),int(q0))==(dr,er,qr);rows.append((r,off,dr,er,qr,w))
 with (p/f'm{m}-words.tsv').open('w')as g:
  print('rank\toffset\td\te\tq\tword',file=g)
  for r in sorted(rows):print(*r,sep='\t',file=g)
print("Complete selected-word resource and geometry cases reconstructed.")
