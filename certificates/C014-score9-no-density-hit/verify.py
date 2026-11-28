"""Re-run the score-9 scan and require zero density hits."""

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


def main():
    started = time.time()
    check_manifest()
    with tempfile.TemporaryDirectory() as tmp:
        out = Path(tmp) / "pairs.jsonl"
        completed = subprocess.run(
            [
                "python3", "-B", "continuation/scan_long_attachments.py",
                "certificates/C012-cycles-151-180/cycles.jsonl", "171", "177",
                "--minimum-cycle-score", "9",
                "--output", str(out),
            ],
            cwd=ROOT, check=False, capture_output=True, text=True,
        )
        if completed.returncode != 0:
            sys.stderr.write(completed.stderr)
            sys.stderr.write(completed.stdout)
            raise SystemExit("Scan failed")
        summary = json.loads(completed.stdout.strip().splitlines()[-1])
        wanted = {
            "periods": [171, 177], "paths": 17589, "donors": 11760,
            "comparisons": 201702172, "densityHits": 0, "candidates": 0,
        }
        for key, value in wanted.items():
            if summary.get(key) != value:
                raise SystemExit(f"{key} is {summary.get(key)}, expected {value}; {summary}")
        if any(out.read_text().splitlines()):
            raise SystemExit("Scan wrote a candidate")
    elapsed = time.time() - started
    print(f"C014 holds. Score-9 scan, zero density hits, {elapsed:.1f}s.")


if __name__ == "__main__":
    sys.exit(main())
