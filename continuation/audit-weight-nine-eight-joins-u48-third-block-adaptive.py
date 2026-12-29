#!/usr/bin/env python3
"""Verify fixed-third block scheduling; a skipped interval gets no credit."""
import sys
from pathlib import Path
def need(ok,msg):
    if not ok:raise SystemExit(msg)
need(len(sys.argv)==4,"usage: requested exact skipped")
def load(p):
    rows=[tuple(map(int,l.split())) for l in Path(p).read_text().splitlines()]
    need(all(len(r)==2 and 0<=r[0]<r[1]<=7954067 for r in rows),"invalid interval")
    need(all(a[1]<=b[0] for a,b in zip(rows,rows[1:])),"overlap or reversal")
    return rows
req,exact,skip=map(load,sys.argv[1:])
need(bool(req),"empty request")
combined=sorted(exact+skip)
need(combined==req[:len(combined)],"completed intervals are not an exact request prefix")
print(f"{len(exact)} exact, {len(skip)} capped, {len(combined)}/{len(req)} requested intervals accounted for")
