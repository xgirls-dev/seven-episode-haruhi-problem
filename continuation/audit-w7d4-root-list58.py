"""Audit ordered completed root rows for one U58 pattern. Capped/incomplete roots receive no credit."""
import sys
from pathlib import Path
from hashlib import sha256
p,lo,hi=map(int,sys.argv[1:4])
raw=Path(sys.argv[4]).read_bytes()
assert sha256(raw).hexdigest()=="a74c0adf1b53b718ea4c31005f092f29a94b260c89ffcb2ad93dd3825bc07659"
roots=raw.decode().splitlines()[6:]
assert len(roots)==1327 and 0<=lo<hi<=len(roots) and p in (0,1,2)
out=Path(sys.argv[5]).read_text().splitlines()
logs=Path(sys.argv[6]).read_text().splitlines()
assert out[:6]==raw.decode().splitlines()[:6]
keys=list(range(lo,hi)) if len(sys.argv)==7 else list(map(int,Path(sys.argv[7]).read_text().split()))
assert keys and keys==sorted(set(keys)) and all(lo<=i<hi for i in keys)
rows=[];skips=[];cursor=0;pending=False
for line in logs:
 a=line.split()
 assert a and a[0] in ("root-start","root-done","root-skip"),line
 i,k=map(int,a[1:3])
 assert cursor<len(keys) and i==keys[cursor] and lo<=i<hi and roots[i].split()[2]==str(k)
 if a[0]=="root-start":
  assert not pending and len(a)==3
  pending=True
 else:
  assert pending
  if a[0]=="root-skip":
   assert len(a)==3;skips.append(i)
  else:
   v=list(map(int,a[3:]));assert len(v)==5 and min(v)>=0 and v[0]==1 and v[-1]==0
   rows.append((p,i,k,*v))
  pending=False;cursor+=1
if len(out)>6:
 assert len(out)==7 and not pending and cursor==len(keys)
 types=((3,0,0,1),(2,1,1,0),(1,3,0,0))[p]
 assert list(map(int,out[6].split()))==[*types,*[sum(r[i] for r in rows) for i in range(3,8)]]
print(f"exact {len(rows)}, capped {len(skips)}, next {cursor}, gaps {skips}",file=sys.stderr)
for r in rows: print(*r,sep="\t")
