#!/usr/bin/env python3
"""Replay the exact ten-T3 path census. Full replay is CPU-intensive."""
import argparse
import gzip
import hashlib
from pathlib import Path
import re
import subprocess
import tempfile

HERE = Path(__file__).resolve().parent
N = 3012752
HOLES = {1402396, 2127632, 2136904, 2719232, 2728553, 2730020}
HEADER = "R U K paths marked T4 repeating supported distinct\n"
def check(condition, message):
    if not condition:
        raise RuntimeError(message)
def digest(data):
    return hashlib.sha256(data).hexdigest()
def rows():
    with gzip.open(HERE / "bulk.tsv.gz", "rt", encoding="ascii") as handle:
        check(next(handle).split() == "start end step shards sha256 left right".split(), "ledger header")
        out = []
        for line in handle:
            a,b,step,n,h,l,r = line.split()
            a,b,step,n,l,r = map(int,(a,b,step,n,l,r))
            check(0 <= a < b <= N and 0 < step <= b-a and
                  n == (b-a+step-1)//step and l >= 0 and r >= 0 and
                  re.fullmatch("[0-9a-f]{64}", h), "ledger row")
            out.append((a,b,step,n,h,l,r))
    cursor = 0
    for a,b in sorted([(row[0],row[1]) for row in out] + [(x,x+1) for x in HOLES]):
        check(a == cursor, f"gap or overlap at {cursor}")
        cursor = b
    check(cursor == N and len(out) == 5095, "ledger completeness")
    return out
def run(work, base, lo, hi, step):
    p = subprocess.run(["./t3-exact","bank12-zero","42","12","11",base,
                        str(lo),str(hi),"exact",str(step)],
                       cwd=work, capture_output=True, check=True)
    check(not p.stdout, f"candidate output in {lo}:{hi}: {p.stdout[:400]!r}")
def shard(work, base, a, b):
    path = work / f"{base}-{a}-{b}.done"
    data = (path / "counts").read_bytes()
    check(not (path / "masks").read_bytes(), f"nonempty masks in {a}:{b}")
    match = re.fullmatch(r"left (\d+) right (\d+)\n" + HEADER, data.decode("ascii"))
    check(match is not None, f"unexpected counts in {a}:{b}")
    return digest(data), *map(int, match.groups())
def verify_bulk(work, subset):
    cursor=0
    while cursor<len(subset):
        end=cursor+1
        while (end<len(subset) and end-cursor<100 and
               subset[end-1][1]==subset[end][0] and subset[end][2]==subset[cursor][2] and
               (subset[end-1][1]-subset[cursor][0])%subset[cursor][2]==0):
            end+=1
        items=subset[cursor:end]
        base="bulk"
        run(work,base,items[0][0],items[-1][1],items[0][2])
        cursor=end
        for a,b,step,n,expected,left,right in items:
            lines=[]; sums=[0,0]
            for lo in range(a,b,step):
                hi=min(lo+step,b)
                h,l,r=shard(work,base,lo,hi)
                lines.append(f"{lo} {hi} {h} {l} {r}\n")
                sums[0]+=l; sums[1]+=r
            actual=h if n==1 else digest("".join(lines).encode("ascii"))
            check(actual==expected and sums==[left,right],f"ledger mismatch at {a}:{b}")
def main():
    parser=argparse.ArgumentParser(description=__doc__)
    mode=parser.add_mutually_exclusive_group()
    mode.add_argument("--audit",action="store_true",help="check coverage metadata only")
    mode.add_argument("--smoke",action="store_true",help="rebuild, verify control, replay first and last ledger rows")
    mode.add_argument("--rows",nargs=2,type=int,metavar=("START","END"),help="replay selected ledger rows by zero-based row number")
    mode.add_argument("--hole",type=int,choices=sorted(HOLES),help="replay one deferred anchor")
    args=parser.parse_args()
    data=rows()
    if args.audit:
        print(f"Ledger covers {N-len(HOLES)} anchors; six deferred anchors accounted for.")
        return
    with tempfile.TemporaryDirectory(prefix="haruhi-c976-") as tmp:
        work=Path(tmp)
        subprocess.run(["bash",str(HERE/"build.sh")],cwd=work,check=True)
        if args.hole is not None:
            h=args.hole
            run(work,"hole",h,h+1,1)
            shard(work,"hole",h,h+1)
        elif args.smoke:
            verify_bulk(work,[data[0],data[-1]])
        elif args.rows:
            a,b=args.rows
            check(0<=a<b<=len(data),"invalid row slice")
            verify_bulk(work,data[a:b])
        else:
            # For normal use split the ledger into --rows jobs; replay uses
            # the exact unsplit search for each deferred anchor.
            verify_bulk(work,data)
            for h in sorted(HOLES):
                run(work,"hole",h,h+1,1)
                shard(work,"hole",h,h+1)
    print("Selected replay passed.")
if __name__=="__main__":
    main()
