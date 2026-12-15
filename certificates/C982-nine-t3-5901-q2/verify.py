#!/usr/bin/env python3
"""Reconstruct the bank and verify the audited two-seam case."""
import argparse
import pathlib
import subprocess
import sys
import tempfile

p=argparse.ArgumentParser(description=__doc__)
g=p.add_mutually_exclusive_group()
g.add_argument("--audit",action="store_true",help="Build the bank and audit orientation and coverage only")
g.add_argument("--smoke",action="store_true",help="Rebuild and replay representative jobs")
g.add_argument("--bounded",action="store_true",help="Replay the recorded bounded-run manifest after the bulk intervals")
g.add_argument("--bounded-row",type=int,help="Replay just one zero-based row of the bounded-run manifest")
g.add_argument("--only",help="Rebuild and replay just the named bulk or singleton-bridge job")
args=p.parse_args()
src=pathlib.Path(__file__).resolve().parent
with tempfile.TemporaryDirectory(prefix="haruhi-c982-") as d:
    subprocess.run(["bash",str(src/"build.sh"),str(src)],cwd=d,check=True)
    engine=[sys.executable,str(src/"replay.py"),"./qforward-rank-logs","q2.bank",str(src/"bulk.tsv")]
    if args.smoke:
        for job in ["bulk-0-25000","bulk-1539712-1539729","root-1338021-b4"]:
            subprocess.run(engine+["--only",job],cwd=d,check=True)
        subprocess.run([sys.executable,str(src/"replay-bounded.py"),"--row","0"],cwd=d,check=True)
    elif args.bounded_row is not None:
        subprocess.run([sys.executable,str(src/"replay-bounded.py"),"--row",str(args.bounded_row)],cwd=d,check=True)
    elif args.bounded:
        import csv
        for row in csv.DictReader((src/"bulk.tsv").open(),delimiter="\t"):
            subprocess.run(engine+["--only",f"bulk-{row['lo']}-{row['hi']}"],cwd=d,check=True)
        subprocess.run([sys.executable,str(src/"replay-bounded.py")],cwd=d,check=True)
    elif args.only:
        subprocess.run(engine+["--only",args.only],cwd=d,check=True)
    elif not args.audit:
        subprocess.run(engine,cwd=d,check=True)
