#!/usr/bin/env python3
from pathlib import Path
import csv,sys
from w7d5_anchor_first_geometry import geometry
census,ledger,*parts=sys.argv[1:];head='pattern position root kept_offset shard join target depth_1 depth_2 depth_3 depth_4 depth_5 depth_6'.split()
parent={tuple(int(r[n]) for n in ('pattern','position','root')):r for r in csv.DictReader(open(ledger),delimiter='\t')};assert parent
for file in parts:
 groups={}
 for r in csv.DictReader(open(file),delimiter='\t'):
  row=tuple(int(r[n]) for n in head);key=row[:3];z=row[4];g=groups.setdefault(key,{});assert z not in g;g[z]=row
 assert set(groups)<=set(parent)
 for (a,j,i),rows in groups.items():
  k,ch,blocked,gs=geometry(census,a,j,i);g={x[0]:x for x in gs};assert set(rows)==set(g);v=[1,0,0,0,0,0]
  for z,r in rows.items():
   assert r[3]==k and r[5:7]==ch[z] and r[7]==1 and r[-1]==0 and min(r)>=0
   for y in range(1,6):v[y]+=len(g[z])*r[7+y]
  assert [int(parent[a,j,i][f'depth_{y}']) for y in range(1,7)]==v
 print(Path(file).name,'audited',len(groups),'complete root partitions')
