#!/usr/bin/env python3
from pathlib import Path
import csv,collections,hashlib,struct,mmap,sys
bank,meta,index,counts,censuses,out=map(Path,sys.argv[1:])
profiles=[tuple(map(int,l.split()))for l in meta.read_text().splitlines()]
rank=sorted(profiles,key=lambda r:(r[-1],r[:3]));assert len(rank)==994
expected={7:(206,16123695,2,0,0,'5A5A5A5A3A5A5A5A5'),9:(181,15293570,4,0,0,'5A5A5A5A3A5A5A5A3A5A5A5A5')}
with bank.open('rb')as f,mmap.mmap(f.fileno(),0,access=mmap.ACCESS_READ)as mm,index.open('rb')as ix:
 for a,(_,i,d,e,q,w)in expected.items():
  row=rank[a-1];assert row[:3]==(d,e,q) and row[-1]==1
  ix.seek(8*row[3]);off,byte=struct.unpack('<II',ix.read(8));assert off==i
  dd,ee,qq,rep,c,word=mm[byte:mm.find(b'\n',byte)].decode().split()
  assert (int(dd),int(ee),int(qq),rep,word)==(d,e,q,'0',w)
m={(int(r['a_rank']),int(r['b_rank'])):int(r['min_a'])for r in csv.DictReader(counts.open(),delimiter='\t')}
heavy={648,754,835,870,887}
hashes={7:('91a0b51150af8ee4703e7bf5250806e13ec8250c1484df41be3100a55561b1dd','88959ca146cb39490a34382d6e20851ee12786d41e113a98b323f86605ce8071',1950),9:('3f9b69b9932454ffa8f3c2ea256986d30ad5de5c7292b01324ad2b6e64571fe4','4befcb37e1468098af10c2f10048f310a2e2a99c41455ab4a868bd550ea94852',16416)}
for a in (7,9):
 c=censuses/f'a{a}-{a}-census.txt';assert hashlib.sha256(c.read_bytes()).hexdigest()==hashes[a][0]
 n=0;dest=out/f'a{a}-selected.tsv'
 with dest.open('w')as f:
  print('rank\tkept_offset\td\te\tq\tword\tmin_a',file=f)
  for l in c.read_text().splitlines()[6:]:
   _,i,off,d,e,q,r,w=l.split();r=int(r)
   if a==9 and r in heavy:continue
   print(r,off,d,e,q,w,m[a,r],sep='\t',file=f);n+=1
 assert n==hashes[a][2] and hashlib.sha256(dest.read_bytes()).hexdigest()==hashes[a][1]
print('Singleton A words verified and both exact distinct alternate censuses selected.')
