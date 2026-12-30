#!/usr/bin/env python3
"""Partition every open root into analytically blocked, symmetric, and literal shards."""
from pathlib import Path
from w7d5_54_first_geometry import geometry
import sys
p=int(sys.argv[1]);census=sys.argv[2]
roots=list(map(int,Path(sys.argv[3]).read_text().splitlines()))
assert roots==sorted(set(roots))
total=blocked=groups=0
for root in roots:
 k,choices,b,g=geometry(p,root,census)
 total+=len(choices);blocked+=len(b);groups+=len(g)
 for group in g:print(root,group[0])
print("roots",len(roots),"all choices",total,"blocked",blocked,"literal representatives",groups,"equivalent",total-blocked-groups,file=sys.stderr)
