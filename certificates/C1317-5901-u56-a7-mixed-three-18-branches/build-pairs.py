#!/usr/bin/env python3
from pathlib import Path
import csv,struct,mmap,sys,collections
bank,meta,index,counts,folder=map(Path,sys.argv[1:])
ranks=sorted([tuple(map(int,l.split()))for l in meta.read_text().splitlines()],key=lambda x:(x[-1],x[:3]));rmap={tuple(x[:3]):i+1 for i,x in enumerate(ranks)}
cnt={(int(r['a_rank']),int(r['b_rank'])):r for r in csv.DictReader(counts.open(),delimiter='\t')}
def rd(p):
 with p.open()as f:return list(csv.DictReader(f,delimiter='\t'))
for a in (7,):
 sel=rd(folder/f'a{a}-scope.tsv');f=rd(folder/f'a{a}-scope-fast.tsv');o=rd(folder/f'a{a}-scope-oracle.tsv')
 key=lambda r:(int(r['rank']),int(r['kept_offset']))
 fields=['rank','kept_offset','placements','union_size','status']
 assert len({key(r)for r in sel})==len(f)==len(o)==len(sel)
 assert {key(r)for r in f}=={key(r)for r in sel}
 assert [{k:r[k]for k in fields}for r in f]==[{k:r[k]for k in fields}for r in o]
 assert all(r['status']in ('excluded','possible')for r in f)
 possible={int(r['kept_offset']):int(r['rank'])for r in f if r['status']=='possible'}
 assert len(possible)==18
 ad,ae,aq=ranks[a-1][:3];assert (ad,ae,aq)==(2,0,0)
 cases=[]
 for bo,b in sorted(possible.items()):
  assert cnt[a,b]['possible_counts']in ('1,2,3','1,2,3,4')
  bd,be,bq=ranks[b-1][:3]
  for c in range(b,995):
   cd,ce,cq=ranks[c-1][:3]
   for eq in range(max(0,5-bq-cq)):
    ee=rmap.get((50-bd-cd,16-be-ce,eq),0)
    if ee>=c:cases.append((b,bo,c,ee))
 assert len(cases)==len(set(cases))==1480
 need={7:{16123695}}
 with (folder/'a7-cases.tsv').open('w')as f,index.open('rb')as ix:
  print('b_rank\tb_offset\tc_rank\td_rank',file=f)
  for b,bo,c,e in sorted(cases):
   print(b,bo,c,e,sep='\t',file=f);need.setdefault(b,set()).add(bo)
   for rr in (c,e):
    n=ranks[rr-1][-1]
    if rr in need and len(need[rr])==n:continue
    ix.seek(8*ranks[rr-1][3]);raw=ix.read(n*8);assert len(raw)==8*n
    need.setdefault(rr,set()).update(off for off,_ in struct.iter_unpack('<II',raw))
 loc=[]
 with index.open('rb')as ix:
  for rr,offs in need.items():
   dr,er,qr,start,n=ranks[rr-1];ix.seek(start*8);raw=ix.read(n*8);matched=set()
   for off,byte in struct.iter_unpack('<II',raw):
    if off in offs:loc.append((byte,rr,off,dr,er,qr));matched.add(off)
   assert matched==offs
 rows=[]
 with bank.open('rb')as f,mmap.mmap(f.fileno(),0,access=mmap.ACCESS_READ)as mm:
  for byte,rr,off,dr,er,qr in sorted(loc):
   d0,e0,q0,rep,c,w=mm[byte:mm.find(b'\n',byte)].decode().split();assert rep=='0'and (int(d0),int(e0),int(q0))==(dr,er,qr);rows.append((rr,off,dr,er,qr,w))
 with (folder/'a7-words.tsv').open('w')as g:
  print('rank\toffset\td\te\tq\tword',file=g)
  for row in sorted(rows):print(*row,sep='\t',file=g)
 print('18 selected B words and 1480 exact resource tuples reconstructed.')
