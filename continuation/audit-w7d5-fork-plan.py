#!/usr/bin/env python3
"""Audit that each child actually attempted a prefix of its disjoint assigned root list."""
from pathlib import Path
import sys
plan=Path(sys.argv[1])
assigned=set()
for line in plan.read_text().splitlines():
 p,lst,log,out=line.split()
 p=int(p);assert p in (0,1)
 roots=list(map(int,Path(lst).read_text().splitlines()))
 assert roots==sorted(set(roots)) and len(roots)>0
 keys={(p,i) for i in roots}
 assert not assigned&keys
 assigned|=keys
 starts=[int(l.split()[1]) for l in Path(log).read_text().splitlines() if l.startswith("root-start ")]
 assert starts==roots[:len(starts)]
 print("pattern",p,"assigned",len(roots),"attempted",len(starts))
