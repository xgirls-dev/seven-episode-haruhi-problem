"""Replay the unrestricted-deficit block census and two overlap controls."""

import hashlib
from collections import Counter
from functools import cache
from itertools import permutations
from pathlib import Path
from subprocess import run
from tempfile import TemporaryDirectory
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1] / "research/dot"))
from u24_chain_bank import SRC, compile_tool, rebuild, require

BASE = "1234567"
LABELS = {"1" + "".join(p): i for i, p in enumerate(permutations(BASE[1:]))}
EXPECTED = {
    5: (95932, 3046, 1544, 0, 20,
        "694f862a4b811404381a8b9f3f92c039d7e071efc96bf0a753f34565083a47ad"),
    9: (11088980, 375080, 299470, 324, 30,
        "b1ba54432e8f464bfc0846c8dd7940bb736cf48828f3289b19d331c9cb749d6e"),
}


@cache
def bit(s):
    return 1 << LABELS[min(s[i:] + s[:i] for i in range(7))]


@cache
def move(s, label):
    # Append letters to the six-letter state, then recover the new omission.
    if label == "O":
        extra = s[0]
    elif label == "q":
        extra = s[6]
    elif label == "A":
        extra = s[1] + s[0]
    else:
        extra = s[1] + s[6]
    t = (s[:6] + extra)[-6:]
    return t + next(a for a in BASE if a not in t)


def python_five():
    """Independent recursion, recomputing excess from the full prefix."""
    rows = set()

    def walk(s, mask, d, q, repeats, trace):
        for length in range(6):
            if length:
                s = move(s, "O")
                repeats += int(bool(bit(s) & mask))
                mask |= bit(s)
            u = d + 5 - length
            e = 5 + 2*u - len(trace)//2 - 1 + q + 6*repeats
            require(e >= 0, "negative excess in Python")
            if e > 10:
                continue
            w = trace + str(length)
            if e <= 5:
                closing = int(move(s, "A") == BASE) + 2*int(move(s, "B") == BASE)
                rows.add(f"{u} {e} {q} {repeats} {closing} {w}")
            for seam in ("A", "B", "q"):
                t = move(s, seam)
                shared = seam == "q"
                repeated = int(not shared and bool(bit(t) & mask))
                if e - 1 + int(shared) + 6*repeated <= 10:
                    walk(t, mask | bit(t), u, q + int(shared), repeats + repeated, w + seam)

    walk(BASE, bit(BASE), 0, 0, 0, "")
    return rows


def direct(work, exe, cap):
    out = work / f"excess-{cap}.tsv"
    result = run([exe, str(cap), out], text=True, capture_output=True, check=True)
    lines = result.stdout.splitlines()
    require(len(lines) == 2 and tuple(map(int, lines[1].split())) ==
            (cap, *EXPECTED[cap][:-1]), "unexpected totals")
    require(hashlib.sha256(out.read_bytes()).hexdigest() == EXPECTED[cap][-1],
            "unexpected block catalogue")
    print(result.stdout.strip(), flush=True)
    return out


def verify(work):
    exe = compile_tool(work, "corridor-blocks.cpp")
    small = direct(work, exe, 5)
    reference = python_five()
    require(len(reference) == 3046 and set(small.read_text().splitlines()) == reference,
            "independent grammar mismatch")
    print("Python and C++ agree on all 3,046 low-excess traces.", flush=True)

    counts, closures, plain, low = Counter(), Counter(), set(), set()
    large = direct(work, exe, 9)
    with large.open(encoding="ascii") as f:
        for row in f:
            a, b, h, i, j, word = row.split()
            d, e, q, r, close = map(int, (a, b, h, i, j))
            require(q == word.count("q"), "q count")
            require(d == sum(5-int(x) for x in word[::2]), "deficit")
            require(e == 5+2*d-len(word[::2])+q+6*r, "excess")
            marked = "B" in word or "q" in word
            counts[d, e, r, marked] += 1
            if close:
                closures[d, e, r, close] += 1
            if e <= 5:
                low.add(row.strip())
            if not r and not marked and d <= 24:
                plain.add(f"{d} {e} {word[::2]}")
    require(low == reference, "cap nesting")
    require(closures == {(0, 0, 0, 1): 1, (2, 7, 0, 1): 1, (6, 7, 0, 1): 15,
                         (8, 5, 0, 1): 4, (8, 9, 0, 1): 3, (18, 8, 0, 1): 11},
            "literal closure totals")
    for d, e, r, marked in counts:
        require(e >= 2*(d%2), "odd deficit")
        require(not r or (r == 1 and e >= 8), "repeats")
        require(not marked or e >= 3+d%2, "marked minimum")
    table = ["deficit\texcess\tsimple-plain\tsimple-marked\trepeating-plain\trepeating-marked"]
    for d in range(31):
        for e in range(10):
            row = [counts[d, e, r, m] for r in (0, 1) for m in (False, True)]
            if sum(row):
                table.append("\t".join(map(str, (d, e, *row))))
    require(table == (HERE / "counts.tsv").read_text().splitlines(), "published table")
    require(len(plain) == 74905, "unfiltered A-chain count")
    filtered = {row for row in plain
                if int(row.split()[0]) % 2 == 0 or int(row.split()[1]) <= 7}
    require(filtered == set(rebuild(work).read_text().splitlines()), "direct/split bank")
    print("All 43,779 filtered A-chains match the independent direct/split bank.")


if __name__ == "__main__":
    for line in (HERE / "SOURCE-SHA256SUMS").read_text().splitlines():
        digest, name = line.split()
        require(hashlib.sha256((SRC / name).read_bytes()).hexdigest() == digest,
                f"source hash mismatch: {name}")
    with TemporaryDirectory(prefix="haruhi-blocks-") as tmp:
        verify(Path(tmp))
