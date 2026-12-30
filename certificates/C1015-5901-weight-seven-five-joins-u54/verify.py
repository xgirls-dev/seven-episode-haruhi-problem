#!/usr/bin/env python3
"""Audit or replay the complete U54 weight-seven/five-long-join exclusion."""
from pathlib import Path
from hashlib import sha256
from tempfile import TemporaryDirectory
import argparse, os, subprocess, sys
here=Path(__file__).resolve().parent
cont=here.parents[1]/"continuation"
def need(ok,msg):
    if not ok:raise SystemExit(msg)
def pin(path,h):need(sha256(path.read_bytes()).hexdigest()==h,"hash mismatch: "+str(path))
def rows(path):return path.read_text().splitlines()[1:]
a=argparse.ArgumentParser(description=__doc__)
m=a.add_mutually_exclusive_group()
m.add_argument("--smoke",action="store_true",help="rebuild and reconcile the complete audited ledger")
m.add_argument("--slice",type=int,nargs=3,metavar=("PATTERN","LO","HI"),help="also replay a specific slice with uncapped ordinary checker")
a.add_argument("--work-dir",type=Path,help="persistent replay work directory")
a.add_argument("--existing-bank",type=Path,help="audit an already built bank/census directory, with pinned hashes; no rebuild claim")
a.add_argument("--continuation",type=Path,default=cont,help="continuation directory")
a=a.parse_args()
cont=a.continuation.resolve()
# Pinned complete ledger digests and totals are filled after final closure.
EXPECTED = {0: ("3a247500b25f89d6666d6e8e0d26d7b52706dc4f8f85db1c0b3c3aa651454ef1", [8907,472062408,1906216809,316494246,949001,0]), 1: ("280bf1338f2bba77b594481246ef709af01593041f5a7be33277050b691df914", [8907,58830710,695329443,181712370,638312,0])}
env={k:v for k,v in os.environ.items() if k not in {"NO_ORIENT","CENSUS","ROOT_SECONDS","ROOT_LIST","FIRST_SPLIT","FIRST_CENSUS","FIRST_FROM","FIRST_TO","FIRST_LIST","FIRST_BLOCK_FROM","FIRST_BLOCK_TO","FIRST_PLAN","BLOCK_PLAN","FORK_PLAN","FORK_MIXED_PLAN","FORK_SHARD_PLAN","FORK_BLOCK_PLAN","THIRD_PLAN","THIRD_FORK_PLAN","GAP_CUT_PLAN","CUT_PLAN","THIRD_CUT_PLAN","FILTER_PARITY","END_EXACT"}}
def py(name,*args,output=None):
    subprocess.run([sys.executable,"-B",cont/name,*map(str,args)],env=env,check=True,stdout=output)
def run(d):
    if a.existing_bank:
        bank=a.existing_bank/"bank54.tsv"
        if not bank.exists():bank=a.existing_bank/"bank54-prefix.tsv"
        census=a.existing_bank/"census54s0.txt"
    else:
        py("build-w7d5-54.py",d)
        bank=d/"bank54.tsv";census=d/"census54s0.txt"
    pin(bank,"8ce0fd0e79160859e928fee7a3089cb5e090404b08d2f7e7f19c0fb68f649156")
    pin(census,"7e1a2acb52efd707b8269ad4e43bd2da77b8d377698e0194cae30bddb0f2773d")
    need(len(EXPECTED)==2,"incomplete certificate")
    rawsets=[]
    for p in (0,1):
        stem=f"w7d5-54s0p{p}"
        h,totals=EXPECTED[p]
        root=cont/f"{stem}.tsv";pin(root,h)
        r=[list(map(int,l.split())) for l in rows(root)]
        need(len(r)==8907 and [x[2] for x in r]==list(range(8907)),"incomplete root ledger")
        need([sum(x[k] for x in r) for k in range(4,10)]==totals and totals[-1]==0,"unexpected visit totals")
        with (d/f"p{p}-root-audit.tsv").open("w") as f:py("audit-w7d5-54-roots.py",0,p,census,root,output=f)
        need((d/f"p{p}-root-audit.tsv").read_bytes()==root.read_bytes(),"root audit mismatch")
        block_files=sorted(cont.glob(f"{stem}-block-intervals*.tsv"))
        py("merge-w7d5-54-blocks.py",p,census,cont/f"{stem}-block-targets.txt",d/f"p{p}-raw",*block_files)
        need(not (d/f"p{p}-raw.missing-plan.txt").stat().st_size,"block interval gaps")
        compact=cont/f"{stem}-block-compact.tsv"
        if compact.exists():
            py("merge-w7d5-54-blocks.py",p,census,cont/f"{stem}-block-targets.txt",d/f"p{p}-compact",compact)
            need((d/f"p{p}-compact.shards.tsv").read_bytes()==(d/f"p{p}-raw.shards.tsv").read_bytes(),"compact block mismatch")
            need(not (d/f"p{p}-compact.missing-plan.txt").stat().st_size,"compact interval gaps")
        shard_files=sorted(cont.glob(f"{stem}-shards*.tsv"))
        # Only actual ledger shards are matched; auxiliary plan files have distinct names.
        py("merge-w7d5-54-shards.py",p,census,cont/f"{stem}-shard-roots.txt",d/f"p{p}-shards",*shard_files)
        need(not (d/f"p{p}-shards.missing-plan.txt").stat().st_size,"first join representative gaps")
        need(set(rows(d/f"p{p}-raw.shards.tsv"))<=set(rows(d/f"p{p}-shards.direct.tsv")),"derived shard mismatch")
        need(set(rows(d/f"p{p}-shards.roots.tsv"))<=set(rows(root)),"derived root mismatch")
        rawsets.append(set(rows(d/f"p{p}-raw.intervals.tsv")))
    py("merge-w7d5-third-ledgers.py",census,bank,2116749,cont/"w7d5-54-third-selected.txt",d/"third",cont/"w7d5-54-third-intervals.tsv")
    need(not (d/"third.missing.txt").stat().st_size,"third-stage gaps")
    need((d/"third.blocks.tsv").read_bytes()==(cont/"w7d5-54-third-blocks.tsv").read_bytes(),"derived singleton mismatch")
    for l in rows(d/"third.blocks.tsv"):
        p=int(l.split()[1]);need(l in rawsets[p],"singleton absent from raw block ledger")
    print("All 17814 normalized root-pattern pairs and complete partition ledgers reconciled.",flush=True)
    if a.existing_bank or a.smoke:return
    slices=[a.slice] if a.slice else [(p,0,8907) for p in (0,1)]
    for p,lo,hi in slices:
        need(p in (0,1) and 0<=lo<hi<=8907,"invalid slice")
        result=subprocess.run([d/"normal54",bank,"54","0",str(p),str(lo),str(hi)],env=env,check=True,text=True,capture_output=True)
        log=d/"exact.log";log.write_text(result.stderr)
        out=d/"exact.tsv"
        with out.open("w") as f:py("audit-w7d5-54-roots.py",0,p,census,log,output=f)
        need(rows(out)==rows(cont/f"w7d5-54s0p{p}.tsv")[lo:hi],"literal replay mismatch")
        print("Exact replay verified",p,lo,hi,flush=True)
if a.work_dir:
    a.work_dir.mkdir(parents=True,exist_ok=True);run(a.work_dir.resolve())
else:
    with TemporaryDirectory(prefix="c1015-") as d:run(Path(d))
