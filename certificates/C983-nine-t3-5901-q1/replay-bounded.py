#!/usr/bin/env python3
"""Check/replay the exact bounded Q1 decomposition used in the certificate."""
import argparse
from collections import defaultdict
import csv
import os
from pathlib import Path
import re
import subprocess
from replay import DEFERRED, N

def audit(src):
    with (src/"bounded.tsv").open() as file:
        rows = list(csv.DictReader(file, delimiter="\t"))
    ordinary, nested = defaultdict(list), defaultdict(list)
    declared = set()
    alias2 = 0
    alias3 = {}
    for row in rows:
        typ = row["kind"]
        r,b,s,c,lo,hi,source_lo,source_hi = (
            int(row[k]) for k in ("root","first","second","second_bridge","lo","hi","source_lo","source_hi"))
        assert 0 <= source_lo <= lo < hi <= source_hi <= N
        assert r in DEFERRED and b in range(8)
        target = (ordinary,(r,b)) if typ in ("SECOND","SPLIT","ALIAS2") else (nested,(r,b,s,c))
        target[0][target[1]].append((lo,hi,typ))
        if typ == "SECOND":
            assert (s,c) == (-1,-1)
        elif typ == "THIRD":
            assert 0 <= s < N and c in range(8)
        elif typ == "SPLIT":
            assert (s,c) == (lo,-1) and hi == lo+1
            assert (r,b,s) not in declared
            declared.add((r,b,s))
        elif typ == "ALIAS2":
            assert (r,b,s,c,lo,hi) == (2337122,6,-1,-1,0,N)
            assert any(set(line.split()) == {"2337122:-1:3","2337122:-1:6"}
                       for line in (src/"first-keys-2337122.tsv").read_text().splitlines())
            alias2 += 1
        elif typ == "ALIAS3":
            assert (lo,hi) == (0,N)
            if (r,b,s,c) == (2139942,2,2337122,2):
                source = (2139942,5,2337122,2)
            else:
                assert (r,b,s) == (2337122,3,2337122)
                source = (r,b,s,{1:0,5:2,6:3,7:4}[c])
            target_key = (r,b,s,c)
            assert target_key not in alias3
            alias3[target_key] = source
            key = f"{r}:{s}:{b}:{c}"
            other = f"{source[0]}:{source[2]}:{source[1]}:{source[3]}"
            assert any({key,other}.issubset(line.split())
                       for line in (src/"q1-second-keys-pending.out").read_text().splitlines())
        else:
            raise ValueError(f"Invalid partition row: {row!r}")
    assert alias2 == 1 and (2139942,2,2337122,2) in alias3
    assert set(ordinary) == {(r,b) for r in DEFERRED for b in range(8)}
    assert set(nested) == {(r,b,s,c) for r,b,s in declared for c in range(8)}
    assert all(typ in {"SECOND","SPLIT"} for _,_,typ in ordinary[2337122,3])
    for source in alias3.values():
        assert nested[source] and all(typ == "THIRD" for _,_,typ in nested[source])
    for intervals in [*ordinary.values(), *nested.values()]:
        end = 0
        for lo,hi,_ in sorted(intervals):
            assert lo == end, intervals
            end = hi
        assert end == N
    return rows

def replay(row, number, logs):
    typ=row["kind"]
    if typ not in {"SECOND","THIRD"}:
        return
    root,b,s,c,lo,hi = (int(row[k]) for k in ("root","first","second","second_bridge","lo","hi"))
    env = {k:v for k,v in os.environ.items()
           if not k.startswith(("ROOT_", "FIRST_", "SECOND_", "THIRD_", "PRUNE_", "ORIENT_", "PAIR_"))}
    env.update(ORIENT_RANK="1", FIRST_BRIDGE=str(b))
    if typ == "SECOND":
        env.update(SECOND_LO=str(lo), SECOND_HI=str(hi))
    else:
        env.update(SECOND_LO=str(s), SECOND_HI=str(s+1), SECOND_BRIDGE=str(c),
                   THIRD_LO=str(lo), THIRD_HI=str(hi))
    out,log = logs/f"{number}.out",logs/f"{number}.log"
    with out.open("x") as output, log.open("x") as report:
        subprocess.run(["./q1-indexed-nested", "q1.bank", "42", "12", "1", "10",str(root),str(root+1)],
                       env=env,stdout=output,stderr=report,check=True)
    data = log.read_text()
    assert out.stat().st_size == 0
    assert re.search(r"^eligible 7303 profiles 164$",data,re.M)
    assert re.search(r"^raw 0$",data,re.M) and re.search(r"^ring-space pruned 0$",data,re.M)
    assert re.search(rf"^complete {root} {root+1} survivors 0 visits 0 (?:\d+ ){{8}}1$",data,re.M)
    print(number, typ, "raw 0, survivors 0", flush=True)

def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--audit",action="store_true")
    p.add_argument("--row",type=int)
    p.add_argument("--logs",type=Path,default=Path("q1-bounded-replay"))
    a = p.parse_args()
    rows = audit(Path(__file__).resolve().parent)
    print(f"{len(rows)} rows cover 18 deferred roots without gaps or overlaps.")
    if a.audit:
        return
    selected = enumerate(rows)
    if a.row is not None:
        if not 0<=a.row<len(rows) or rows[a.row]["kind"] not in {"SECOND","THIRD"}:
            p.error("select a valid replay row")
        selected = [(a.row,rows[a.row])]
    a.logs.mkdir(exist_ok=True,parents=True)
    for number,row in selected:
        replay(row,number,a.logs)

if __name__ == "__main__":
    main()
