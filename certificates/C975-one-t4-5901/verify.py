#!/usr/bin/env python3
import argparse
from hashlib import sha256
import os
from pathlib import Path
import subprocess
from tempfile import TemporaryDirectory

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
SOURCES = {
    ROOT / "research/dot/corridor-blocks.cpp": "78cdb15b41ae537f4dc06f70f05fba83916d38fcfa4834bf305137e39df09d0e",
    ROOT / "research/dot/u24-geometry.hpp": "be82f4f4fa2088eaaac6f670e55b1172976700fc1e2fc6c8f83ee034f18ea65c",
}
BANK = "3f47568d05a56423a72e0b2bc1ef4c31683c862fd11324b227d00fca28bd1f3a"

def require(cond, message):
    if not cond:
        raise SystemExit(message)

def digest(path):
    return sha256(path.read_bytes()).hexdigest()

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--smoke", action="store_true")
    args = ap.parse_args()
    for line in (HERE / "SHA256SUMS").read_text().splitlines():
        h, name = line.split()
        require(digest(HERE / name) == h, f"certificate hash: {name}")
    for path, h in SOURCES.items():
        require(digest(path) == h, f"source hash: {path}")
    lines = (HERE / "checkpoints.tsv").read_text().splitlines()
    require(lines[0] == "start end counts_sha256 left right", "ledger header")
    rows = []
    at = 0
    for line in lines[1:]:
        a, b, h, l, r = line.split()
        a, b, l, r = map(int, (a,b,l,r))
        require(at == a < b <= 34350 and len(h) == 64 and min(l,r) >= 0, "invalid checkpoint")
        rows.append((a,b,h,l,r))
        at = b
    require(at == 34350 and len(rows) == 180, "incomplete coverage")
    with TemporaryDirectory() as temp:
        tmp = Path(temp)
        source, header = SOURCES
        for file, name in [(source,"bank"),(HERE / "exact.cpp","exact")]:
            subprocess.run([os.environ.get("CXX","g++"),"-O3","-std=c++20","-I",str(header.parent),str(file),"-o",str(tmp / name)],check=True)
        bank = tmp / "bank7"
        subprocess.run([tmp / "bank","7",bank],check=True)
        require(digest(bank) == BANK, "bank digest")
        for a,b,h,l,r in (rows[0],rows[-1]) if args.smoke else rows:
            masks = tmp / "masks"
            output = subprocess.check_output([tmp / "exact",bank,"855","12","12",masks,str(a),str(b)])
            expected = f"left {l} right {r}\nR U K paths marked T4 repeating supported distinct\n".encode()
            require(output == expected and sha256(output).hexdigest() == h and not masks.read_bytes(), f"shard {a}:{b}")
    print("C975 smoke passed" if args.smoke else "C975 full census passed")

if __name__ == "__main__":
    main()
