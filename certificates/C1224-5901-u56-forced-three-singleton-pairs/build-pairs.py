#!/usr/bin/env python3
from pathlib import Path
import csv,struct,mmap,sys,collections
bank,meta,index,counts,folder=map(Path,sys.argv[1:])
rank=sorted([tuple(map(int,l.split()))for l in meta.read_text().splitlines()],key=lambda x:(x[-1],x[:3]));rmap={tuple(r[:3]):i+1 for i,r in enumerate(rank)}
cnt={(int(r['a_rank']),int(r['b_rank'])):r for r in csv.DictReader(counts.open(),delimiter='\t')}
def rd(p):
 with p.open()as f:return list(csv.DictReader(f,delimiter='\t'))
for a in (7,9):
 sel=rd(folder/f'a{a}-scope.tsv');f=rd(folder/f'a{a}-scope-fast.tsv');o=rd(folder/f'a{a}-scope-oracle.tsv')
 key=lambda r:(int(r['rank']),int(r['kept_offset']))
 fields=['rank','kept_offset','placements','union_size','status']
 assert len({key(r)for r in sel})==len(f)==len(o)==len(sel)
 assert {key(r)for r in f}=={key(r)for r in sel}
 assert [{k:r[k]for k in fields}for r in f]==[{k:r[k]for k in fields}for r in o]
 assert all(r['status']in ('excluded','possible')for r in f)
 bs={int(r['kept_offset']):int(r['rank'])for r in f if r['status']=='possible'}
 assert len(bs)==(102 if a==7 else 35)
 ad,ae,aq=rank[a-1][:3];cp={}
 for b in set(bs.values()):
  assert cnt[a,b]['possible_counts']=='3'
  bd,be,bq=rank[b-1][:3];d,e,q=56-3*ad-bd,16-3*ae-be,4-3*aq-bq;cp[b]=[]
  for c in range(b,995):
   cd,ce,cq=rank[c-1][:3]
   if cd>d or ce>e or cq>q:continue
   for dq in range(q-cq+1):
    dr=rmap.get((d-cd,e-ce,dq))
    if dr and dr>=c:cp[b].append((c,dr))
  assert cp[b]
 with (folder/f'a{a}-rank-pairs.tsv').open('w')as f:
  print('b_rank\tc_rank\td_rank',file=f)
  for b in sorted(cp):
   for c,dd in cp[b]:print(b,c,dd,sep='\t',file=f)
 need={a:{16123695 if a==7 else 15293570}}
 with (folder/f'a{a}-cases.tsv').open('w')as f,index.open('rb')as ix:
  print('b_rank\tb_offset\tc_rank\tc_offset',file=f);n=0
  for bo,b in sorted(bs.items()):
   need.setdefault(b,set()).add(bo)
   for c in sorted({r for cd in cp[b]for r in cd}):
    count=rank[c-1][-1];ix.seek(8*rank[c-1][3]);data=ix.read(8*count)
    for co,_ in struct.iter_unpack('<II',data):
     need.setdefault(c,set()).add(co);print(b,bo,c,co,sep='\t',file=f);n+=1
 with bank.open('rb')as f,mmap.mmap(f.fileno(),0,access=mmap.ACCESS_READ)as mm,index.open('rb')as ix,(folder/f'a{a}-words.tsv').open('w')as g:
  print('rank\toffset\td\te\tq\tword',file=g)
  for r,offsets in sorted(need.items()):
   dr,er,qr,start,cn=rank[r-1];ix.seek(start*8);raw=ix.read(cn*8);matched=set()
   for off,byte in struct.iter_unpack('<II',raw):
    if off not in offsets:continue
    d0,e0,q0,rep,c,w=mm[byte:mm.find(b'\n',byte)].decode().split();assert rep=='0' and (int(d0),int(e0),int(q0))==(dr,er,qr);print(r,off,d0,e0,q0,w,sep='\t',file=g);matched.add(off)
   assert offsets==matched
 print('A',a,'forced-three surviving words',len(bs),'B/C word assignments',n)
