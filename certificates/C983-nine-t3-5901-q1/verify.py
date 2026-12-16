#!/usr/bin/env python3
"""Rebuild the normalized bank and independently replay the one-seam search."""
import argparse
from pathlib import Path
import subprocess
import sys
import tempfile

p = argparse.ArgumentParser(description=__doc__)
mode = p.add_mutually_exclusive_group()
mode.add_argument("--audit",action="store_true",help="Rebuild the bank and audit job coverage only")
mode.add_argument("--smoke",action="store_true",help="Rebuild and replay two representative jobs")
mode.add_argument("--only",help="Rebuild and replay one named job")
mode.add_argument("--bounded-row",type=int,help="Replay one numbered row of the bounded partition")
mode.add_argument("--bounded",action="store_true",help="Replay the bulk jobs and the recorded bounded pieces")
args = p.parse_args()
src = Path(__file__).resolve().parent
subprocess.run(["sha256sum","--strict","-c","SHA256SUMS"],cwd=src,check=True)
with tempfile.TemporaryDirectory(prefix="haruhi-c983-") as work:
    subprocess.run(["bash",str(src/"build.sh"),str(src)],cwd=work,check=True)
    direct = [sys.executable,str(src/"replay.py")]
    bounded = [sys.executable,str(src/"replay-bounded.py")]
    if (src/"bounded.tsv").is_file():
        subprocess.run(bounded+["--audit"],cwd=work,check=True)
    if args.bounded_row is not None:
        subprocess.run(bounded+["--row",str(args.bounded_row)],cwd=work,check=True)
    elif args.bounded:
        subprocess.run(direct+["--bulk-only"],cwd=work,check=True)
        subprocess.run(bounded,cwd=work,check=True)
    else:
        options = ["--list"] if args.audit else (["--only",args.only] if args.only else (["--smoke"] if args.smoke else []))
        subprocess.run(direct+options,cwd=work,check=True)
