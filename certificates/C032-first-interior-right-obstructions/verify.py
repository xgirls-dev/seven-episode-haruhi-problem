"""Rebuild five exact right-block obstructions without an optimizer."""
from concurrent.futures import ThreadPoolExecutor
import hashlib
import json
import os
from pathlib import Path
import subprocess
import tempfile

HERE = Path(__file__).resolve().parent
DOT = HERE.parents[1] / "research" / "dot"
CASES = [
    (6, 18, 736, 9256, "cbd788d21306bcdcbf68b14d06b90b3a9cc180ae6c8db045d44220244881b813"),
    (4, 20, 788, 10665, "134c875c51a1f28e9ffeac3623fa90bfda8cf88453f9b60ebb62110d6ac90a33"),
    (0, 24, 790, 11544, "796e8adf1f5cc15301b39abade5f5efeb06aecb42c4eb3cde2bbba08567d03b6"),
    (2, 22, 790, 13481, "f6b8d9b2250be0d31a2e67c0c73eca813253e783a6b94fa8481f492e5396c252"),
    (10, 16, 822, 7673, "442540f5dae5dceb8997c73119e2a9c611138df4fcd6d4bb42a0ae57cf6934f6"),
]

def require(condition, why):
    if not condition:
        raise RuntimeError("C032 failed: " + why)

def case(case_tuple):
    a,b,profiles,work,expected=case_tuple
    env=dict(os.environ,RIGHT_ONLY="1")
    with tempfile.TemporaryDirectory(prefix="haruhi-c032-") as d:
        subprocess.run(["node",str(DOT/"residual17-w102-315-interior-6-40-collect.cjs"),
                        str(DOT/"residual17-w102-nine-link-315-even-2-42-capD.txt"),
                        str(a),str(b),"250000"],cwd=d,env=env,check=True,
                       stdout=subprocess.DEVNULL,timeout=120)
        data=(Path(d)/"pilot.json").read_bytes()
    label=f"{a},{b}"
    require(hashlib.sha256(data).hexdigest()==expected,label+" output digest")
    x=json.loads(data)
    require(x["pair"]==[a,b] and x["hit"] is False and
            len(x["profiles"])==len(x["details"])==profiles and
            [t["profile"] for t in x["details"]]==list(range(profiles)),label+" scope")
    require(x["rightCount"]==0 and all(t["right"]==0 for t in x["details"]) and
            x["work"]==sum(t["work"] for t in x["details"])==work and
            x["joinAttempts"]==0,label+" a right block survived or census differs")
    return profiles,work

def main():
    with ThreadPoolExecutor(max_workers=2) as pool:
        rows=list(pool.map(case,CASES))
    require(tuple(map(sum,zip(*rows)))==(3926,52619),"totals")
    print("C032: no right exterior in five hole pairs, covering 3,926 arithmetic profiles")

if __name__=="__main__":
    main()
