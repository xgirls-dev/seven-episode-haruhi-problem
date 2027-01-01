#!/usr/bin/env python3
from pathlib import Path
import csv,struct,mmap,sys
bank,meta,index,p=map(Path,sys.argv[1:5]);rank=sorted([tuple(map(int,l.split()))for l in meta.read_text().splitlines()],key=lambda x:(x[-1],x[:3]));rm={r[:3]:i+1 for i,r in enumerate(rank)};assert len(rank)==994
a=9;ad,ae,aq=rank[a-1][:3];assert (ad,ae,aq)==(4,0,0)
counts={(int(r['a_rank']),int(r['b_rank'])):r for r in csv.DictReader((p/'counts.tsv').open(),delimiter='\t')}
assert counts[a,88]['possible_counts']==counts[a,120]['possible_counts']=='2,3,4'
allrows=[r for r in csv.DictReader((p/'a9-selected.tsv').open(),delimiter='\t')if int(r['rank'])in (88,120)];assert len(allrows)==10 and all(int(r['min_a'])==2 for r in allrows)
assert sum(rank[b-1][-1]for b in (88,120))==10
with (p/'scope.tsv').open('w')as f:
 w=csv.DictWriter(f,fieldnames=list(allrows[0]),delimiter='\t',lineterminator='\n');w.writeheader();w.writerows(allrows)
if len(sys.argv)==5:sys.exit()
r=lambda n:list(csv.DictReader((p/n).open(),delimiter='\t'))
f,o=r('scope-fast.tsv'),r('scope-oracle.tsv')
assert len(f)==len(o)==10
fields=('rank','kept_offset','placements','union_size','status')
assert all(all(x[k]==y[k]for k in fields)and x['status']in ('possible','excluded')for x,y in zip(f,o))
survivors={(int(x['rank']),int(x['kept_offset']))for x in f if x['status']=='possible'}
assert survivors=={(88,14943789),(88,15056849),(120,9860120),(120,13313218),(120,13473160),(120,14534714)}
selected=[x for x in allrows if (int(x['rank']),int(x['kept_offset']))in survivors];assert len(selected)==6
bs={int(r['kept_offset']):int(r['rank'])for r in selected};assert len(bs)==6
higher=[]
for r in selected:
 for m in map(int,counts[a,int(r['rank'])]['possible_counts'].split(',')):
  if m==2:continue
  z=dict(r);z['min_a']=m;higher.append(z)
assert len(higher)==12
with (p/'higher.tsv').open('w')as f:
 w=csv.DictWriter(f,fieldnames=list(higher[0]),delimiter='\t',lineterminator='\n');w.writeheader();w.writerows(higher)
# Exact C minimum from the two remaining sorted outside blocks D,E.
# Independently build the maximum possible minimum rank of two-block residuals.
best={}
for i,r in enumerate(rank,1):
 d,e,q=r[:3]
 for j in range(i,995):
  dd,ee,qq=rank[j-1][:3];k=(d+dd,e+ee,q+qq)
  if k[0]<=56 and k[1]<=16 and k[2]<=4:best[k]=max(best.get(k,0),i)
cs={}
for b in (88,120):
 bd,be,bq=rank[b-1][:3];D,E,Q=56-2*ad-bd,16-2*ae-be,4-2*aq-bq
 left=set();right=set()
 for c in range(b,995):
  cd,ce,cq=rank[c-1][:3];d,e,q=D-cd,E-ce,Q-cq
  if min(d,e,q)<0:continue
  if any(best.get((d,e,j),0)>=c for j in range(q+1)):left.add(c)
  for t in range(c,995):
   td,te,tq=rank[t-1][:3]
   if td>d or te>e or tq>q:continue
   if any(rm.get((d-td,e-te,j),0)>=t for j in range(q-tq+1)):
    right.add(c);break
 assert left==right;cs[b]=left
assert cs=={88:{102,127},120:{127,128,129}}
need={9:{15293570}}
with (p/'cases.tsv').open('w')as f,index.open('rb')as ix:
 print('b_rank\tb_offset\tc_rank\tc_offset',file=f);n=0
 for bo,b in sorted(bs.items()):
  need.setdefault(b,set()).add(bo)
  for c in sorted(cs[b]):
   cn=rank[c-1][-1];ix.seek(8*rank[c-1][3]);raw=ix.read(8*cn);assert len(raw)==cn*8
   for co,_ in struct.iter_unpack('<II',raw):need.setdefault(c,set()).add(co);print(b,bo,c,co,sep='\t',file=f);n+=1
assert n==108
with bank.open('rb')as f,mmap.mmap(f.fileno(),0,access=mmap.ACCESS_READ)as mm,index.open('rb')as ix,(p/'words.tsv').open('w')as g:
 print('rank\toffset\td\te\tq\tword',file=g)
 for r,offsets in sorted(need.items()):
  dr,er,qr,start,cn=rank[r-1];ix.seek(start*8);raw=ix.read(cn*8);matched=set()
  for off,byte in struct.iter_unpack('<II',raw):
   if off not in offsets:continue
   d0,e0,q0,rep,c,w=mm[byte:mm.find(b'\n',byte)].decode().split();assert rep=='0' and (int(d0),int(e0),int(q0))==(dr,er,qr)
   print(r,off,d0,e0,q0,w,sep='\t',file=g);matched.add(off)
  assert offsets==matched
