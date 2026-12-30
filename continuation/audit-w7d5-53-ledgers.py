#!/usr/bin/env python3
"""Audit exact U53 root and published shard ledgers against independent censuses."""
from pathlib import Path
import sys,re
from w7d5_53_first_geometry import geometry,need
cont=Path(sys.argv[1]);censusdir=Path(sys.argv[2])
roots_total=0
shard_head="S\tpattern\troot\tkept_offset\tshard\tjoin\ttarget\tdepth_1\tdepth_2\tdepth_3\tdepth_4\tdepth_5\tdepth_6"
root_head="S\tpattern\troot\tkept_offset\tdepth_1\tdepth_2\tdepth_3\tdepth_4\tdepth_5\tdepth_6"
def read_shards(path,s,p,i,k,choices):
 lines=path.read_text().splitlines();need(lines[0]==shard_head,"shard header")
 rows={}
 for line in lines[1:]:
  r=list(map(int,line.split()));z=r[4]
  need(len(r)==13 and r[:4]==[s,p,i,k] and 0<=z<len(choices) and tuple(r[5:7])==choices[z] and r[7]==1 and r[-1]==0 and min(r)>=0 and z not in rows,"shard row")
  rows[z]=r
 return rows
for s,n in [(0,5188),(1,1142)]:
 census=censusdir/f"census53s{s}.txt";c=census.read_text().splitlines()[6:];need(len(c)==n,"root census")
 for p in (0,1):
  base=f"w7d5-53s{s}p{p}"
  lines=(cont/(base+".tsv")).read_text().splitlines();need(lines[0]==root_head,"root header")
  rows={}
  for line in lines[1:]:
   r=list(map(int,line.split()));i=r[2]
   need(len(r)==10 and r[:2]==[s,p] and 0<=i<n and r[3]==int(c[i].split()[2]) and r[4]==1 and r[-1]==0 and min(r)>=0 and i not in rows,"root row")
   rows[i]=r
  need(list(rows)==sorted(rows),"root ordering")
  roots_total+=len(rows)
  for path in sorted(cont.glob(base+"-root*-shards.tsv")):
   m=re.fullmatch(re.escape(base)+r"-root(\d+)-shards\.tsv",path.name)
   if m is None:continue
   i=int(m[1]);k,choices,groups=geometry(s,p,i,census)
   recorded=read_shards(path,s,p,i,k,choices)
   direct_path=cont/(base+f"-root{i}-direct.tsv")
   # Older direct ledger for S1 root1123 uses the longer name.
   if not direct_path.exists():direct_path=cont/(base+f"-root{i}-direct-shards.tsv")
   if direct_path.exists():
    direct=read_shards(direct_path,s,p,i,k,choices);expected=dict(direct)
    for g in groups.values():
     known=[z for z in g if z in direct]
     if not known:continue
     vals=direct[known[0]][7:]
     need(all(direct[z][7:]==vals for z in known),"inconsistent exact equivalents")
     for z in g:expected[z]=[s,p,i,k,z,*choices[z],*vals]
    need(recorded==expected,"relabeled shard ledger")
   if len(recorded)==len(choices):
    r=[s,p,i,k,1]+[sum(v[j] for v in recorded.values()) for j in range(8,13)]
    need(i in rows and rows[i]==r,"complete shard sum differs from root row")
   elif i in rows:
    # A later complete ordinary replay can supersede a partial shard ledger.
    pass
   print("Shards",s,p,i,len(recorded),"/",len(choices))
   block_files=sorted(cont.glob(base+f"-root{i}-shard*-blocks.tsv"))
   conventional=cont/(base+f"-root{i}-blocks.tsv")
   if conventional.exists():block_files.append(conventional)
   seen_block_shards=set()
   for blocks in block_files:
    b=blocks.read_text().splitlines();need(b[0]=="S\tpattern\troot\tkept_offset\tshard\tjoin\ttarget\tlo\thi\tdepth_1\tdepth_2\tdepth_3\tdepth_4\tdepth_5\tdepth_6","block header")
    vals=[list(map(int,l.split())) for l in b[1:]];need(bool(vals),"empty block ledger");z=vals[0][4];cursor=0
    need(z not in seen_block_shards and z in recorded,"repeated or absent block shard");seen_block_shards.add(z)
    for v in vals:
     need(len(v)==15 and v[:5]==[s,p,i,k,z] and tuple(v[5:7])==choices[z] and v[7]==cursor and cursor<v[8] and v[9]==1 and v[-1]==0,"block row")
     cursor=v[8]
    need(cursor==(660263 if s==0 else 74481),"block coverage")
    need(recorded[z]==[s,p,i,k,z,*choices[z],1,*[sum(v[j] for v in vals) for j in range(10,15)]],"block sum")
  print("Roots",s,p,len(rows),"/",n)
print("Total",roots_total,"/12660")
