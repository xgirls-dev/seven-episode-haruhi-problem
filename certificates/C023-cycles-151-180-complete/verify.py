"""Re-run the period 151-180 census and require it to match cycles.jsonl."""

from hashlib import sha256
from pathlib import Path
import json
import subprocess
import sys
import time

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
SUMS = HERE / "SHA256SUMS"
ALPHABET = "1234567"


def check_manifest():
    for line in SUMS.read_text().splitlines():
        if not line.strip():
            continue
        digest, name = line.split(maxsplit=1)
        name = name[1:] if name.startswith((" ", "*")) else name
        actual = sha256((HERE / name).read_bytes()).hexdigest()
        if actual != digest:
            raise SystemExit(f"Hash mismatch for {name}")


def rotation_class(state):
    if len(set(state)) < 6:
        return None
    missing = next(symbol for symbol in ALPHABET if symbol not in state)
    cycle = state + missing
    cut = cycle.index(min(cycle))
    return cycle[cut:] + cycle[:cut]


def score_of(word):
    doubled = word + word
    states = [doubled[i:i + 6] for i in range(len(word))]
    if len(set(states)) != len(states):
        raise SystemExit("Cycle is not simple")
    classes = {cls for state in states if (cls := rotation_class(state)) is not None}
    return 6 * len(classes) - 5 * len(word)


def rows_of(text):
    rows = []
    for line in text.splitlines():
        if line.startswith("{"):
            rows.append(json.loads(line))
    return rows


def main():
    started = time.time()
    check_manifest()
    expected = rows_of((HERE / "cycles.jsonl").read_text())
    completed = subprocess.run(
        ["node", str(ROOT / "continuation/check-cycles.js"), "151", "180", "7"],
        cwd=ROOT, check=False, capture_output=True, text=True,
    )
    if completed.returncode != 0:
        sys.stderr.write(completed.stderr)
        raise SystemExit(f"check-cycles.js exited {completed.returncode}")
    got = rows_of(completed.stdout)
    if [row["period"] for row in got] != list(range(151, 181)):
        raise SystemExit("Period list is not 151 through 180")
    if len(got) != len(expected):
        raise SystemExit(f"Row count {len(got)} != {len(expected)}")
    total = 0
    for left, right in zip(expected, got):
        if left["period"] != right["period"] or left["cycles"] != right["cycles"]:
            raise SystemExit(f"Census mismatch at period {left['period']}")
        if right.get("minScore") != 7:
            raise SystemExit("Unexpected minimum score")
        for word, score in right["cycles"].items():
            total += 1
            if score_of(word) != score:
                raise SystemExit(f"Score mismatch at period {right['period']}")
    if total != 326:
        raise SystemExit(f"Expected 326 cycles, found {total}")
    elapsed = time.time() - started
    print(f"C023 holds. Census re-executed, 326 cycles match, {elapsed:.1f}s.")


if __name__ == "__main__":
    sys.exit(main())
