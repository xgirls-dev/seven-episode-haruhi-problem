"""Replay the computer-assisted exclusion R=855, U=40, E=10."""
from hashlib import sha256
import os
from pathlib import Path
from subprocess import PIPE, run
import sys
from tempfile import TemporaryDirectory

HERE = Path(__file__).resolve().parent
SRC = HERE.parents[1] / "research" / "dot"
BANKS = {
    5: (3046, "694f862a4b811404381a8b9f3f92c039d7e071efc96bf0a753f34565083a47ad"),
    9: (375080, "b1ba54432e8f464bfc0846c8dd7940bb736cf48828f3289b19d331c9cb749d6e"),
    10: (1180617, "2c3b13d73d4645cb7587afa4e7bf028c276cd1e5c3560d19ef009020939fd6c9"),
}
HEADER = "R U K paths marked T4 repeating supported distinct"
RESIDUAL_SHA = "23bcfa26ec699a33019eb7821428b745531d65383a342b39cd579a97dd3a49aa"


def require(ok, message):
    if not ok:
        raise SystemExit(message)


def build(source, output):
    run([os.environ.get("CXX", "g++"), "-O3", "-std=c++20", "-pthread",
         "-I", SRC, source, "-o", output], check=True)


def verify(work):
    for line in (HERE / "SOURCE-SHA256SUMS").read_text().splitlines():
        digest, file = line.split()
        require(sha256((SRC / file).read_bytes()).hexdigest() == digest,
                f"Source digest mismatch: {file}")
    for source, tool in [(SRC / "corridor-blocks.cpp", "blocks"),
                         (HERE / "one-t4.cpp", "one-t4"),
                         (HERE / "residual.cpp", "residual"),
                         (HERE / "t3.cpp", "t3")]:
        build(source, work / tool)
    for e, (n, digest) in BANKS.items():
        bank = work / f"bank{e}"
        run([work / "blocks", str(e), bank], check=True)
        data = bank.read_bytes()
        require(data.count(b"\n") == n and sha256(data).hexdigest() == digest,
                f"Unexpected E≤{e} block bank")
    zeros = sorted(int(row.split()[0]) for row in (work / "bank5").read_text().splitlines()
                   if row.split()[1] == "0")
    require(zeros == [0, 2, 4], "Unexpected zero-cost deficits")

    print("Checking the one-T4 census", flush=True)
    masks = work / "one-t4.masks"
    t4 = run([work / "one-t4", work / "bank5", "855", "10", "10", masks],
             check=True, text=True, stdout=PIPE)
    require(t4.stdout.splitlines() == ["left 42225804 right 353303", HEADER]
            and masks.read_bytes() == b"", "Unexpected T4 census")

    print("Checking O/q closures and all residual cases", flush=True)
    run([sys.executable, "-B", HERE / "oq-cap10.py"], check=True)
    residual = run([work / "residual", work / "bank9", "855", "855"],
                   check=True, stdout=PIPE)
    require(sha256(residual.stdout).hexdigest() == RESIDUAL_SHA,
            "Unexpected residual census")

    print("Checking the whole T3-only census", flush=True)
    masks = work / "t3.masks"
    t3 = run([work / "t3", work / "bank10", "855", "10", "10", masks,
              "0", "1180617", "t3-scalar"], check=True, text=True, stdout=PIPE)
    lines = t3.stdout.splitlines()
    require(len(lines) == 2 and lines[1] == HEADER and masks.read_bytes() == b"",
            f"Unexpected T3 census:\n{t3.stdout}")
    print("E=10, U=40: all 1,180,617 T3-only anchors checked, no admitted path")


if __name__ == "__main__":
    with TemporaryDirectory(prefix="haruhi-u41-") as tmp:
        verify(Path(tmp))
