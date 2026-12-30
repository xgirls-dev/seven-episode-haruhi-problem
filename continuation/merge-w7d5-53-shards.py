#!/usr/bin/env python3
"""Combine exact shard ledgers, derive equal-target results, output remaining representatives."""
from pathlib import Path
import sys
from w7d5_53_first_geometry import geometry,need
s,p,root=map(int,sys.argv[1:4])
census=Path(sys.argv[4]);out=Path(sys.argv[5])
k,choices,groups=geometry(s,p,root,census)
head="S\tpattern\troot\tkept_offset\tshard\tjoin\ttarget\tdepth_1\tdepth_2\tdepth_3\tdepth_4\tdepth_5\tdepth_6"
rows={}
for path in sys.argv[6:]:
 lines=Path(path).read_text().splitlines();need(lines[0]==head,"header")
 for line in lines[1:]:
  r=list(map(int,line.split()))
  need(len(r)==13 and r[:4]==[s,p,root,k] and 0<=r[4]<len(choices) and tuple(r[5:7])==choices[r[4]] and r[7]==1 and r[-1]==0 and min(r)>=0,"shard row")
  if r[4] in rows:need(rows[r[4]]==r,"conflicting exact rows")
  rows[r[4]]=r
def ledger(path,rr):
 path.write_text(head+"\n"+"".join("\t".join(map(str,r))+"\n" for _,r in sorted(rr.items())))
ledger(out.with_suffix(".direct.tsv"),rows)
direct=len(rows);derived=[];missing=[]
for group in groups.values():
 known=[z for z in group if z in rows]
 if not known:
  missing.append(group[0]);continue
 exemplar=rows[known[0]][7:]
 need(all(rows[z][7:]==exemplar for z in known),"equivalent subtree counts disagree")
 for z in group:
  if z not in rows:
   rows[z]=[s,p,root,k,z,*choices[z],*exemplar];derived.append((z,known[0]))
ledger(out.with_suffix(".shards.tsv"),rows)
out.with_suffix(".missing.txt").write_text("".join(f"{i}\n" for i in sorted(missing)))
out.with_suffix(".missing-plan.txt").write_text("".join(f"{root} {i}\n" for i in sorted(missing)))
print(f"Root {root}, S={s}, P={p}: {direct} direct, {len(derived)} derived, {len(rows)}/{len(choices)}; {len(missing)} remaining representatives.")
if not missing:
 totals=[1]+[sum(r[i] for r in rows.values()) for i in range(8,13)]
 row=[s,p,root,k,*totals]
 out.with_suffix(".root.tsv").write_text("\t".join(map(str,row))+"\n")
 print("Complete root row:",*row,sep="\t")
