"""Re-run the period-173 score-11 scan and its one exact cover."""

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
            "certificates/C012-cycles-151-180/cycles.jsonl", "173",
            "--minimum-cycle-score", "11",
            "--output", str(pairs),
        ])
        summary = json.loads(scan_out.strip().splitlines()[-1])
        wanted = {
            "periods": [173], "paths": 17589, "donors": 5040,
            "comparisons": 86412242, "densityHits": 47, "candidates": 1,
        }
        for key, value in wanted.items():
            if summary.get(key) != value:
                raise SystemExit(f"{key} is {summary.get(key)}, expected {value}")
        row = json.loads(pairs.read_text().strip())
        circle = row["circle"]
        doubled = circle + circle
        states = [doubled[i:i + 6] for i in range(len(circle))]
        classes = {cls for state in states if (cls := rotation_class(state)) is not None}
        if len(circle) != 173 or 6 * len(classes) - 5 * 173 != 11:
            raise SystemExit("Candidate is not the score-11 cycle")
        cover_out = run([
            "python3", "-B", "continuation/finish-attachments.py",
            str(pairs), "--limit", "250000", "--witness", str(Path(tmp) / "witness.txt"),
        ])
        result = json.loads([line for line in cover_out.splitlines() if line.startswith("{")][-1])
        if result["length"] is not None or result["capped"] or result["periods"] != [173]:
            raise SystemExit(f"Cover did not come back empty: {result}")
    elapsed = time.time() - started
    print(f"C013 holds. One score-11 candidate re-derived and refuted, {elapsed:.1f}s.")


if __name__ == "__main__":
    sys.exit(main())
