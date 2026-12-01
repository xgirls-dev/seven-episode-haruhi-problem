from pathlib import Path
from itertools import permutations
import hashlib,sys,os
grid_path,goals_path,*files=sys.argv[1:]
assert 1<=len(files)<=2
mode="full"
grid=Path(grid_path).read_bytes()
goals=Path(goals_path).read_bytes()
target_count=8
assert hashlib.sha256(grid).hexdigest()=="73c4d97d7fd1c2bd034630e5806a890b3633bd7e6e97d31551481091aa3ca95d"
assert hashlib.sha256(goals).hexdigest()=="53a319c52f9bf2c801d8f852cfb8cc865ef3858cfcb3a3d1f556f2372a02f59a"
lines=grid.decode().splitlines()
cat=[]
for s in lines[12:]:
 h,d,e,size,*rows=s.split()
 h,d,size=map(int,(h,d,size));r=5+2*h-d
 assert size==len(rows)==6*r-h and rows[0]=="0123456"
 cat.append((h,d,r,e,rows))
assert len(cat)==27772
P=list(map("".join,permutations("0123456")))
g=goals.decode().splitlines()
row=[list(map(int,l.split()))for l in g[:18]]
T=[tuple(map(int,l.split()))for l in g[19:]]
assert list(map(len,row))==[103]*18 and int(g[18])==len(T)==target_count and len(T)==len(set(T))
def cyc(p):
 i=p.index("0"); return p[i:]+p[:i]
def real_witness(k,H,ts):
 assert len(ts)==k
 hs=[0];rs=[0];d0=0;owned=set();exit=None
 for i,t in ts:
  assert 0<=i<len(cat) and 0<=t<len(P)
  h,d,r,e,rr=cat[i];p=P[t]
  if exit is None:assert t==0
  else:
   seam=min(j for j in range(1,8) if exit[j:]==p[:7-j])
   assert seam==4
  Q=[cyc("".join(p[int(c)]for c in q))for q in rr]
  assert len(Q)==len(set(Q)) and owned.isdisjoint(Q)
  owned.update(Q);exit="".join(p[int(c)]for c in e)
  hs.append(hs[-1]+h);rs.append(rs[-1]+r);d0+=d
 assert hs[-1]==H and d0==8 and rs[-1]==5*k+2*H-8
 assert len(owned)==6*rs[-1]-H
 assert H+6*(k-1)<=102
 for i in range(k):
  for j in range(i+1,k+1):
   assert rs[j]-rs[i]<=row[j-i-1][hs[j]-hs[i]]
sets=[]
for f in files:
 p=Path(f);W={};bins={};sealed=None;count=0
 for l in p.read_text().splitlines():
  tag,*v=l.split()
  if tag=="START":assert v==[str(target_count)];count+=1
  elif tag=="WITNESS":
   k,h=map(int,v[:2]);key=(k,h)
   assert key in T and key not in W
   W[key]=[tuple(map(int,t.split(":")))for t in v[2:]]
   real_witness(k,h,W[key])
  elif tag=="BIN":
   k,h,b=map(int,v);key=(k,h)
   assert key in T and key not in bins and b in (0,1)
   bins[key]=b
  elif tag=="COMPLETE":
   assert sealed is None
   sealed=tuple(map(int,v));assert sealed[0]>=len(W) and sealed[1]==len(W)
  else:raise AssertionError(l)
 assert count==1
 if mode=="full":
  assert sealed is not None and list(bins)==T
  assert set(k for k,v in bins.items()if v)==set(W)
  sets.append(bins)
 print(f"{p}: {len(W)} validated witnesses; {len(bins)} final bins; completed={sealed is not None}")
if len(sets)>1:
 assert all(a==sets[0]for a in sets)
 print("Both completed modes agree on every cap target.")
