#!/usr/bin/env python3
"""Coalesce adjacent exact audited intervals without changing coverage or depth sums.

Input is the already-audited sorted interval ledger. This is not a search or
an auditor of search correctness: it only preserves the exact union and sums.
Keep the input hash (and original immutable replay ledger) as provenance.
"""
from pathlib import Path
import sys
from hashlib import sha256
header="S\tpattern\troot\tkept_offset\tshard\tjoin\ttarget\tstart\tstop\tdepth_1\tdepth_2\tdepth_3\tdepth_4\tdepth_5\tdepth_6"
assert len(sys.argv)==3, "usage: input.tsv output.tsv"
source=Path(sys.argv[1]); dest=Path(sys.argv[2]); assert source.resolve()!=dest.resolve()
raw=source.read_bytes(); lines=raw.decode().splitlines();assert lines and lines[0]==header
out=[];prev=None;slots=0;vis=[0]*5;keys={}
for l in lines[1:]:
 r=list(map(int,l.split()));assert len(r)==15 and min(r)>=0 and r[0]==0 and r[1] in (0,1) and 0<=r[7]<r[8]<=2116749 and r[9]==1 and r[-1]==0
 key=tuple(r[:7]);identity=(r[1],r[2],r[4]);assert keys.setdefault(identity,key)==key
 if prev is not None:
  assert (prev[1],prev[2],prev[4])<identity or (tuple(prev[:7])==key and prev[8]<=r[7]), "unsorted or overlapping intervals"
 slots+=r[8]-r[7]
 for i in range(5):vis[i]+=r[10+i]
 if prev is not None and tuple(prev[:7])==key and prev[8]==r[7]:
  prev[8]=r[8]
  for i in range(10,15):prev[i]+=r[i]
 else:
  prev=r;out.append(r)
assert sum(r[8]-r[7] for r in out)==slots
assert [sum(r[10+i] for r in out) for i in range(5)]==vis
data=(header+'\n'+''.join('\t'.join(map(str,r))+'\n' for r in out)).encode()
dest.write_bytes(data)
print('input',len(lines)-1,sha256(raw).hexdigest(),'output',len(out),sha256(data).hexdigest(),'offset slots',slots)
