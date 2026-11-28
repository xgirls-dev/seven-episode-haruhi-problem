"""Re-run the score-8 scan and exact-cover its five candidates."""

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


def main():
    started = time.time()
    check_manifest()
    with tempfile.TemporaryDirectory() as tmp:
        pairs = Path(tmp) / "pairs.jsonl"
        scan_out = run([
            "python3", "-B", "continuation/scan_long_attachments.py",
            "certificates/C012-cycles-151-180/cycles.jsonl",
            "152", "158", "164", "170", "176",
            "--minimum-cycle-score", "8",
            "--output", str(pairs),
        ])
        summary = json.loads(scan_out.strip().splitlines()[-1])
        wanted = {
            "periods": [152, 158, 164, 170, 176],
            "paths": 17589, "donors": 151200,
            "comparisons": 2593081333, "densityHits": 223, "candidates": 5,
        }
        for key, value in wanted.items():
            if summary.get(key) != value:
                raise SystemExit(f"{key} is {summary.get(key)}, expected {value}")
        lines = [json.loads(line) for line in pairs.read_text().splitlines() if line.strip()]
        if len(lines) != 5:
            raise SystemExit(f"Expected 5 candidates, found {len(lines)}")
        for row in lines:
            circle = row["circle"]
            doubled = circle + circle
            states = [doubled[i:i + 6] for i in range(len(circle))]
            if len(set(states)) != len(states) or len(circle) not in (152, 158, 164):
                raise SystemExit("Candidate cycle has an unexpected period")
            classes = {cls for state in states if (cls := rotation_class(state)) is not None}
            if 6 * len(classes) - 5 * len(circle) < 8:
                raise SystemExit("Candidate scores below 8")
        cover_out = run([
            "python3", "-B", "continuation/finish-attachments.py",
            str(pairs), "--limit", "250000", "--witness", str(Path(tmp) / "witness.txt"),
        ])
        rows = [json.loads(line) for line in cover_out.splitlines() if line.startswith("{")]
        if len(rows) != 5 or any(row["length"] is not None or row["capped"] for row in rows):
            raise SystemExit("A score-8 candidate produced a word or hit the cap")
    elapsed = time.time() - started
    print(f"C015 holds. Five score-8 candidates re-derived and refuted, {elapsed:.1f}s.")


if __name__ == "__main__":
    sys.exit(main())
