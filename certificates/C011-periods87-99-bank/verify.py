"""Re-run the period-87 and period-99 scan and exact cover."""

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


def main():
    started = time.time()
    check_manifest()
    with tempfile.TemporaryDirectory() as tmp:
        pairs = Path(tmp) / "pairs.jsonl"
        scan_out = run([
            "python3", "-B", "continuation/scan_long_attachments.py",
            "continuation/cycles-7-109.jsonl", "87", "99",
            "--minimum-cycle-score", "3",
            "--output", str(pairs),
        ])
        summary = json.loads(scan_out.strip().splitlines()[-1])
        wanted = {
            "periods": [87, 99],
            "paths": 17589,
            "donors": 20160,
            "comparisons": 162026070,
            "densityHits": 127,
            "candidates": 26,
        }
        for key, value in wanted.items():
            if summary.get(key) != value:
                raise SystemExit(f"{key} is {summary.get(key)}, expected {value}; summary {summary}")
        lines = [json.loads(line) for line in pairs.read_text().splitlines() if line.strip()]
        if len(lines) != 26 or any(len(row["circle"]) != 87 for row in lines):
            raise SystemExit("Candidate file is not 26 period-87 cycles")
        cover_out = run([
            "python3", "-B", "continuation/finish-attachments.py",
            str(pairs), "--limit", "250000", "--witness", str(Path(tmp) / "witness.txt"),
        ])
        rows = [json.loads(line) for line in cover_out.splitlines() if line.startswith("{")]
        if len(rows) != 26:
            raise SystemExit(f"Cover returned {len(rows)} rows")
        if any(row["length"] is not None or row["capped"] or row["periods"] != [87] for row in rows):
            raise SystemExit("A candidate produced a word or was not period 87")
    elapsed = time.time() - started
    print(f"C011 holds. 26 period-87 candidates re-derived and re-solved, period 99 empty, {elapsed:.1f}s.")


if __name__ == "__main__":
    sys.exit(main())
