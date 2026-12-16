#!/usr/bin/env python3
"""Exhaustively replay Q1 without prefix, nesting, or symmetry shortcuts."""
from bisect import bisect_left
import argparse
from collections import Counter
import csv
import os
from pathlib import Path
import re
import subprocess

N = 2496167
DEFERRED = (262622, 549255, 582986, 980940, 1019050, 1100295, 1374283,
            1573483, 1636625, 1845920, 1906503, 1933360, 2036359, 2038584,
            2139942, 2337012, 2337122, 2422653)

def admitted(left, right, starts):
    return starts[bisect_left(starts, left):bisect_left(starts, right)]

def jobs(starts):
    assert len(starts) == 7303 and starts == sorted(set(starts))
    seen = Counter()
    deferred = set(DEFERRED)
    assert deferred.issubset(starts)
    schedule = []
    last = 0
    with Path(__file__).with_name("bulk.tsv").open() as source:
        for row in csv.DictReader(source,delimiter="\t"):
            left,right,count = (int(row[k]) for k in ("lo","hi","roots"))
            assert last <= left < right <= N
            chosen = admitted(left, right, starts)
            assert len(chosen) == count and count > 0 and not deferred.intersection(chosen)
            seen.update(chosen)
            schedule.append((f"bulk-{left}-{right}", left, right, None, chosen))
            last = right
    assert seen == Counter(i for i in starts if i not in deferred)
    assert sum(seen.values()) == 7285
    for root in DEFERRED:
        schedule.extend((f"root-{root}-b{bridge}", root, root+1, bridge, [root]) for bridge in range(8))
    return schedule

def execute(job, logs):
    name, left, right, bridge, chosen = job
    output, report = logs/f"{name}.out", logs/f"{name}.log"
    env = {k:v for k,v in os.environ.items()
           if not k.startswith(("ROOT_", "FIRST_", "SECOND_", "THIRD_", "PRUNE_", "ORIENT_", "PAIR_"))}
    env["ORIENT_RANK"] = "1"
    if bridge is not None:
        env["FIRST_BRIDGE"] = str(bridge)
    with output.open("x") as out, report.open("x") as err:
        subprocess.run(["./q1-indexed-logs", "q1.bank", "42", "12", "1", "10", str(left), str(right)],
                       stdout=out, stderr=err, env=env, check=True)
    err = report.read_text()
    assert output.stat().st_size == 0, name
    assert re.search(r"^eligible 7303 profiles 164$", err, re.M), name
    assert re.search(r"^raw 0$", err, re.M), name
    assert re.search(r"^ring-space pruned 0$", err, re.M), name
    assert list(map(int, re.findall(r"^start (\d+)$",err,re.M))) == chosen, name
    assert list(map(int, re.findall(r"^prefix (\d+) raw 0 survivor 0 visits ",err,re.M))) == [i+1 for i in chosen], name
    result = re.search(rf"^complete {left} {right} survivors 0 visits ((?:\d+ ?)+)$", err, re.M)
    assert result, name
    visited = list(map(int,result[1].split()))
    assert len(visited) == 10 and visited[0] == 0 and visited[9] == len(chosen), name
    print(name, "raw 0, survivors 0;", len(chosen), "roots", flush=True)

def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--logs",type=Path,default=Path("q1-replay"))
    mode=p.add_mutually_exclusive_group()
    mode.add_argument("--list",action="store_true")
    mode.add_argument("--only")
    mode.add_argument("--smoke",action="store_true")
    mode.add_argument("--bulk-only",action="store_true")
    args = p.parse_args()
    schedule = jobs([int(s) for s in Path("oriented-roots.tsv").read_text().splitlines()])
    if args.list:
        for name,lo,hi,bridge,chosen in schedule:
            print(name,lo,hi,bridge,len(chosen),sep="\t")
        return
    if args.bulk_only:
        schedule = [job for job in schedule if job[3] is None]
    if args.smoke:
        schedule = [job for job in schedule if job[0] in ("bulk-1196-19631","root-2337122-b4")]
        assert len(schedule) == 2
    if args.only:
        schedule = [job for job in schedule if job[0] == args.only]
        if not schedule:
            p.error("unknown job")
    args.logs.mkdir(exist_ok=True,parents=True)
    for job in schedule:
        execute(job,args.logs)
    print("Selected jobs verified." if args.smoke or args.only or args.bulk_only else "All 7,303 oriented starts excluded.")

if __name__ == "__main__":
    main()
