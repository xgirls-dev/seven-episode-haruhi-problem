#!/usr/bin/env python3
"""Check scheduling cuts cover every slot; balancing counts are only a hint."""
from pathlib import Path
import sys
jobs={}
for l in Path(sys.argv[1]).read_text().splitlines():
 p,i,z,limit=map(int,l.split());assert p in (0,1) and 0<=i<8907 and 0<=z<(304 if p==0 else 52) and limit>0 and (p,i,z) not in jobs
 jobs[p,i,z]=limit
last={};counts={};parts={}
for l in Path(sys.argv[2]).read_text().splitlines():
 p,i,z,a,b,n=map(int,l.split());key=p,i,z
 assert key in jobs and a==last.get(key,0) and a<b<=2116749 and 0<=n<=jobs[key]
 last[key]=b;counts[key]=counts.get(key,0)+n;parts[key]=parts.get(key,0)+1
assert set(last)==set(jobs) and all(b==2116749 for b in last.values())
for key,limit in jobs.items():
 print(*key,parts[key],counts[key],limit,sep="\t")
