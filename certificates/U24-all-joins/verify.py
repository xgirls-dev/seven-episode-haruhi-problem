"""Recompute the entire loss-nine zero-rotor path census and exact fills."""
from argparse import ArgumentParser
from collections import Counter
from hashlib import sha256
from pathlib import Path
from subprocess import run, PIPE
import sys
from tempfile import TemporaryDirectory

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1] / "research/dot"))
from u24_chain_bank import SRC, compile_tool, rebuild, require
from corridor_cycles import catalogue

SUPPORT = "418ce66c1f563386450457ea57a80be179dd3d8ffc23e97b148861036a8394e5"
FOUR = "a851d0f94c37b52ad148c818c856e807178f6dd21a31310af2941bece2ee8d7d"


def check_sources():
    for line in (HERE / "SOURCE-SHA256SUMS").read_text().splitlines():
        digest, name = line.split()
        require(sha256((SRC / name).read_bytes()).hexdigest() == digest,
                f"source hash mismatch: {name}")


def check_results(work, paths, output, control):
    expected = (HERE / "counts.txt").read_text().splitlines()
    data = output.splitlines()
    if control:
        # Limiting the depth changes the visit counts. Compare every
        # other column including the number of directed spellings.
        require(len(data) == 6 and data[0] == expected[0], "control header")
        for x, y in zip(data[1:], expected[1:6]):
            a, b = x.split(), y.split()
            require(a[0] == b[0] and a[2:] == b[2:], "control counts")
    else:
        require(data == expected, "path census")

    blob = paths.read_bytes()
    require(sha256(blob).hexdigest() == (FOUR if control else SUPPORT), "mask digest")
    by_depth = Counter()
    for row in blob.decode("ascii").splitlines():
        f, k, j, h = row.split(":")
        j = int(j)
        require(f == k == "0" and int(h, 16).bit_count() == 240+30*j, "mask size")
        by_depth[j] += 1
    expected_counts = {int(row.split()[0]): int(row.split()[-1]) for row in data[1:]}
    require(by_depth == Counter(expected_counts), "support table")

    rings = catalogue(work)
    cover = compile_tool(work, "verify-u22-cover.cpp")
    fill = compile_tool(work, "verify-u22-fill.cpp")
    count = 2221 if control else 2367
    args = [rings, paths, "96", "0"]
    res = run([cover, *args], check=True, capture_output=True, text=True)
    require(res.stdout.splitlines() == blob.decode("ascii").splitlines() and
            res.stderr.strip() == f"0 0 {count} {count}", "eligible-ring union")
    exact = run([fill, *args], check=True, text=True, stdout=PIPE).stdout
    print("Exact fill", exact.strip(), flush=True)
    require(exact.strip() == f"0 {count} {244376 if control else 244839} 145572",
            "exact completion")
    print("Control through four joins verified." if control else
          "All join counts and uncapped completions verified.")


def verify(work, workers, control):
    bank = rebuild(work)
    exe = compile_tool(work, "u24-slope.cpp")
    paths = work / "supported.paths"
    result = run([exe, bank, "0", "4" if control else "16", str(workers), paths],
                 check=True, text=True, stdout=PIPE)
    print(result.stdout, flush=True)
    check_results(work, paths, result.stdout, control)


if __name__ == "__main__":
    parser = ArgumentParser()
    parser.add_argument("--workers", type=int, default=3)
    parser.add_argument("--control", action="store_true", help="quick check through four joins only")
    args = parser.parse_args()
    require(1 <= args.workers <= 32, "worker count")
    check_sources()
    with TemporaryDirectory(prefix="haruhi-all-joins-") as tmp:
        verify(Path(tmp), args.workers, args.control)
