"""Re-run the three record-path attachment scans and require zero candidates."""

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


def scan(extra):
    with tempfile.TemporaryDirectory() as tmp:
        out = Path(tmp) / "pairs.jsonl"
        completed = subprocess.run(
            [
                "python3", "-B", "continuation/scan_long_attachments.py",
                "continuation/cycles-7-109.jsonl", *extra,
                "--paths-only", "--paths", str(HERE / "paths.txt"),
                "--output", str(out),
            ],
            cwd=ROOT, check=False, capture_output=True, text=True,
        )
        if completed.returncode != 0:
            sys.stderr.write(completed.stderr)
            sys.stderr.write(completed.stdout)
            raise SystemExit("Scan failed")
        summary = json.loads(completed.stdout.strip().splitlines()[-1])
        lines = [line for line in out.read_text().splitlines() if line.strip()]
        return summary, len(lines)


def main():
    started = time.time()
    check_manifest()
    one, n_one = scan(["35", "--minimum-cycle-score", "5"])
    high, n_high = scan(["104", "--minimum-cycle-score", "8"])
    two, n_two = scan(["35", "--minimum-cycle-score", "5", "--copies", "2"])
    expect = [
        (one, n_one, {"paths": 34, "candidates": 0, "densityHits": 0, "comparisons": 591}),
        (high, n_high, {"paths": 34, "candidates": 0, "densityHits": 0, "comparisons": 5272}),
        (two, n_two, {"paths": 34, "candidates": 0, "densityHits": 2944, "comparisons": 6686}),
    ]
    for summary, nlines, wanted in expect:
        if nlines != 0 or summary.get("candidates") != 0:
            raise SystemExit(f"Candidates appeared: {summary}")
        for key, value in wanted.items():
            if summary.get(key) != value:
                raise SystemExit(f"Summary field {key} is {summary.get(key)}, expected {value}")
    elapsed = time.time() - started
    print(f"C010 holds. Three record-path scans, zero candidates, {elapsed:.1f}s.")


if __name__ == "__main__":
    sys.exit(main())
