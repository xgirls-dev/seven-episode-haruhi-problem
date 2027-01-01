#!/usr/bin/env python3
from pathlib import Path
import csv,struct,mmap,sys
bank,meta,index,counts,p=map(Path,sys.argv[1:])
rank=sorted([tuple(map(int,l.split()))for l in meta.read_text().splitlines()],key=lambda x:(x[-1],x[:3]));rmap={tuple(r[:3]):i+1 for i,r in enumerate(rank)}
cnt={(int(r['a_rank']),int(r['b_rank'])):r for r in csv.DictReader(counts.open(),delimiter='\t')}
a=9;bset={289,306,311};ad,ae,aq=rank[a-1][:3]
bs={int(r['kept_offset']):int(r['rank']) for r in csv.DictReader((p/'a9-selected.tsv').open(),delimiter='\t')if int(r['rank'])in bset}
assert len(bs)==128==sum(rank[b-1][-1]for b in bset)
cp={};c4={}
for b in bset:
 assert cnt[a,b]['possible_counts']=='3,4'
 bd,be,bq=rank[b-1][:3];d,e,q=56-3*ad-bd,16-3*ae-be,4-3*aq-bq;cp[b]=[]
 for c in range(b,995):
  cd,ce,cq=rank[c-1][:3]
  if cd>d or ce>e or cq>q:continue
  for dq in range(q-cq+1):
   dr=rmap.get((d-cd,e-ce,dq))
   if dr and dr>=c:cp[b].append((c,dr))
 c4[b]=[rmap[56-4*ad-bd,16-4*ae-be,cq]for cq in range(5-bq-4*aq)if (56-4*ad-bd,16-4*ae-be,cq)in rmap and rmap[56-4*ad-bd,16-4*ae-be,cq]>=b]
 assert cp[b] and c4[b]
need={9:{15293570}}
with (p/'a9-three.tsv').open('w')as f:
 print('b_rank\tb_offset\tc_rank\td_rank',file=f)
 for b,pairs in sorted(cp.items()):
  bo=next(i for i,r in bs.items()if r==b);need.setdefault(b,set()).add(bo)
  for c,dd in pairs:print(b,bo,c,dd,sep='\t',file=f)
assert sum(len(x)for x in cp.values())==20
with (p/'a9-four.tsv').open('w')as f,index.open('rb')as ix:
 print('b_rank\tb_offset\tc_rank\tc_offset',file=f);n=0
 for bo,b in sorted(bs.items()):
  need.setdefault(b,set()).add(bo)
  for c in c4[b]:
   count=rank[c-1][-1];ix.seek(8*rank[c-1][3]);raw=ix.read(8*count);assert len(raw)==8*count
   for co,_ in struct.iter_unpack('<II',raw):
    need.setdefault(c,set()).add(co);print(b,bo,c,co,sep='\t',file=f);n+=1
 assert n==145128
 for c in {r for ps in cp.values()for pair in ps for r in pair}:
  count=rank[c-1][-1];ix.seek(8*rank[c-1][3]);raw=ix.read(8*count);assert len(raw)==8*count;need.setdefault(c,set()).update(co for co,_ in struct.iter_unpack('<II',raw))
# Collect all exact locations, then read the bank in monotone byte order.
loc=[]
with index.open('rb')as ix:
 for r,offsets in sorted(need.items()):
  dr,er,qr,start,cn=rank[r-1];ix.seek(start*8);raw=ix.read(cn*8);assert len(raw)==cn*8;matched=set()
  for off,byte in struct.iter_unpack('<II',raw):
   if off in offsets:loc.append((byte,r,off,dr,er,qr));matched.add(off)
  assert offsets==matched
assert len(loc)==sum(map(len,need.values())) and len({t[0]for t in loc})==len(loc)
rows=[]
with bank.open('rb')as f,mmap.mmap(f.fileno(),0,access=mmap.ACCESS_READ)as mm:
 for byte,r,off,dr,er,qr in sorted(loc):
  d0,e0,q0,rep,c,w=mm[byte:mm.find(b'\n',byte)].decode().split();assert rep=='0' and (int(d0),int(e0),int(q0))==(dr,er,qr);rows.append((r,off,dr,er,qr,w))
with (p/'a9-words.tsv').open('w')as g:
 print('rank\toffset\td\te\tq\tword',file=g)
 for row in sorted(rows):print(*row,sep='\t',file=g)
print('Three complete B ranks, 128 words; 20 count-three rank-pair instances; 145,128 count-four word pair assignments.')
