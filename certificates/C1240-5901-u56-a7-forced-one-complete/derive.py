#!/usr/bin/env python3
from pathlib import Path
import csv,struct,mmap,sys,collections,hashlib
from functools import lru_cache
bank,meta,index,p=map(Path,sys.argv[1:]);rank=sorted([tuple(map(int,l.split()))for l in meta.read_text().splitlines()],key=lambda x:(x[-1],x[:3]));rm={r[:3]:i+1 for i,r in enumerate(rank)};assert len(rank)==994
a=7;ad,ae,aq=rank[a-1][:3];assert (ad,ae,aq)==(2,0,0);bset={8,17,22,25,26,57,58,67,68,74,124}
counts={(int(r['a_rank']),int(r['b_rank'])):r for r in csv.DictReader((p/'counts.tsv').open(),delimiter='\t')};assert all(counts[a,b]['possible_counts']=='1'for b in bset)
s=[r for r in csv.DictReader((p/'a7-selected.tsv').open(),delimiter='\t')if int(r['rank'])in bset];assert len(s)==34 and all(int(r['min_a'])==1 for r in s)
bs={int(r['kept_offset']):int(r['rank'])for r in s};assert len(bs)==34 and sum(rank[b-1][-1]for b in bset)==34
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
for b in sorted(bset):
 bd,be,bq=rank[b-1][:3];d,e,q=56-ad-bd,16-ae-be,4-aq-bq
 left=asc(b,4,d,e,q);right=desc(b,994,4,d,e,q);assert left==right and left;tuples[b]=left
assert sum(map(len,tuples.values()))==95
with (p/'tuples.tsv').open('w')as f:
 print('b_rank\tc\td\te\tf',file=f)
 for b,ts in sorted(tuples.items()):
  for t in sorted(ts):print(b,*t,sep='\t',file=f)
assert hashlib.sha256((p/'tuples.tsv').read_bytes()).hexdigest()=='a103c4d0b36df43d073c2930d639265708512bd0842a12c08e3de8892a562c3b'
need={7:{16123695}}
with (p/'bc-cases.tsv').open('w')as f,index.open('rb')as ix:
 print('b_rank\tb_offset\tc_rank\tc_offset',file=f)
 for bo,b in sorted(bs.items()):
  need.setdefault(b,set()).add(bo)
  for c in sorted({r for t in tuples[b]for r in t}):
   cn=rank[c-1][-1];ix.seek(8*rank[c-1][3]);raw=ix.read(cn*8);assert len(raw)==cn*8
   for co,_ in struct.iter_unpack('<II',raw):need.setdefault(c,set()).add(co);print(b,bo,c,co,sep='\t',file=f)
loc=[]
with index.open('rb')as ix:
 for r,offsets in sorted(need.items()):
  dr,er,qr,start,cn=rank[r-1];ix.seek(start*8);raw=ix.read(cn*8);assert len(raw)==cn*8;matched=set()
  for off,byte in struct.iter_unpack('<II',raw):
   if off in offsets:loc.append((byte,r,off,dr,er,qr));matched.add(off)
  assert matched==offsets
assert len(loc)==sum(map(len,need.values()))
rows=[]
with bank.open('rb')as f,mmap.mmap(f.fileno(),0,access=mmap.ACCESS_READ)as mm:
 for byte,r,off,dr,er,qr in sorted(loc):
  d0,e0,q0,rep,c,w=mm[byte:mm.find(b'\n',byte)].decode().split();assert rep=='0' and (int(d0),int(e0),int(q0))==(dr,er,qr);rows.append((r,off,dr,er,qr,w))
with (p/'words.tsv').open('w')as g:
 print('rank\toffset\td\te\tq\tword',file=g)
 for row in sorted(rows):print(*row,sep='\t',file=g)
print('All 34 B words and 95 exact outside resource tuples selected.')
