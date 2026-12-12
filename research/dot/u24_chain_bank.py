"""Regenerate the loss-nine, deficit-24 chain bank used in C457 and later."""

import os
from hashlib import sha256
from pathlib import Path
from subprocess import PIPE, run

BANK_DIGEST = "db91aa5a8f62075c05f9a494d18a21beb3eb4f3fe290a3978889c38f8d88f512"
SRC = Path(__file__).resolve().parent


def require(condition, message):
    if not condition:
        raise ValueError(message)


def compile_tool(directory, source):
    """Compile a verifier from research/dot without modifying its source."""
    exe = directory / (Path(source).stem + (".exe" if os.name == "nt" else ""))
    run([os.environ.get("CXX", "g++"), "-std=c++20", "-O3", "-include", "cassert",
         "-pthread", SRC / source, "-o", exe], check=True)
    return exe


def rebuild(directory):
    return generate(directory, compile_tool(directory, "verify-u22-shapes.cpp"),
                    compile_tool(directory, "verify-u24-bank9.cpp"))


def generate(directory, shapes, bank9):
    """Use the repository's direct and split enumerators, checking the overlap."""
    halves = directory / "halves.tsv"
    with halves.open("wb") as output:
        run([shapes, "14", "14"], stdout=output, check=True)
    high = run([bank9, halves], stdout=PIPE, check=True).stdout.splitlines()
    direct = run([shapes, "19", "9"], stdout=PIPE, check=True).stdout.splitlines()
    direct = {b" ".join(line.split()[:3]) for line in direct}
    require({x for x in direct if x.startswith(b"19 ")} ==
            {x for x in high if x.startswith(b"19 ")}, "split mismatch at 19")

    rows = set()
    rows_all = direct.union(high)
    require(len(rows_all) == 74905, "unfiltered bank size")
    for x in rows_all:
        d, loss, _ = x.split()
        d, loss = int(d), int(loss)
        require(0 <= d <= 24 and 0 <= loss <= 9, "unexpected budget")
        require(d % 2 == 0 or loss >= 2, "odd deficit below loss two")
        if d % 2 == 0 or loss <= 7:
            rows.add(x)
    contents = b"".join(row + b"\n" for row in sorted(rows))
    require(len(rows) == 43779 and sha256(contents).hexdigest() == BANK_DIGEST,
            "K0 bank checksum mismatch")
    bank = directory / "K0.bank"
    bank.write_bytes(contents)
    print(f"{bank.name}: {len(rows)} shapes, SHA-256 {BANK_DIGEST}", flush=True)
    return bank
