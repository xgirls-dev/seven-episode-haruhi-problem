#!/usr/bin/env python3
"""Rerun the 329 selected original pieces using the recorded exact intervals."""
import argparse
import csv
import os
from pathlib import Path
import re
import subprocess

p=argparse.ArgumentParser(description=__doc__)
p.add_argument("--row",type=int,help="Replay one zero-based row")
args=p.parse_args()
src=Path(__file__).resolve().parent
with (src/"bounded.tsv").open() as f:
    rows=list(csv.DictReader(f,delimiter="\t"))
assert len(rows)==329
if args.row is not None and not 0<=args.row<len(rows):
    p.error("row is outside the manifest")
for j,row in enumerate(rows):
    if args.row is not None and j!=args.row:
        continue
    root,b,s,sb,m,r,lo,hi=(int(row[k]) for k in
        ("root","first","second","second_bridge","modulus","residue","lo","hi"))
    env={"PATH":os.environ["PATH"],"LC_ALL":"C","ORIENT_RANK":"1","FIRST_BRIDGE":str(b)}
    checker="./qforward-rank-resume"
    if m>1:
        env.update(ROOT_MOD=str(m),ROOT_RESIDUE=str(r))
    if s<0:
        env.update(SECOND_LO=str(lo),SECOND_HI=str(hi))
    else:
        checker="./qforward-rank-nested"
        env.update(SECOND_LO=str(s),SECOND_HI=str(s+1),SECOND_BRIDGE=str(sb),
                   THIRD_LO=str(lo),THIRD_HI=str(hi))
    run=subprocess.run([checker,"q2.bank","42","12","2","10",str(root),str(root+1)],
                       env=env,text=True,capture_output=True,check=True)
    assert not run.stdout,(j,run.stdout)
    assert re.search(r"^raw 0$",run.stderr,re.M) and re.search(r"^ring-space pruned 0$",run.stderr,re.M),j
    hit=re.search(rf"^complete {root} {root+1} survivors 0 visits ((?:\d+ ?)+)$",run.stderr,re.M)
    assert hit and hit[1].split()==row["visits"].split(),(j,run.stderr,row)
    print(j,"raw 0","survivors 0",hit[1],flush=True)
