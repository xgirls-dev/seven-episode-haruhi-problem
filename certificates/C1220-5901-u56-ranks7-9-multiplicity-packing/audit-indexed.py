#!/usr/bin/env python3
"""Construct exact grouped minimum-outside anchor censuses from audited resource modes and literal profile index."""
from pathlib import Path
import sys,csv,mmap,struct,hashlib,collections
bank,metadata,index,modes,out=map(Path,sys.argv[1:]);out.mkdir(exist_ok=True)
p=[];pos=0
for l in metadata.read_text().splitlines():
 d,e,q,start,n=map(int,l.split());assert start==pos and n>0;p.append((n,(d,e,q),start));pos+=n
assert pos==18150641 and len(p)==994 and index.stat().st_size==8*pos
rank=sorted(p,key=lambda x:(x[0],x[1]))
bands=collections.defaultdict(list)
for r in csv.DictReader(modes.open(),delimiter='\t'):
 if r['resource_feasible']=='1':bands[int(r['a_lo']),int(r['a_hi'])].append(int(r['b_rank']))
with bank.open('rb') as f,mmap.mmap(f.fileno(),0,access=mmap.ACCESS_READ) as mm,index.open('rb') as ix:
 for (lo,hi),rs in bands.items():
  selected=[]
  for r in rs:
   n,k,start=rank[r-1];ix.seek(8*start);raw=ix.read(8*n);assert len(raw)==8*n
   selected.extend((i,off,k,r) for i,off in struct.iter_unpack('<II',raw))
  selected.sort();assert len({i for i,_,_,_ in selected})==len(selected)
  rows=[];words={}
  for i,off,k,r in selected:
   assert off==0 or mm[off-1]==10
   line=mm[off:mm.find(b'\n',off)].decode();d,e,q,rr,c,w=line.split();assert int(rr)==0 and (int(d),int(e),int(q))==k and w not in words
   words[w]=(k,r);rows.append(f'root {len(rows)} {i} {d} {e} {q} {r} {w}')
  assert all(w[::-1] in words and words[w[::-1]]==x for w,x in words.items())
  dest=out/f'a{lo}-{hi}-census.txt'
  dest.write_text('\n'.join(['joins 3 8','joins 4 44','joins 5 296','joins 6 2312',f'bank {pos}',f'root census {pos} {len(rows)}',*rows])+'\n')
  print(lo,hi,len(rows),6*len(rows),hashlib.sha256(dest.read_bytes()).hexdigest(),flush=True)
