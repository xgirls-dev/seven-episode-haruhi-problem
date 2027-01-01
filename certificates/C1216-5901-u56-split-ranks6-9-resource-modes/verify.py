#!/usr/bin/env python3
from pathlib import Path
from hashlib import sha256
from tempfile import TemporaryDirectory
import argparse,csv,subprocess,sys
here=Path(__file__).resolve().parent
p=argparse.ArgumentParser();p.add_argument('--existing-bank',type=Path);p.add_argument('--repo-root',type=Path,default=here.parents[1]);p.add_argument('--smoke',action='store_true');a=p.parse_args()
for l in (here/'SHA256SUMS').read_text().splitlines():
 h,n=l.split();assert Path(n).name==n and sha256((here/n).read_bytes()).hexdigest()==h
with (here/'resource-modes.tsv').open() as f:
 rows=list(csv.DictReader(f,delimiter='\t'))
 keys={(int(r['a_lo']),int(r['a_hi']),int(r['b_rank'])) for r in rows};bands=[(6,6),(7,7),(8,8),(9,9)]
 assert len(keys)==len(rows)==3946 and keys=={(lo,hi,b)for lo,hi in bands for b in range(hi+1,995)}
 assert all(r['resource_feasible']in ('0','1')for r in rows) and sum(r['resource_feasible']=='0'for r in rows)==3428
with TemporaryDirectory(prefix='u56-resource-modes-') as td:
 d=Path(td)
 if a.existing_bank:bank=a.existing_bank.resolve()
 else:
  build=d/'build';build.mkdir();subprocess.run([sys.executable,'-B',a.repo_root.resolve()/'continuation/build-w7d5-56.py',build],check=True);bank=build/'bank56.tsv'
 out=d/'regenerated.tsv'
 subprocess.run([sys.executable,'-B',here/'derive-and-audit.py',bank,out],check=True)
 assert out.read_bytes()==(here/'resource-modes.tsv').read_bytes()
print('Verified all 3428 resource-impossible modes; no ordinary U56 original closure asserted.')
