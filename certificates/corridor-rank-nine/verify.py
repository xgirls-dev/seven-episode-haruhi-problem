"""Check the exceptional-cycle and incidence-rank cases at E = 6 to 9."""

from hashlib import sha256
from pathlib import Path
from subprocess import PIPE, run
from tempfile import TemporaryDirectory
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1] / "research/dot"))
from u24_chain_bank import SRC, compile_tool, require

BANK = "b1ba54432e8f464bfc0846c8dd7940bb736cf48828f3289b19d331c9cb749d6e"


def check_pairs(records):
    """Independently reconstruct the 12 disconnections with Python sets."""
    from itertools import permutations

    labels = {("1",) + tail: i for i, tail in enumerate(permutations("234567"))}
    rings, rotors = set(), set()
    for state in permutations("1234567"):
        s, big = state, set()
        for _ in range(5):
            ring = set()
            for i in range(6):
                at = s.index("1")
                ring.add(labels[s[at:] + s[:at]])
                if i < 5:
                    s = s[1:6] + s[:1] + s[6:]
            rings.add(frozenset(ring))
            big |= ring
            s = s[2:6] + (s[1], s[0], s[6])
        require(s == state and len(big) == 30, "rotor walk")
        rotors.add(frozenset(big))
    require(len(rings) == 840 and len(rotors) == 504, "cycle families")

    def classes(h):
        mask = int(h, 16)
        require(0 < mask < 1 << 720, "mask range")
        return {i for i in range(720) if mask >> i & 1}

    require(len(records) == len(set(records)) == 12, "pair count")
    for row in records:
        tag, k, bound, p, z = row.split()
        path, cycle = classes(p), classes(z)
        require(tag == "pair" and len(path & cycle) <= 1, "initial join")
        family = rings | rotors if int(k) else rings
        pieces = [cycle]
        for x in family:
            if path & cycle:
                ok = len(x & (path | cycle)) <= 1
            else:
                ok = len(x & path) <= 1 and len(x & cycle) <= 1
            if ok:
                pieces.append(x)
        require(len(path.union(*pieces)) == 720, "missing class before connectivity")
        # Flood the incidence graph from each class on the open path.
        adj = [set() for _ in range(720)]
        for piece in pieces:
            a = min(piece)
            for b in piece:
                adj[a].add(b)
                adj[b].add(a)
        seen, todo = set(path), list(path)
        while todo:
            fresh = adj[todo.pop()] - seen
            seen |= fresh
            todo.extend(fresh)
        require(len(seen) == int(bound) < 720, "connection mismatch")
    print("Python confirms all twelve disconnected pairs.")


def verify(work):
    for line in (HERE / "SOURCE-SHA256SUMS").read_text().splitlines():
        digest, name = line.split()
        require(sha256((SRC / name).read_bytes()).hexdigest() == digest,
                f"source hash mismatch: {name}")
    blocks = compile_tool(work, "corridor-blocks.cpp")
    check = compile_tool(work, "corridor-residual.cpp")
    bank = work / "blocks.tsv"
    run([blocks, "9", bank], check=True)
    require(sha256(bank.read_bytes()).hexdigest() == BANK, "block spelling digest")
    result = run([check, bank, "855", "858"], check=True, text=True, stdout=PIPE)
    pairs = [s for s in result.stdout.splitlines() if s.startswith("pair ")]
    require(pairs == (HERE / "pairs.txt").read_text().splitlines(), "pair masks")
    lines = [s for s in result.stdout.splitlines() if not s.startswith("pair ")]
    require(lines == (HERE / "counts.txt").read_text().splitlines(), "report mismatch")
    print(lines[0])
    sums = [[0]*4 for _ in range(5)]
    seen = set()
    for row in lines[1:]:
        r, u, kind, tests, fits, support, connected = map(int, row.split())
        e = u + 5*r - 4305
        require(855 <= r <= 858 and 6 <= e <= 9 and 0 <= kind <= 4, "range")
        seen.add((r, e, kind))
        require(connected == 0, "unresolved configuration")
        sums[kind] = [a+b for a, b in zip(sums[kind], (tests, fits, support, connected))]
    require(len(lines) == 81 and len(seen) == 80, "missing rows")
    for kind, counts in enumerate(sums):
        print(kind, *counts)
    check_pairs(pairs)
    print("No exceptional cycle or extra rank can complete.")


if __name__ == "__main__":
    with TemporaryDirectory(prefix="haruhi-rank-nine-") as tmp:
        verify(Path(tmp))
