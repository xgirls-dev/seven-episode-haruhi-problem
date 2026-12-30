#!/usr/bin/env python3
"""Validate planned exact block-offset slices and audit each root/target pair."""
from pathlib import Path
from collections import defaultdict
import subprocess,sys
s,p=map(int,sys.argv[1:3]);census,plan,log,outdir=sys.argv[3:7]
wanted=[tuple(map(int,l.split())) for l in Path(plan).read_text().splitlines()]
assert wanted and all(len(x)==4 for x in wanted) and wanted==sorted(set(wanted))
for a,b in zip(wanted,wanted[1:]):
 if a[:2]==b[:2]:assert a[3]<=b[2],"overlap"
per_shard=defaultdict(list);active=None;pos=0
for line in Path(log).read_text().splitlines():
 parts=line.split();tag=parts[0];r=list(map(int,parts[1:]))
 i,z,lo,hi=r[0],r[2],r[5],r[6];key=(i,z,lo,hi)
 if tag=="block-start":
  assert active is None and len(r)==7 and pos<len(wanted) and key==wanted[pos]
  active=r;pos+=1
 elif tag=="block-skip":
  assert active==r;active=None
 elif tag=="block-done":
  assert active==r[:7] and len(r)==13 and r[7]==1 and r[-1]==0 and min(r)>=0
  active=None
 else:raise SystemExit("unexpected log "+line)
 per_shard[i,z].append(line)
out=Path(outdir);out.mkdir(parents=True,exist_ok=True)
audit=Path(__file__).resolve().parent/"audit-w7d5-53-blocks.py"
for (root,z),lines in sorted(per_shard.items()):
 stem=out/f"root{root}-shard{z}"
 logpath=stem.with_suffix(".err");logpath.write_text("\n".join(lines)+"\n")
 with stem.with_suffix(".tsv").open("w") as f,stem.with_suffix(".audit").open("w") as a:
  subprocess.run([sys.executable,audit,str(s),str(p),str(root),str(z),census,logpath],stdout=f,stderr=a,check=True)
print("Audited",len(per_shard),"shards and",pos,"started block intervals of",len(wanted))
