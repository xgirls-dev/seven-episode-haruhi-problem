#!/usr/bin/env python3
from pathlib import Path
from itertools import permutations
from collections import defaultdict
import csv,sys,numpy as np
census,targets,meta,index,shapes,prefix=map(Path,sys.argv[1:7])
root,pat,pos=map(int,sys.argv[7:10]);outdir=Path(sys.argv[10]);outdir.mkdir(parents=True,exist_ok=True)
states=list(permutations(range(7))); classes={u:i for i,u in enumerate(states[:720])}
def cl(s):i=s.index(0);return s[i:]+s[:i]
def literal(w):
 s=tuple(range(7));mask={cl(s)}
 for c in w:
  if c=='A':s=(s[2],s[3],s[4],s[5],s[1],s[0],s[6]);assert cl(s) not in mask;mask.add(cl(s))
  else:
   for _ in range(int(c)):s=s[1:6]+s[:1]+s[6:];assert cl(s) not in mask;mask.add(cl(s))
 return s,mask
c=[l.split() for l in census.read_text().splitlines()if l.startswith('root ')and len(l.split())==8]
rank=int(c[root][6]);end,mask=literal(c[root][7])
if pos:
 end=(5,4,3,2,1,0,6);mask={cl(u[:6][::-1]+u[6:])for u in mask}
by=defaultdict(set)
for l in prefix.open():
 a,b,c,d,j,k,h,depth=map(int,l.split())
 if depth==1:
  assert a==rank and c==d==k==h==0;by[j].add(b)
meta=sorted([tuple(map(int,l.split()))for l in meta.read_text().splitlines()],key=lambda x:(x[-1],x[:3]))
N=18150641
idx=np.memmap(index,dtype=[('line','<u4'),('offset','<u4')],mode='r');shape=np.memmap(shapes,dtype='<u8',mode='r',shape=(N,13));assert len(idx)==N and sum(t[-1]for t in meta)==N
line_rank=np.zeros(N,dtype=np.uint16)
for rr,(_,_,_,lo,n) in enumerate(meta,1):
 ids=idx[lo:lo+n]['line'];assert np.all(line_rank[ids]==0);line_rank[ids]=rr
assert np.count_nonzero(line_rank)==N
print('root\tpattern\tshard\tseam\ttarget\teligible_words\tdisjoint_words',flush=True)
rows=[]
if not pos:rows=[r for r in csv.DictReader(targets.open(),delimiter='\t')if int(r['root'])==root and int(r['pattern'])==pat]
else:
 for j in (3,4 if pat else 5):
  for tid,t in enumerate(states):
   if t[:6-j]!=end[j:6]:continue
   stream=end[:6]+t[6-j:6]
   if any(len(set(stream[k:k+6]))==6 for k in range(1,j)):continue
   rows.append({'shard':str(len(rows)),'target':str(tid),'seam':str(j)})
 assert len(rows)==(52 if pat else 304)
queries={};files={}
for j in (3,4 if pat else 5):
 ts=[]
 for r in rows:
  if int(r['seam'])!=j:continue
  z=int(r['shard']);tid=int(r['target']);t=states[tid]
  assert t[:6-j]==end[j:6]
  stream=end[:6]+t[6-j:6];assert not any(len(set(stream[k:k+6]))==6 for k in range(1,j))
  if cl(t) in mask:ts.append((z,tid,None));continue
  inv={v:i for i,v in enumerate(t)}
  nm=np.zeros(12,dtype=np.uint64)
  for u in mask:
   k=classes[cl(tuple(inv[x]for x in u))]
   nm[k//64]|=np.uint64(1)<<np.uint64(k%64)
  ts.append((z,tid,nm))
 permitted=np.zeros(len(meta)+1,dtype=bool);permitted[list(by[j])]=True
 queries[j]=(ts,permitted,[0]*len(ts),0)
 for z,tid,m in ts:files[z]=(outdir/f'r{root}p{pat}j{pos}-z{z}.bin').open('wb')
for lo in range(0,N,32768):
 hi=min(N,lo+32768);ranks=line_rank[lo:hi];sh=shape[lo:hi,:12]
 for j,(ts,permitted,counts,total) in queries.items():
  valid=permitted[ranks];a=sh[valid];ids=np.flatnonzero(valid).astype('<u4')+np.uint32(lo);total+=len(a)
  for k,(_,_,m) in enumerate(ts):
   if m is not None:
    disjoint=~np.any(a&m,axis=1);counts[k]+=int(np.count_nonzero(disjoint));files[ts[k][0]].write(ids[disjoint].tobytes())
  queries[j]=(ts,permitted,counts,total)
for j,(ts,permitted,counts,total) in queries.items():
 assert total==sum(meta[r-1][-1]for r in by[j])
 for (z,tid,m),count in zip(ts,counts):print(root,pat,z,j,tid,0 if m is None else total,count,sep='\t',flush=True)

for f in files.values():f.close()
