"""Recompute the score of every cycle in cycles.jsonl. Do not trust the stored score."""

from hashlib import sha256
from pathlib import Path
import json
import sys
import time

HERE = Path(__file__).resolve().parent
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


def main():
    started = time.time()
    check_manifest()
    rows = [json.loads(line) for line in (HERE / "cycles.jsonl").read_text().splitlines() if line.strip()]
    periods = [row["period"] for row in rows]
    if periods != list(range(151, 181)):
        raise SystemExit(f"Unexpected periods {periods[:3]}...{periods[-3:]}")
    total = 0
    high = []
    for row in rows:
        if row.get("minScore") != 7:
            raise SystemExit("Unexpected minimum score")
        for word, score in row["cycles"].items():
            total += 1
            doubled = word + word
            states = [doubled[i:i + 6] for i in range(len(word))]
            if len(word) != row["period"] or len(set(states)) != len(states):
                raise SystemExit(f"Period {row['period']} cycle is not simple")
            classes = {cls for state in states if (cls := rotation_class(state)) is not None}
            if 6 * len(classes) - 5 * len(word) != score or score < 7:
                raise SystemExit(f"Score mismatch at period {row['period']}")
            if score >= 9:
                high.append((row["period"], score, len(classes)))
    if total != 326:
        raise SystemExit(f"Expected 326 cycles, found {total}")
    if (173, 11, 146) not in high:
        raise SystemExit(f"Score-11 cycle missing: {high}")
    elapsed = time.time() - started
    print(f"C012 holds. 326 cycles checked, score 11 at period 173 present, {elapsed:.1f}s.")


if __name__ == "__main__":
    sys.exit(main())
