#!/usr/bin/env python3
"""Print exactly the missing normalized root indices for one U54 pattern."""
from pathlib import Path
import sys
lines=Path(sys.argv[1]).read_text().splitlines()
assert lines[0]=="S\tpattern\troot\tkept_offset\tdepth_1\tdepth_2\tdepth_3\tdepth_4\tdepth_5\tdepth_6"
done=set()
pattern=int(sys.argv[2])
assert pattern in (0,1)
for row in lines[1:]:
    s,p,i,k,*counts=map(int,row.split("\t"))
    assert s==0 and p==pattern and 0<=i<8907 and i not in done
    assert len(counts)==6 and counts[0]==1 and counts[-1]==0 and min(counts)>=0
    done.add(i)
for i in range(8907):
    if i not in done: print(i)
