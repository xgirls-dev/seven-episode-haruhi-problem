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
    (8, 18, 1718, 18873, "d672e9501494788182168006ed0d5e8b85ff08a9f13055c6b59eb0f55b26157f"),
    (6, 20, 2010, 33784, "93e5709a70b77bf195252d926add191dae5ca6136d7da178e7fc4c3fe49da2e3"),
    (4, 22, 2032, 33903, "28a215217b48eda2c4ef36c3ee78fcf8bea618d5cdc1870df9a2d5be6459475c"),
    (2, 24, 2032, 41792, "d4ecaace6a91d21de49edcffb62f1679b17b9eb16e5203dca67b8f7e775f83c6"),
    (12, 16, 1314, 14274, "2143b8225299f08bfe48095b848cecaf53c6e7afe42234eb345eaa01c2d24521"),
]

def require(condition, why):
    if not condition:
        raise RuntimeError("C033 failed: " + why)

def case(case_tuple):
    a,b,profiles,work,expected=case_tuple
    env=dict(os.environ,RIGHT_ONLY="1")
    with tempfile.TemporaryDirectory(prefix="haruhi-c033-") as d:
        subprocess.run(["node",str(DOT/"residual17-w102-315-interior-6-40-collect.cjs"),
                        str(DOT/"residual17-w102-nine-link-315-even-2-42-capD.txt"),
                        str(a),str(b),"250000"],cwd=d,env=env,check=True,
                       stdout=subprocess.DEVNULL,timeout=175)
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
    require(tuple(map(sum,zip(*rows)))==(9106,142626),"totals")
    print("C033: no right exterior in five hole pairs, covering 9,106 arithmetic profiles")

if __name__=="__main__":
    main()
