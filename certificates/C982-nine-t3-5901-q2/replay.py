#!/usr/bin/env python3
"""Rerun bulk shards and all 8 bridges of each deferred root without checkpoint or symmetry shortcuts."""
import argparse
import csv
import os
from pathlib import Path
import re
import subprocess

HOLES = (138039,318857,579697,654292,929236,984843,1230147,1338021,1539711,1539729)
parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("checker")
parser.add_argument("bank")
parser.add_argument("bulk_manifest")
parser.add_argument("--logs",default="c982-replay")
parser.add_argument("--only",help="Run one job by ID; this never establishes the entire result.")
args=parser.parse_args()
logs=Path(args.logs)
logs.mkdir(exist_ok=True)
with open(args.bulk_manifest) as source:
    bulk=list(csv.DictReader(source,delimiter="\t"))
jobs=[]
for row in bulk:
    lo,hi=int(row["lo"]),int(row["hi"])
    jobs.append((f"bulk-{lo}-{hi}",lo,hi,None,[int(row[f"visit{i}"]) for i in range(10)]))
for root in HOLES:
    jobs.extend((f"root-{root}-b{b}",root,root+1,b,None) for b in range(8))
assert len(jobs)==111
if args.only:
    jobs=[job for job in jobs if job[0]==args.only]
    if not jobs:
        parser.error("unknown job ID")
for job,lo,hi,b,expected in jobs:
    env={k:v for k,v in os.environ.items()
         if not k.startswith(("ROOT_","FIRST_","SECOND_","THIRD_","ORIENT_","PRUNE_"))}
    env["ORIENT_RANK"]="1"
    if b is not None:
        env["FIRST_BRIDGE"]=str(b)
    logfile,output=logs/f"{job}.log",logs/f"{job}.out"
    with logfile.open("x") as err, output.open("x") as out:
        subprocess.run([str(Path(args.checker).resolve()),args.bank,"42","12","2","10",str(lo),str(hi)],
                       stdout=out,stderr=err,env=env,check=True)
    report=logfile.read_text()
    assert not output.stat().st_size, job
    assert re.search(r"^eligible 7513 profiles 210$",report,re.M), job
    assert re.search(r"^raw 0$",report,re.M), job
    assert re.search(r"^ring-space pruned 0$",report,re.M), job
    match=re.search(rf"^complete {lo} {hi} survivors 0 visits ((?:\d+ ?)+)$",report,re.M)
    assert match, job
    actual=list(map(int,match[1].split()))
    assert len(actual)==10,job
    assert (actual==expected if b is None else actual[-1]==1),job
    print(job, "raw 0", "survivors 0", *actual,flush=True)
print("Selected job verified." if args.only else "All 111 replay jobs verified.")
