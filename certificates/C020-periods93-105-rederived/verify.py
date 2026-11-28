"""Re-derive and re-solve the period-93 and period-105 attachment search."""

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
PERIODS = {105, 93}
SCORE = 3
WANTED = {'periods': [93, 105], 'paths': 17589, 'donors': 245280, 'comparisons': 1980711389, 'densityHits': 1364, 'candidates': 519}
EXPECTED = 519
CID = "C020"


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
            "continuation/cycles-7-109.jsonl", *map(str, sorted(PERIODS)),
            "--minimum-cycle-score", str(SCORE),
            "--output", str(pairs),
        ])
        summary = json.loads(scan_out.strip().splitlines()[-1])
        for key, value in WANTED.items():
            if summary.get(key) != value:
                raise SystemExit(f"{key} is {summary.get(key)}, expected {value}")
        lines = [json.loads(line) for line in pairs.read_text().splitlines() if line.strip()]
        if len(lines) != EXPECTED:
            raise SystemExit(f"Expected {EXPECTED} candidates, found {len(lines)}")
        for row in lines:
            if cycle_score(row["circle"]) != SCORE or len(row["circle"]) not in PERIODS:
                raise SystemExit("Candidate cycle is outside the claimed family")
        cover_out = run([
            "python3", "-B", "continuation/finish-attachments.py",
            str(pairs), "--limit", "250000", "--witness", str(Path(tmp) / "witness.txt"),
        ])
        rows = [json.loads(line) for line in cover_out.splitlines() if line.startswith("{")]
        if len(rows) != EXPECTED or any(row["length"] is not None or row["capped"] for row in rows):
            raise SystemExit("A candidate produced a word or hit the cap")
    elapsed = time.time() - started
    print(f"{CID} holds. {EXPECTED} candidates re-derived and refuted, {elapsed:.1f}s.")


if __name__ == "__main__":
    sys.exit(main())
