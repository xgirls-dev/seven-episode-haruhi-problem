"""Replay the full R=856, 6<=E<=9 open-path elimination."""
from hashlib import sha256
from pathlib import Path
from subprocess import PIPE, run
from tempfile import TemporaryDirectory

HERE = Path(__file__).resolve().parent
SRC = HERE.parents[1] / "research" / "dot"
BANK_SHA = "b1ba54432e8f464bfc0846c8dd7940bb736cf48828f3289b19d331c9cb749d6e"

def require(ok, message):
    if not ok:
        raise SystemExit(message)

def verify(work):
    for line in (HERE / "SOURCE-SHA256SUMS").read_text().splitlines():
        digest, name = line.split()
        require(sha256((SRC / name).read_bytes()).hexdigest() == digest,
                f"Source digest mismatch: {name}")
    for src, name in [("corridor-blocks.cpp", "blocks"), ("corridor-paths.cpp", "paths")]:
        run(["g++", "-O3", "-std=c++20", "-pthread", SRC / src, "-o", work / name], check=True)
    bank, masks = work / "bank.tsv", work / "masks.txt"
    run([work / "blocks", "9", bank], check=True)
    raw_bank = bank.read_bytes()
    require(raw_bank.count(b"\n") == 375080, "Unexpected block-bank length")
    require(sha256(raw_bank).hexdigest() == BANK_SHA, "Block-bank digest mismatch")
    report = run([work / "paths", bank, "856", "6", "9", masks],
                 check=True, text=True, stdout=PIPE)
    require(report.stdout.splitlines() == (HERE / "expected.txt").read_text().splitlines(),
            f"Unexpected path census:\n{report.stdout}")
    require(masks.read_bytes() == b"", "At least one mask passed the support test")
    print("R=856, E=6..9: all 375,080 anchors replayed, no supported mask")

if __name__ == "__main__":
    with TemporaryDirectory(prefix="haruhi-5902-") as tmp:
        verify(Path(tmp))
