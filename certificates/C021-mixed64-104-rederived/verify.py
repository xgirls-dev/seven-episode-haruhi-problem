"""Re-derive and re-solve the two-cycle search over periods 64 and 104."""

from hashlib import sha256
from pathlib import Path
import json
import subprocess
import sys
import tempfile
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


def run(args):
    completed = subprocess.run(args, cwd=ROOT, check=False, capture_output=True, text=True)
    if completed.returncode != 0:
        sys.stderr.write(completed.stderr)
        sys.stderr.write(completed.stdout)
        raise SystemExit(f"Command failed ({completed.returncode})")
    return completed.stdout


def rotation_class(state):
    if len(set(state)) < 6:
        return None
    missing = next(symbol for symbol in ALPHABET if symbol not in state)
    cycle = state + missing
    cut = cycle.index(min(cycle))
    return cycle[cut:] + cycle[:cut]


def cycle_score(word):
    doubled = word + word
    states = [doubled[i:i + 6] for i in range(len(word))]
    if len(set(states)) != len(states):
        raise SystemExit("Cycle repeats a state")
    classes = {cls for state in states if (cls := rotation_class(state)) is not None}
    return 6 * len(classes) - 5 * len(word)


def main():
    started = time.time()
    check_manifest()
    with tempfile.TemporaryDirectory() as tmp:
        pairs = Path(tmp) / "pairs.jsonl"
        scan_out = run([
            "python3", "-B", "continuation/scan_long_attachments.py",
            "continuation/cycles-7-109.jsonl", "64", "104",
            "--minimum-cycle-score", "4", "--copies", "2",
            "--output", str(pairs),
        ])
        summary = json.loads(scan_out.strip().splitlines()[-1])
        wanted = {
            "periods": [64, 104], "circles": 2, "paths": 17589, "donors": 8820,
            "comparisons": 15174512, "densityHits": 47647, "candidates": 4226,
        }
        for key, value in wanted.items():
            if summary.get(key) != value:
                raise SystemExit(f"{key} is {summary.get(key)}, expected {value}")
        lines = [json.loads(line) for line in pairs.read_text().splitlines() if line.strip()]
        if len(lines) != 4226:
            raise SystemExit(f"Expected 4226 candidates, found {len(lines)}")
        mix = {(64, 104): 0, (64, 64): 0}
        for row in lines:
            periods = tuple(sorted(len(circle) for circle in row["circles"]))
            if periods not in mix or any(cycle_score(circle) < 4 for circle in row["circles"]):
                raise SystemExit(f"Candidate outside the family: {periods}")
            mix[periods] += 1
        if mix[(64, 104)] != 4074 or mix[(64, 64)] != 152:
            raise SystemExit(f"Unexpected mix {mix}")
        cover_out = run([
            "python3", "-B", "continuation/finish-attachments.py",
            str(pairs), "--limit", "250000", "--witness", str(Path(tmp) / "witness.txt"),
        ])
        rows = [json.loads(line) for line in cover_out.splitlines() if line.startswith("{")]
        if len(rows) != 4226 or any(row["length"] is not None or row["capped"] for row in rows):
            raise SystemExit("A candidate produced a word or hit the cap")
    elapsed = time.time() - started
    print(f"C021 holds. 4226 pairs re-derived and refuted, {elapsed:.1f}s.")


if __name__ == "__main__":
    sys.exit(main())
