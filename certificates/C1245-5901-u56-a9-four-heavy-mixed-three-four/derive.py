#!/usr/bin/env python3
from pathlib import Path
import csv,struct,mmap,sys,collections
bank,meta,index,p=map(Path,sys.argv[1:])
rank=sorted([tuple(map(int,l.split()))for l in meta.read_text().splitlines()],key=lambda x:(x[-1],x[:3]));rmap={tuple(r[:3]):i+1 for i,r in enumerate(rank)}
def rd(n):
 with (p/n).open()as f:return list(csv.DictReader(f,delimiter='\t'))
f=rd('a9-scope-fast.tsv');o=rd('a9-scope-oracle.tsv');sel=rd('a9-scope.tsv')
fields=['rank','kept_offset','placements','union_size','status'];key=lambda r:(int(r['rank']),int(r['kept_offset']))
assert len(f)==len(o)==len(sel)==65 and len({key(r)for r in f})==65 and {key(r)for r in f}=={key(r)for r in sel}
assert [{k:r[k]for k in fields}for r in f]==[{k:r[k]for k in fields}for r in o] and all(r['status']in ('possible','excluded')for r in f)
bs={int(r['kept_offset']):int(r['rank'])for r in f if r['status']=='possible'};assert len(bs)==61
a=9;ad,ae,aq=rank[a-1][:3];cp={};c4={};counts={(int(r['a_rank']),int(r['b_rank'])):r for r in rd('counts.tsv')}
for b in set(bs.values()):
 assert counts[a,b]['possible_counts']=='3,4'
 bd,be,bq=rank[b-1][:3];d,e,q=56-3*ad-bd,16-3*ae-be,4-3*aq-bq;cp[b]=[]
 for c in range(b,995):
  cd,ce,cq=rank[c-1][:3]
  if cd>d or ce>e or cq>q:continue
  for dq in range(q-cq+1):
   dr=rmap.get((d-cd,e-ce,dq))
   if dr and dr>=c:cp[b].append((c,dr))
 c4[b]=[rmap[56-4*ad-bd,16-4*ae-be,cq]for cq in range(5-bq-4*aq)if (56-4*ad-bd,16-4*ae-be,cq)in rmap and rmap[56-4*ad-bd,16-4*ae-be,cq]>=b]
 assert cp[b] and c4[b]
with (p/'a9-rank-pairs.tsv').open('w')as f:
 print('b_rank\tc_rank\td_rank',file=f)
 for b,ps in sorted(cp.items()):
  for c,d in ps:print(b,c,d,sep='\t',file=f)
need={a:{15293570}}
for scope in (3,4):
 with (p/f'a9-{scope}-cases.tsv').open('w')as f,index.open('rb')as ix:
  print('b_rank\tb_offset\tc_rank\tc_offset',file=f);n=0
  for bo,b in sorted(bs.items()):
   need.setdefault(b,set()).add(bo)
   cs=sorted({r for pair in cp[b]for r in pair})if scope==3 else c4[b]
   for c in cs:
    count=rank[c-1][-1];ix.seek(8*rank[c-1][3]);raw=ix.read(8*count);assert len(raw)==8*count
    for co,_ in struct.iter_unpack('<II',raw):
     need.setdefault(c,set()).add(co);print(b,bo,c,co,sep='\t',file=f);n+=1
  assert n==(587784 if scope==3 else 1962183)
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
print('65 original words, 61 after singleton packing; all count-three/four cases selected.')
