"""Check two marked deficit-two cores in the U=24 repeat-cut reduction."""

from collections import Counter
import hashlib
from itertools import permutations
from pathlib import Path
from subprocess import run
import sys
from tempfile import TemporaryDirectory

HERE = Path(__file__).resolve().parent
SRC = HERE.parents[1] / "research/dot"
sys.path.insert(0, str(SRC))
from u24_chain_bank import compile_tool, rebuild, require
from u24_small_cores import BASE, INDEX, a_move, bit, ordinary, prepare, special


def check_sources():
    for line in (HERE / "SOURCE-SHA256SUMS").read_text().splitlines():
        digest, name = line.split()
        require(hashlib.sha256((SRC / name).read_bytes()).hexdigest() == digest,
                f"source hash mismatch: {name}")


def direct_seams(records):
    pair = [p for p, _ in records if p.d == 2 and p.loss <= 6]
    tests, hits = 0, []
    for a in pair:
        for b in pair:
            for q in (False, True):
                remaining = 9 - a.loss - b.loss - 1 - int(q)
                if remaining < 0:
                    continue
                tests += 1
                start = special(a.end, q)
                relabel = str.maketrans(BASE, start)
                placed = sum(bit(s.translate(relabel)) for s, i in INDEX.items()
                             if b.mask >> i & 1)
                overlap = placed & a.mask
                if q:
                    require(overlap & bit(start), "missing q merge")
                    overlap ^= bit(start)
                if overlap.bit_count() == 1:
                    tail = b.end.translate(relabel)
                    require(BASE not in (a_move(tail), special(tail, False)), "mixed closure")
                    hits.append((a.loss, b.loss, q, remaining, (placed | a.mask).bit_count()))
    require(tests == 212 and hits == [(4, 4, False, 0, 65)], "direct seam census")
    print("Direct seams: 212 tests, one B repeat, no mixed closure.", flush=True)


def check_profiles(rows):
    digest = hashlib.sha256("".join(row + "\n" for row in sorted(rows)).encode()).hexdigest()
    require(digest == "a804414d1fc16668deedb7c636b2e7fa819472e631c8635ff4456186860fc6cd",
            "profile hash mismatch")
    rings = set()
    for perm in permutations(BASE):
        s = "".join(perm)
        ring = 0
        for _ in range(6):
            ring |= bit(s)
            s = ordinary(s)
        require(ring.bit_count() == 6, "ring size")
        rings.add(ring)
    require(len(rings) == 840, "ring count")
    masks, gaps = set(), []
    for row in rows:
        k, h = row.split(":")
        path = int(h, 16)
        require(k == "0" and 0 < path < 1 << 720 and path not in masks, "profile")
        masks.add(path)
        union = path
        for ring in rings:
            if (ring & path).bit_count() <= 1:
                union |= ring
        require(union.bit_count() < 720, "union coverage")
        gaps.append(720-union.bit_count())
    require(Counter(p.bit_count() for p in masks) ==
            {450: 8, 455: 8, 460: 2, 510: 16, 515: 16}, "path sizes")
    require((min(gaps), max(gaps), sum(gaps)) == (14, 19, 754), "coverage gaps")
    print("Independent check: 50 paths, each missing 14 through 19 classes after union.")


def verify(work):
    records = prepare(work, rebuild(work))
    direct_seams(records)
    run(["node", SRC / "verify-u24-small-q-cycles.js"], check=True)
    pairs = compile_tool(work, "u24-small-pairs.cpp")
    result = run([pairs, work / "pair.tsv", work / "w3.tsv"],
                 capture_output=True, check=True, text=True)
    print(result.stderr, end="")
    require(result.stderr.splitlines() == [
        "left 276815 transit 3003089 second 57230423 fits 1785185",
        "direct 212 fits 1",
        "matches 692043100 physical 274 0 0 0 distinct 50 0 0 0 supported 0 0 0 0",
        "matches 34776 physical 0 0 0 0 distinct 0 0 0 0 supported 0 0 0 0",
    ], "paired census")
    check_profiles(result.stdout.splitlines())
    print("Two marked cores at deficits two and two excluded.")


if __name__ == "__main__":
    check_sources()
    with TemporaryDirectory(prefix="haruhi-pairs-") as tmp:
        verify(Path(tmp))
