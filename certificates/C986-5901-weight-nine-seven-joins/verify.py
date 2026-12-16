#!/usr/bin/env python3
"""Replay the final seven-join rows at W=9."""
import argparse
from hashlib import sha256
import json
import os
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory

parser=argparse.ArgumentParser(description=__doc__)
parser.add_argument("--smoke",action="store_true",help="Rebuild and audit the bank and run positive and literal controls")
args=parser.parse_args()
here=Path(__file__).resolve().parent
root=here.parents[1]
shared=root/"research"/"dot"
def require(flag,label):
    if not flag:
        raise SystemExit(label)
def pin(path,digest):
    require(sha256(path.read_bytes()).hexdigest()==digest,f"hash mismatch: {path}")

for line in (here/"SHA256SUMS").read_text().splitlines():
    h,name=line.split()
    pin(here/name,h)

pin(shared/"u24-geometry.hpp","be82f4f4fa2088eaaac6f670e55b1172976700fc1e2fc6c8f83ee034f18ea65c")
pin(shared/"corridor-blocks.cpp","78cdb15b41ae537f4dc06f70f05fba83916d38fcfa4834bf305137e39df09d0e")
banks={
    43:"19e54977f8e871a12d87c0ec28508fd207423d244a6337aa1e3eadd36e0fa9ba",
    44:"639e81eb6d825b26c7f583d48da626fd47e84135b65318cf1afca9ce76013eed",
    47:"3f47568d05a56423a72e0b2bc1ef4c31683c862fd11324b227d00fca28bd1f3a",
    48:"eff58db0b4dda54fb2caf5602e6c944df8ca37290be4ae5482c2636ba9183c1e",
}
manifest=json.loads((here/"results.json").read_text())
require(set(manifest)=={f"{u}-{m}" for u in (47,48) for m in ("two-t4","one-t5")},"record coverage mismatch")
expected={47:"root census 2853 187",48:"root census 6793 309"}
env={k:v for k,v in os.environ.items() if k!="NO_ORIENT"}

with TemporaryDirectory(prefix="haruhi-c986-") as tmp:
    work=Path(tmp)
    opts=[os.environ.get("CXX","c++"),"-O3","-std=c++20","-I",str(shared)]
    for s,n in ((shared/"corridor-blocks.cpp","blocks"),(here/"partitioned.cpp","partitioned")):
        subprocess.run([*opts,str(s),"-o",str(work/n)],check=True)
    for u,h in banks.items():
        bank=work/f"{u}.tsv"
        tool=[work/"partitioned",bank,str(u)]
        subprocess.run([work/"blocks",str(u-40),bank],check=True)
        pin(bank,h)
        if u==43:
            result=subprocess.check_output(tool+["marked-control-bad"],text=True,env=env).splitlines()
            require(result[-1]=="run 2 3 1 1 0 0 0 visits 8 survivors 8","positive control counts")
            require(sum(x.startswith("path ") and "q" in x for x in result)==2,"q control count")
            continue
        if u==44:
            result=subprocess.run(tool+["two-t4-bad"],text=True,env=dict(env,NO_ORIENT="1"),
                                  check=True,capture_output=True).stdout.splitlines()
            require(result[-1]=="run 44 4 4 8 5 2 0 visits 100 3412 26427 46852 21673 1232 0 0 survivors 0",
                    "literal replay count differs from C985")
            continue
        result=subprocess.check_output(tool+["census-bad"],text=True,env=env).splitlines()
        require(result[:3]==["bridges 3 8","bridges 4 44","bridges 5 296"],"corridor count differs")
        require(result[4]==expected[u],"root census differs")
        roots=result[5:]
        audit=subprocess.check_output([sys.executable,here/"audit-roots.py",str(u),bank],text=True).splitlines()
        require(audit[:-1]==roots and audit[-1]==result[4],"independent census differs")
        print(u,result[4],flush=True)
        if args.smoke:
            continue
        for mode in ("two-t4","one-t5"):
            records=manifest[f"{u}-{mode}"]
            at=0
            for record in records:
                lo,hi=record["lo"],record["hi"]
                require(lo==at<hi<=len(roots),"root range gap or overlap")
                at=hi
                r=subprocess.run(tool+[mode+"-bad",str(lo),str(hi)],capture_output=True,env=env,check=True)
                statements=r.stdout.decode().splitlines()
                require(statements[-1]==record["result"] and statements[-1].endswith("survivors 0"),
                        "unexpected terminal counts")
                require(not any(line.startswith("path ") for line in statements),"unexpected path")
                require(sha256(r.stderr).hexdigest()==record["root_log_sha256"],"root log digest differs")
                logs=r.stderr.decode().splitlines()
                require(len(logs)==2*(hi-lo),"root coverage count differs")
                for i,line in enumerate(roots[lo:hi]):
                    _,pos,i0,*_=line.split()
                    require(pos==str(i+lo) and logs[2*i]==f"root-start {pos} {i0}" and
                            logs[2*i+1].startswith(f"root-done {pos} {i0} 0 "),
                            "root visit sequence differs")
                print(lo, hi, statements[-1],flush=True)
            require(at==len(roots),"root cover incomplete")

print("C986 smoke verified." if args.smoke else "C986 verified.")
