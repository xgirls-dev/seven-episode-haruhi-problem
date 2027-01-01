#!/usr/bin/env python3
from collections import Counter
from pathlib import Path
from hashlib import sha256
import sys,mmap,struct
bank,observed,l1,h1,l2,h2,l3,h3,meta,index=sys.argv[1:];l1,h1,l2,h2,l3,h3=map(int,(l1,h1,l2,h2,l3,h3))
assert 1<=l1<=h1<l2<=h2<l3<=h3
U,E,Q=55,15,5
p=Counter();ranges={};pos=0
for l in Path(meta).read_text().splitlines():
 d,e,q,start,count=map(int,l.split());key=d,e,q
 assert key not in p and start==pos and count>0
 p[key]=count;ranges[key]=(start,count);pos+=count
assert pos==6016133 and Path(index).stat().st_size==8*pos
ranked=sorted(p,key=lambda k:(p[k],k));rank={k:i+1 for i,k in enumerate(ranked)}
mask=(1<<(U+1))-1
profiles=[(k,1) for k in ranked[l1-1:h1]]+[(k,2) for k in ranked[l2-1:h2]]+[(k,4) for k in ranked[l3-1:h3]]
special=[{(0,0,0,0)}]
for n in range(1,7):
 special.append({(d+a,e+b,q+c,m|f) for d,e,q,m in special[-1] for (a,b,c),f in profiles if d+a<=U and e+b<=E and q+c<=Q})
assert not any(d==U and e==E and m==7 for d,e,q,m in special[6])
dp=[[[0]*(Q+1) for e in range(E+1)] for n in range(6)];dp[0][0][0]=1
eligible={}
for a,b,c in reversed(ranked[h3:]):
 for n in range(1,6):
  for e in range(b,E+1):
   for q in range(c,Q+1):
    dp[n][e][q]|=(dp[n-1][e-b][q-c]<<a)&mask
 zs=[]
 for z in range(3,6):
  for sd,se,sq,m in special[z]:
   if m!=7:continue
   d=U-a-sd;e=E-b-se;q=Q-c-sq
   if min(d,e,q)<0:continue
   if any(dp[5-z][e][qq]>>d&1 for qq in range(q+1)):zs.append(z);break
 if zs:eligible[a,b,c]=zs
rows=[];selected=[]
with open(index,'rb') as ix:
 for k in eligible:
  start,count=ranges[k];ix.seek(8*start);raw=ix.read(8*count);assert len(raw)==8*count
  for i,off in struct.iter_unpack('<II',raw):selected.append((i,off,k))
selected.sort();assert len({i for i,_,_ in selected})==len(selected)
with open(bank,'rb') as f, mmap.mmap(f.fileno(),0,access=mmap.ACCESS_READ) as mm:
 for i,off,k in selected:
  assert off==0 or mm[off-1]==10
  line=mm[off:mm.find(b'\n',off)].decode();d,e,q,r,c,w=line.split();assert int(r)==0 and (int(d),int(e),int(q))==k
  rows.append(f'root {len(rows)} {i} {d} {e} {q} {rank[k]} {w}')
actual=Path(observed).read_text().splitlines()
assert actual[:6]==['joins 3 8','joins 4 44','joins 5 296','joins 6 2312',f'bank {sum(p.values())}',f'root census {sum(p.values())} {len(rows)}']
assert actual[6:]==rows
words={r.split()[7]:r.split()[3:7] for r in rows}
assert len(words)==len(rows)
assert all(w[::-1] in words and words[w[::-1]]==profile for w,profile in words.items())
print('intervals',l1,h1,l2,h2,l3,h3,'independent ordered census matches:',len(eligible),'profiles',len(rows),'words')
print('sha256',sha256(Path(observed).read_bytes()).hexdigest())
