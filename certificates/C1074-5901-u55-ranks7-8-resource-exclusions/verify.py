#!/usr/bin/env python3
"""Rebuild or pin the U55 bank and verify the rank-resource exclusions."""
from pathlib import Path
from hashlib import sha256
from tempfile import TemporaryDirectory
import argparse,subprocess,sys
here=Path(__file__).resolve().parent
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--existing-bank',type=Path);p.add_argument('--repo-root',type=Path,default=here.parents[1]);a=p.parse_args()
for line in (here/'SHA256SUMS').read_text().splitlines():
 h,n=line.split();assert Path(n).name==n;assert sha256((here/n).read_bytes()).hexdigest()==h,n
with TemporaryDirectory(prefix='c1074-') as tmp:
 d=Path(tmp)
 if a.existing_bank:bank=a.existing_bank.resolve()
 else:
  bd=d/'bank';bd.mkdir();subprocess.run([sys.executable,'-B',a.repo_root.resolve()/'continuation/build-w7d5-55.py',bd],check=True);bank=bd/'bank55.tsv'
 subprocess.run([sys.executable,'-B',here/'derive.py',bank,d/'rank7-8.tsv',7,8],check=True)
 assert (d/'rank7-8.tsv').read_bytes()==(here/'rank7-8.tsv').read_bytes()
 subprocess.run([sys.executable,'-B',here/'audit.py',bank],check=True)
print('C1074 verified: 62 additional scoped resource-only rank exclusions.')
