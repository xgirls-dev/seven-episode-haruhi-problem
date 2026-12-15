#!/usr/bin/env python3
"""Rebuild the Q3 bank, audit the replay ledger, and rerun its jobs."""
import argparse
import json
import os
from pathlib import Path
import re
import subprocess
import tempfile

HERE = Path(__file__).resolve().parent
TOTAL = 575597
HOLES = {195163, 376021, 429624, 530241}


def check(condition, message):
    if not condition:
        raise ValueError(message)


def partition(keys):
    seen = bytearray(TOTAL)
    for m, r, x in keys:
        check(1 <= m <= TOTAL and 0 <= r < m, "invalid residue")
        check(x == -1 or (0 <= x < TOTAL and x % m == r), "invalid excluded index")
        for i in range(r, TOTAL, m):
            if i != x:
                check(seen[i] == 0, "overlapping shards")
                seen[i] = 1
    check(all(seen), "incomplete partition")


def audit(data):
    intervals = data["intervals"]
    all_rows = intervals + data["shards"]
    outer = sorted([(row["lo"], row["hi"]) for row in intervals] +
                   [(h, h+1) for h in HOLES])
    end = 0
    for lo, hi in outer:
        check(lo == end and lo < hi <= TOTAL, "invalid outer interval")
        end = hi
    check(end == TOTAL, "outer ledger incomplete")
    groups = {}
    for row in intervals:
        check(len(row["visits"]) == 10 and row["visits"][0] == 0 and
              row["visits"][-1] == row["hi"]-row["lo"], "invalid interval visits")
    for row in data["shards"]:
        h, b = row["lo"], row["b"]
        check(h in HOLES and row["hi"] == h+1 and 0 <= b < 8, "invalid shard root")
        second = (row["m"], row["r"], row["x"])
        third = (row["tm"], row["tr"], row["tx"])
        groups.setdefault((h, b), {}).setdefault(second, []).append(third)
    check(set(groups) == {(h, b) for h in HOLES for b in range(8)}, "missing bridge")
    for seconds in groups.values():
        partition(seconds)
        for key, thirds in seconds.items():
            if thirds != [(1, 0, -1)]:
                check(key[0] == TOTAL and key[2] == -1, "third split requires exact second")
                partition(thirds)
    return all_rows


ENV = ("FIRST_BRIDGE", "ROOT_MOD", "ROOT_RESIDUE", "ROOT_EXCLUDE",
       "THIRD_MOD", "THIRD_RESIDUE", "THIRD_EXCLUDE")


def replay(wd, row):
    env = {k: v for k, v in os.environ.items() if k not in ENV}
    if "b" in row:
        env.update({k: str(row[v]) for k, v in zip(ENV, ("b", "m", "r", "x", "tm", "tr", "tx"))})
    lo, hi = row["lo"], row["hi"]
    p = subprocess.run(["./qforward", "q3.bank", "42", "12", "3", "10", str(lo), str(hi)],
                       check=True, capture_output=True, text=True, cwd=wd, env=env)
    check(not p.stdout.strip() and re.search(r"^raw 0$", p.stderr, re.M), "nonzero paths")
    check("ring controls: two-ring 2+,1-; three-ring 1+,1-" in p.stderr, "failed controls")
    m = re.search(rf"^complete {lo} {hi} survivors 0 visits ([0-9 ]+)$", p.stderr, re.M)
    check(m is not None, "missing completion record")
    counts = [int(x) for x in m.group(1).split()]
    check(len(counts) == 10 and counts[0] == 0, "invalid visit vector")
    if "visits" in row:
        check(counts == row["visits"], "interval visit counts changed")
    else:
        check(counts[-1] == 1, "expected one anchor visit")
        if row["tm"] > 1:
            check(counts[-2] == 1, "expected one second-block visit")


def main():
    p = argparse.ArgumentParser(description=__doc__)
    flags = p.add_mutually_exclusive_group()
    flags.add_argument("--audit", action="store_true")
    flags.add_argument("--smoke", action="store_true")
    flags.add_argument("--row", type=int, help="0-based row index")
    a = p.parse_args()
    rows = audit(json.loads((HERE / "manifest.json").read_text()))
    print(f"Coverage audit: {len(rows)} jobs cover all {TOTAL} starts", flush=True)
    if a.audit:
        return
    if a.smoke:
        indices = [0, next(i for i, r in enumerate(rows) if r.get("b") == 6 and
                           r.get("x") == 530241), next(i for i, r in enumerate(rows) if
                           r.get("lo") == 530241 and r.get("b") == 6 and
                           r.get("m") == TOTAL and r.get("r") == 530241 and
                           r.get("tm") == TOTAL and r.get("tr") == 530241)]
    elif a.row is not None:
        check(0 <= a.row < len(rows), "row index out of range")
        indices = [a.row]
    else:
        indices = range(len(rows))
    with tempfile.TemporaryDirectory() as wd:
        subprocess.run(["bash", str(HERE / "build.sh"), wd], check=True)
        for i in indices:
            replay(wd, rows[i])
            print(f"row {i}: no paths", flush=True)


if __name__ == "__main__":
    main()
