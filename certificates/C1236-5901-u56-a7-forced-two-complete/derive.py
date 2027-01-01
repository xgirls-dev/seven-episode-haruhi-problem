#!/usr/bin/env python3
from pathlib import Path
import csv,struct,mmap,sys,collections,hashlib
bank,meta,index,p=map(Path,sys.argv[1:]);rank=sorted([tuple(map(int,l.split()))for l in meta.read_text().splitlines()],key=lambda x:(x[-1],x[:3]));rm={r[:3]:i+1 for i,r in enumerate(rank)};assert len(rank)==994
a=7;ad,ae,aq=rank[a-1][:3];assert (ad,ae,aq)==(2,0,0)
counts={(int(r['a_rank']),int(r['b_rank'])):r for r in csv.DictReader((p/'counts.tsv').open(),delimiter='\t')}
bset={113,133,136,165,170};assert all(counts[a,b]['possible_counts']=='2'for b in bset)
s=[r for r in csv.DictReader((p/'a7-selected.tsv').open(),delimiter='\t')if int(r['rank'])in bset];assert len(s)==45 and all(int(r['min_a'])==2 for r in s)
bs={int(r['kept_offset']):int(r['rank'])for r in s};assert len(bs)==45 and sum(rank[b-1][-1]for b in bset)==45
tuples=collections.defaultdict(set)
# Exact C,D,E resource census, choosing C,D then looking up E.
for b in sorted(bset):
 bd,be,bq=rank[b-1][:3];D,E,Q=56-2*ad-bd,16-2*ae-be,4-2*aq-bq
 for c in range(b,995):
  cd,ce,cq=rank[c-1][:3]
  if cd>D or ce>E or cq>Q:continue
  for t in range(c,995):
   td,te,tq=rank[t-1][:3]
   if td>D-cd or te>E-ce or tq>Q-cq:continue
   for z in range(Q-cq-tq+1):
    g=rm.get((D-cd-td,E-ce-te,z))
    if g and g>=t:tuples[b].add((c,t,g))
 # Independently choose D,E first, then look up C; any equality of ranks is allowed.
 other=set()
 for t in range(b,995):
  td,te,tq=rank[t-1][:3]
  if td>D or te>E or tq>Q:continue
  for g in range(t,995):
   gd,ge,gq=rank[g-1][:3]
   if gd>D-td or ge>E-te or gq>Q-tq:continue
   for z in range(Q-tq-gq+1):
    c=rm.get((D-td-gd,E-te-ge,z))
    if c and b<=c<=t:other.add((c,t,g))
 assert tuples[b]==other and other
assert sum(map(len,tuples.values()))==9
with (p/'rank-tuples.tsv').open('w')as f:
 print('b_rank\tc_rank\td_rank\te_rank',file=f)
 for b,ts in sorted(tuples.items()):
  for c,d,e in sorted(ts):print(b,c,d,e,sep='\t',file=f)
assert hashlib.sha256((p/'rank-tuples.tsv').read_bytes()).hexdigest()=='dcfbf1008e40b8fc0b301028d9a1078fdff8f922479058f6e4ae07da12de5b38'
cs={b:{r for t in ts for r in t}for b,ts in tuples.items()}
need={7:{16123695}}
with (p/'bc-cases.tsv').open('w')as f,index.open('rb')as ix:
 print('b_rank\tb_offset\tc_rank\tc_offset',file=f);n=0
 for bo,b in sorted(bs.items()):
  need.setdefault(b,set()).add(bo)
  for c in sorted(cs[b]):
   cn=rank[c-1][-1];ix.seek(8*rank[c-1][3]);raw=ix.read(8*cn);assert len(raw)==cn*8
   for co,_ in struct.iter_unpack('<II',raw):need.setdefault(c,set()).add(co);print(b,bo,c,co,sep='\t',file=f);n+=1
 assert n==sum(rank[c-1][-1]for b in bs.values()for c in cs[b])
with bank.open('rb')as f,mmap.mmap(f.fileno(),0,access=mmap.ACCESS_READ)as mm,index.open('rb')as ix,(p/'words.tsv').open('w')as g:
 print('rank\toffset\td\te\tq\tword',file=g)
 for r,offsets in sorted(need.items()):
  dr,er,qr,start,cn=rank[r-1];ix.seek(start*8);raw=ix.read(cn*8);matched=set()
  for off,byte in struct.iter_unpack('<II',raw):
   if off not in offsets:continue
   d0,e0,q0,rep,c,w=mm[byte:mm.find(b'\n',byte)].decode().split();assert rep=='0' and (int(d0),int(e0),int(q0))==(dr,er,qr);print(r,off,d0,e0,q0,w,sep='\t',file=g);matched.add(off)
  assert offsets==matched
print('Complete 45 B words and nine exact resource tuples selected.')
