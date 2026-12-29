#!/usr/bin/env python3
"""Check adaptive scheduling manifests before using the existing exact auditor.

Every finished interval is either exact replay coverage or an explicit capped
singleton. A killed run can leave a suffix unprocessed. No skipped singleton
or missing suffix is credited. For the exact manifest, separately invoke
audit-weight-nine-eight-joins-u48-second-series.py with the matching logs.
"""
import sys
from pathlib import Path
def need(ok,msg):
    if not ok: raise SystemExit(msg)
need(len(sys.argv)==4, "usage: requested exact skipped")
def load(path):
    rows=[tuple(map(int,l.split())) for l in Path(path).read_text().splitlines()]
    need(all(len(r)==2 and 0<=r[0]<r[1]<=7954067 for r in rows),"invalid interval")
    need(all(a[1]<=b[0] for a,b in zip(rows,rows[1:])),"overlap or reversal")
    return rows
request,exact,skipped=map(load,sys.argv[1:])
need(bool(request),"missing request")
need(all(b==a+1 for a,b in skipped),"non-singleton cap")
parts=sorted([(a,b,"exact") for a,b in exact]+[(a,b,"cap") for a,b in skipped])
i=0
cursor=request[0][0]
for lo,hi,kind in parts:
    need(i<len(request),"manifest beyond request")
    need(cursor==lo and hi<=request[i][1],"overlap, gap, or outside requested interval")
    cursor=hi
    if cursor==request[i][1]:
        i+=1
        if i<len(request): cursor=request[i][0]
print(f"Exact intervals: {len(exact)}, explicit skipped singletons: {len(skipped)}, fully scheduled ranges: {i}/{len(request)}")
