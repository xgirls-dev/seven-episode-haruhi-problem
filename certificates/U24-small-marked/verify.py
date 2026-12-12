"""Recompute the small marked component census and the single-core exclusions."""

import hashlib
import os
from itertools import permutations
from pathlib import Path
from subprocess import run, PIPE
import sys
from tempfile import TemporaryDirectory

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT / "research/dot"))
from u24_chain_bank import SRC, compile_tool, rebuild, require
from u24_small_cores import BASE, bit, ordinary, prepare, small_chains


def check_sources():
    for line in (HERE / "SOURCE-SHA256SUMS").read_text().splitlines():
        digest, name = line.split()
        require(hashlib.sha256((SRC / name).read_bytes()).hexdigest() == digest,
                f"source hash mismatch: {name}")


def compare_cores(work, records):
    thin = compile_tool(work, "verify-u24-marked-thin57.cpp")
    chains = work / "small.tsv"
    with chains.open("w", encoding="ascii", newline="\n") as out:
        for row in small_chains():
            print(*row, file=out)
    expected = {(p.d, p.loss, p.mask, trace) for p, trace in records}
    found = set()
    for d in (1, 2):
        data = run([thin, chains, "24", "858", "0", "0", str(24-d), str(48-2*d)],
                   env=dict(os.environ, HARUHI_GOALS=str(d)), check=True,
                   stdout=PIPE, text=True).stdout
        for line in data.splitlines():
            u, e, h, trace = line.split(":")
            found.add((int(u), int(e), int(h, 16), trace))
    require(found == expected, "direct and transfer core sets disagree")
    print(f"Both core censuses agree on all {len(found)} spellings and masks.", flush=True)


def rings():
    out = set()
    for perm in permutations(BASE):
        s = "".join(perm)
        mask = 0
        for _ in range(6):
            mask |= bit(s)
            s = ordinary(s)
        require(mask.bit_count() == 6, "ordinary ring size")
        out.add(tuple(i for i in range(720) if mask >> i & 1))
    require(len(out) == 840, "ordinary ring count")
    return sorted(out)


def contradiction(path, catalogue):
    # Each chosen ring must merge six different components. A component
    # incident to a unique remaining ring therefore forces that ring.
    require(0 < path < 1 << 720 and (720-path.bit_count()) % 5 == 0, "path")
    component = [-1 if path >> i & 1 else i for i in range(720)]
    forced = 0
    while len(set(component)) > 1:
        incidence = {k: [] for k in sorted(set(component))}
        for ring in catalogue:
            faces = {component[x] for x in ring}
            if len(faces) == 6:
                for k in faces:
                    incidence[k].append(faces)
        if any(not v for v in incidence.values()):
            return forced
        edge = next((v[0] for v in incidence.values() if len(v) == 1), None)
        require(edge is not None, "forced-ring argument inconclusive")
        label = min(edge)
        component = [label if a in edge else a for a in component]
        forced += 1
    raise ValueError("a ring completion exists")


SINGLES = {
    1: [
        "completed bodies 2 shapes 1502",
        "X 0 tests 71031152 physical 72 by rotor 72 0 0 0 0 0 0",
        "X 1 tests 0 physical 0 by rotor 0 0 0 0 0 0 0",
        "X 2 tests 0 physical 0 by rotor 0 0 0 0 0 0 0",
        "distinct 64 0 0 0 0 0 0",
        "supported 0 0 0 0 0 0 0",
    ],
    2: [
        "completed bodies 37 shapes 1502",
        "X 0 tests 3161924953 physical 15253 by rotor 13416 1699 124 14 0 0 0",
        "X 1 tests 2536 physical 0 by rotor 0 0 0 0 0 0 0",
        "X 2 tests 0 physical 0 by rotor 0 0 0 0 0 0 0",
        "distinct 10570 1331 102 10 0 0 0",
        "supported 4 0 0 0 0 0 0",
    ],
}


def check_survivors(rows):
    require(len(rows) == 4, "wrong number of survivors")
    masks = sorted(":".join(row.split(":")[:2]) for row in rows)
    digest = hashlib.sha256("".join(m + "\n" for m in masks).encode()).hexdigest()
    require(digest == "4a90534c512aff513b3cb8160ca510188a342ff1b2b6c8184afd113630410a07",
            "unexpected survivors")
    catalogue = rings()
    for row in masks:
        k, h = row.split(":")
        require(k == "0", "unexpected rotor")
        path = int(h, 16)
        forced = contradiction(path, catalogue)
        noun = "ring" if forced == 1 else "rings"
        print(f"{path.bit_count()} classes, isolated component after {forced} forced {noun}.")


def verify(work):
    bank = rebuild(work)
    records = prepare(work, bank)
    compare_cores(work, records)
    run(["node", SRC / "verify-u24-small-q-cycles.js"], check=True)
    wings = compile_tool(work, "verify-u24-marked-d8-low-wings.cpp")
    for d, expected in SINGLES.items():
        print(f"Checking exterior chains for d={d} ...", flush=True)
        result = run([wings, work / "w5.tsv", work / f"one{d}.tsv", "0"],
                     capture_output=True, check=True, text=True)
        summary = result.stderr.splitlines()[-6:]
        print(*summary, sep="\n", flush=True)
        require(summary == expected, "unexpected wing census")
        if d == 1:
            require(not result.stdout, "unexpected d=1 support")
        else:
            check_survivors(result.stdout.splitlines())
            support = work / "support.tsv"
            support.write_text(result.stdout, encoding="ascii")
            exact = run(["node", SRC / "verify-u24-marked-exact57.js", support],
                        check=True, text=True, stdout=PIPE)
            require(not exact.stdout, "a completion or undecided result")
    print("Small marked census and both single-core exclusions verified.")


if __name__ == "__main__":
    check_sources()
    with TemporaryDirectory(prefix="haruhi-small-") as tmp:
        verify(Path(tmp))
