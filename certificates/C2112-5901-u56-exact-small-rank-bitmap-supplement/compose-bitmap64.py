#!/usr/bin/env python3
from pathlib import Path
import argparse,shutil,hashlib
ap=argparse.ArgumentParser();ap.add_argument('small_bin',type=Path);ap.add_argument('small_meta',type=Path);ap.add_argument('large_bin',type=Path);ap.add_argument('large_meta',type=Path);ap.add_argument('out_bin',type=Path);ap.add_argument('out_meta',type=Path);a=ap.parse_args()
def digest(p):
 h=hashlib.sha256()
 with p.open('rb')as f:
  for b in iter(lambda:f.read(1<<20),b''):h.update(b)
 return h.hexdigest()
def parse(meta,binpath,lo,hi):
 lines=meta.read_text().splitlines();rank=0;offset=0
 for l in lines[1:]:
  x=l.split('\t');r,n,k,o,m=map(int,x[:5]);assert rank<r and lo<=n<hi and k==(n+63)//64 and offset==o and 0<=m<=256 and len(x)==17+m
  rank=r;offset+=k*m
 assert offset*8==binpath.stat().st_size
 return lines,offset
s,k=parse(a.small_meta,a.small_bin,64,4096);o,j=parse(a.large_meta,a.large_bin,4096,10**9)
assert s[0]==o[0]and int(s[-1].split()[0])<int(o[1].split()[0])
for l in o[1:]:
 x=l.split('\t');x[3]=str(int(x[3])+k);s.append('\t'.join(x))
with a.out_bin.open('wb')as w:
 for p in [a.small_bin,a.large_bin]:
  with p.open('rb')as r:shutil.copyfileobj(r,w,1<<20)
a.out_meta.write_text('\n'.join(s)+'\n')
parse(a.out_meta,a.out_bin,64,10**9)
print(f'{len(s)-1} ranks; {a.out_bin.stat().st_size} bytes; {digest(a.out_bin)} {digest(a.out_meta)}')
