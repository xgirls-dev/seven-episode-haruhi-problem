#!/usr/bin/env python3
from pathlib import Path
import csv,mmap,struct,sys,hashlib,collections
bank,meta,index,counts,out=map(Path,sys.argv[1:])
rank=sorted([tuple(map(int,l.split()))for l in meta.read_text().splitlines()],key=lambda x:(x[-1],x[:3]));chosen=collections.defaultdict(list)
for r in csv.DictReader(counts.open(),delimiter='\t'):
 if r['feasible']=='1':chosen[int(r['a_rank'])].append((int(r['b_rank']),int(r['min_a'])))
with bank.open('rb')as f,mmap.mmap(f.fileno(),0,access=mmap.ACCESS_READ)as mm,index.open('rb')as ix:
 for a,cs in sorted(chosen.items()):
  ar=rank[a-1];ix.seek(8*ar[3]);raw=ix.read(8*ar[-1]);assert len(raw)==8*ar[-1]
  lines=[]
  for off,byte in struct.iter_unpack('<II',raw):
   aa=mm[byte:mm.find(b'\n',byte)].decode().split();assert tuple(map(int,aa[:3]))==ar[:3]and aa[3]=='0';lines.append((a,off,*aa[:3],aa[-1]))
  aw=out/f'a{a}-words.tsv';aw.write_text(''.join('\t'.join(map(str,r))+'\n'for r in sorted(lines,key=lambda r:r[1])))
  rows=[]
  for b,m in cs:
   r=rank[b-1];ix.seek(r[3]*8);data=ix.read(r[-1]*8);assert len(data)==r[-1]*8
   for i,bo in struct.iter_unpack('<II',data):
    line=mm[bo:mm.find(b'\n',bo)].decode().split();assert tuple(map(int,line[:3]))==r[:3]and line[3]=='0'
    rows.append((i,b,*line[:3],line[-1],m))
  sw=out/f'a{a}-selected.tsv'
  with sw.open('w')as g:
   print('rank\tkept_offset\td\te\tq\tword\tmin_a',file=g)
   for i,b,*rest in sorted(rows):print(b,i,*rest,sep='\t',file=g)
  print(a,len(rows),hashlib.sha256(aw.read_bytes()).hexdigest(),hashlib.sha256(sw.read_bytes()).hexdigest(),flush=True)
