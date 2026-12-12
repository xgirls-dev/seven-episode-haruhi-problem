"""Check all open-path/rotor cases at excess 0 through 5 in two orders."""

from argparse import ArgumentParser
from collections import defaultdict
from hashlib import sha256
from pathlib import Path
from subprocess import PIPE, run
from tempfile import TemporaryDirectory
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1] / "research/dot"))
from u24_chain_bank import SRC, compile_tool, require
from corridor_cycles import catalogue

VISITS = {
    855: (6993067, 299916), 856: (34555239, 1218197),
    857: (24432097, 6883645), 858: (99436574, 17393370),
}
BANK = "694f862a4b811404381a8b9f3f92c039d7e071efc96bf0a753f34565083a47ad"
MASKS = "c94e237e4157cf13d8e76b14c97f8af0f803ad947f8aa68dfc045fa191b59858"


def exact(work, data):
    # The earlier solver expects C = base - 6*joins - 7*K.
    # Supply the actual ring allowance via base, with the joins field zero.
    require(sha256(data).hexdigest() == MASKS, "control digest")
    groups = defaultdict(list)
    for row in data.decode("ascii").splitlines():
        r, d, k, h = row.split(":")
        k = int(k)
        n = 720 - int(h, 16).bit_count() - 29*k
        require(int(r) == 858 and 18 <= int(d) <= 20 and n >= 0 and n % 5 == 0,
                "unexpected survivor")
        groups[n//5 + 7*k].append(f"0:{k}:0:{h}")
    fill = compile_tool(work, "verify-u22-fill.cpp")
    rings = catalogue(work)
    path = work / "input.paths"
    totals = defaultdict(lambda: [0, 0, 0])
    for base, group in sorted(groups.items()):
        path.write_text("\n".join(group) + "\n", encoding="ascii")
        result = run([fill, rings, path, str(base), "0"], check=True, text=True, stdout=PIPE)
        for row in result.stdout.splitlines():
            k, n, total, hi = map(int, row.split())
            count = totals[k]
            count[0] += n
            count[1] += total
            count[2] = max(count[2], hi)
    require(dict(totals) == {0: [395, 20204, 7434], 1: [72, 960, 701]}, "uncapped fills")
    print("Control fills", dict(totals), flush=True)


def compare(work, outputs, forward=None):
    """Compare complete counts before comparing the surviving masks."""
    expected = (HERE / "counts.txt").read_text().splitlines()
    found, masks = [], b""
    for r, (report, data) in outputs.items():
        lines = report.splitlines()
        left, right = VISITS[r]
        require(lines[0] == f"left {left} right {right}" and
                lines[1] == "R U K paths marked T4 repeating supported distinct", "header")
        for row in lines[2:]:
            parts = row.split()
            require(int(parts[0]) == r and parts.pop(6) == "0", "path type")
            found.append(" ".join(parts))
        if r < 858:
            require(not data, "possible short completion")
        masks += data
    require(found == [row for row in expected[2:] if int(row.split()[0]) in outputs],
            "anchor enumeration")
    if forward:
        report, data = forward
        require(report.splitlines() == expected and data == masks, "forward enumeration")
        print("Both enumerations agree.", flush=True)
    if 858 in outputs:
        exact(work, masks)
    print("No completion at excess at most five in the tested range.", flush=True)


def verify(work, short):
    block = compile_tool(work, "corridor-blocks.cpp")
    bank = work / "bank.tsv"
    run([block, "5", bank], check=True)
    require(sha256(bank.read_bytes()).hexdigest() == BANK, "bank digest")
    for row in bank.read_text().splitlines():
        _, e, _, r, c, word = row.split()
        require(r == "0" and (e == "5" or c == "0" or word == "5A5A5A5A5"),
                "unexpected repetition or closure")

    anchored = compile_tool(work, "corridor-paths.cpp")
    out = work / "supported.paths"
    results = {}
    for r in range(855, 858 if short else 859):
        report = run([anchored, bank, str(r), "0", "5", out],
                     check=True, text=True, stdout=PIPE).stdout
        print(report, flush=True)
        results[r] = report, out.read_bytes()
    direct = None
    if not short:
        forward = compile_tool(work, "corridor-forward.cpp")
        report = run([forward, bank, out], check=True, text=True, stdout=PIPE).stdout
        print(report, flush=True)
        direct = report, out.read_bytes()
    compare(work, results, direct)


if __name__ == "__main__":
    parser = ArgumentParser()
    parser.add_argument("--short", action="store_true",
                        help="R=855 through 857 only, using the anchor enumeration")
    args = parser.parse_args()
    for line in (HERE / "SOURCE-SHA256SUMS").read_text().splitlines():
        digest, name = line.split()
        require(sha256((SRC / name).read_bytes()).hexdigest() == digest,
                f"source hash mismatch: {name}")
    with TemporaryDirectory(prefix="haruhi-five-") as tmp:
        verify(Path(tmp), args.short)
