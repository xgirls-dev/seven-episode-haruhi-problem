#!/usr/bin/env python3
"""Confirm gap-free anchor scheduling cuts; candidate counts are advisory."""
from pathlib import Path
from w7d5_anchor_first_geometry import geometry
import sys
census,n,jobs,cuts=sys.argv[1:];n=int(n);plan={}
for line in Path(jobs).read_text().splitlines():
 p,pos,i,z,limit=map(int,line.split());assert p in (0,1) and pos in (0,1,2) and limit>0
 k,ch,b,g=geometry(census,p,pos,i);assert 0<=z<len(ch) and (p,pos,i,z) not in plan
 plan[p,pos,i,z]=limit
last={};counts={};parts={}
for line in Path(cuts).read_text().splitlines():
 p,pos,i,z,a,b,c=map(int,line.split());key=p,pos,i,z
 assert key in plan and a==last.get(key,0) and a<b<=n and 0<=c<=plan[key]
 last[key]=b;counts[key]=counts.get(key,0)+c;parts[key]=parts.get(key,0)+1
assert set(last)==set(plan) and all(b==n for b in last.values())
for key,limit in sorted(plan.items()):print(*key,parts[key],counts[key],limit,sep="\t")
