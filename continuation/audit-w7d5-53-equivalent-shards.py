#!/usr/bin/env python3
"""Fill a shard only from an exact equal normalized used mask and same join length."""
from pathlib import Path
import sys
from w7d5_53_first_geometry import geometry,need
s,p,root=map(int,sys.argv[1:4]);k,choices,groups=geometry(s,p,root,sys.argv[4])
head="S\tpattern\troot\tkept_offset\tshard\tjoin\ttarget\tdepth_1\tdepth_2\tdepth_3\tdepth_4\tdepth_5\tdepth_6"
lines=Path(sys.argv[5]).read_text().splitlines();need(lines[0]==head,"header")
rows={}
for line in lines[1:]:
 r=list(map(int,line.split()))
 need(len(r)==13 and r[:4]==[s,p,root,k] and 0<=r[4]<len(choices) and tuple(r[5:7])==choices[r[4]] and r[7]==1 and r[-1]==0 and min(r)>=0 and r[4] not in rows,"shard row")
 rows[r[4]]=r
exact=len(rows);derived=[]
for g in groups.values():
 known=[z for z in g if z in rows]
 if not known:continue
 exemplar=rows[known[0]][7:]
 need(all(rows[z][7:]==exemplar for z in known),"equivalent visit totals")
 for z in g:
  if z not in rows:
   rows[z]=[s,p,root,k,z,*choices[z],*exemplar];derived.append((z,known[0]))
print(head)
for _,r in sorted(rows.items()):print(*r,sep="\t")
print(f"Exact {exact}; derived {len(derived)}; total {len(rows)}/{len(choices)}; normalized target groups {len(groups)}",file=sys.stderr)
for z,w in derived:print(f"Derived shard {z} from exact shard {w}",file=sys.stderr)
if len(rows)==len(choices):
 totals=[1]+[sum(r[i] for r in rows.values()) for i in range(8,13)]
 print("Complete root row:",s,p,root,k,*totals,sep="\t",file=sys.stderr)
