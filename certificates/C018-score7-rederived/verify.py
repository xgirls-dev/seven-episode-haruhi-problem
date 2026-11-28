"""Re-derive and re-solve the score-7 attachment search."""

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
            "continuation/cycles-125-150-score6.jsonl", "133", "139", "145",
            "--minimum-cycle-score", "7",
            "--output", str(pairs),
        ])
        summary = json.loads(scan_out.strip().splitlines()[-1])
        wanted = {
            "periods": [133, 139, 145], "paths": 17589, "donors": 100800,
            "comparisons": 1723966918, "densityHits": 159, "candidates": 18,
        }
        for key, value in wanted.items():
            if summary.get(key) != value:
                raise SystemExit(f"{key} is {summary.get(key)}, expected {value}")
        lines = [json.loads(line) for line in pairs.read_text().splitlines() if line.strip()]
        if len(lines) != 18:
            raise SystemExit(f"Expected 18 candidates, found {len(lines)}")
        for row in lines:
            if cycle_score(row["circle"]) != 7 or len(row["circle"]) not in (133, 139, 145):
                raise SystemExit("Candidate is not a score-7 cycle of the claimed periods")
        cover_out = run([
            "python3", "-B", "continuation/finish-attachments.py",
            str(pairs), "--limit", "250000", "--witness", str(Path(tmp) / "witness.txt"),
        ])
        rows = [json.loads(line) for line in cover_out.splitlines() if line.startswith("{")]
        if len(rows) != 18 or any(row["length"] is not None or row["capped"] for row in rows):
            raise SystemExit("A score-7 candidate produced a word or hit the cap")
    elapsed = time.time() - started
    print(f"C018 holds. 18 score-7 candidates re-derived and refuted, {elapsed:.1f}s.")


if __name__ == "__main__":
    sys.exit(main())
