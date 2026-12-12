"""Check the extra paths needed for U >= 40 at length <= 5901."""

from hashlib import sha256
from pathlib import Path
from subprocess import PIPE, run
from tempfile import TemporaryDirectory
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1] / "research/dot"))
from u24_chain_bank import SRC, compile_tool, require

BANK = {
    5: "694f862a4b811404381a8b9f3f92c039d7e071efc96bf0a753f34565083a47ad",
    9: "b1ba54432e8f464bfc0846c8dd7940bb736cf48828f3289b19d331c9cb749d6e",
}
RANGES = [(854, 0, 5, 1729433, 50886), (855, 6, 9, 454656392, 41543979)]


def compare(row, report, survivors):
    r, first, last, left, right = row
    require(report.splitlines() == [
        f"left {left} right {right}",
        "R U K paths marked T4 repeating supported distinct"
    ] and not survivors, f"unexpected census at R={r}")
    print(f"R={r}, E={first}..{last}, {left+right:,} prefix visits, 0 paths", flush=True)


def verify(work):
    for line in (HERE / "SOURCE-SHA256SUMS").read_text().splitlines():
        digest, name = line.split()
        require(sha256((SRC / name).read_bytes()).hexdigest() == digest,
                f"source hash mismatch: {name}")
    blocks = compile_tool(work, "corridor-blocks.cpp")
    walk = compile_tool(work, "corridor-paths.cpp")
    bank, out = work / "bank.tsv", work / "profiles.txt"
    for row in RANGES:
        r, first, last, _, _ = row
        run([blocks, str(last), bank], check=True)
        require(sha256(bank.read_bytes()).hexdigest() == BANK[last], "bank hash")
        result = run([walk, bank, str(r), str(first), str(last), out],
                     check=True, text=True, stdout=PIPE)
        compare(row, result.stdout, out.read_bytes())


if __name__ == "__main__":
    with TemporaryDirectory(prefix="haruhi-u40-") as tmp:
        verify(Path(tmp))
