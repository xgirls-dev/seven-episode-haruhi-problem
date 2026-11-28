"""Re-run record-path scans against the new high-score cycles."""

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
JOBS = [
    (["173", "--minimum-cycle-score", "11"],
     {"periods": [173], "paths": 34, "donors": 5040, "comparisons": 171360,
      "densityHits": 0, "candidates": 0}),
    (["171", "177", "--minimum-cycle-score", "9"],
     {"periods": [171, 177], "paths": 34, "donors": 11760, "comparisons": 82411,
      "densityHits": 0, "candidates": 0}),
    (["152", "158", "164", "170", "176", "--minimum-cycle-score", "8"],
     {"periods": [152, 158, 164, 170, 176], "paths": 34, "donors": 151200,
      "comparisons": 1054159, "densityHits": 0, "candidates": 0}),
]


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
    for extra, wanted in JOBS:
        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp) / "pairs.jsonl"
            completed = subprocess.run(
                [
                    "python3", "-B", "continuation/scan_long_attachments.py",
                    "certificates/C012-cycles-151-180/cycles.jsonl", *extra,
                    "--paths-only", "--paths", str(HERE / "paths.txt"),
                    "--output", str(out),
                ],
                cwd=ROOT, check=False, capture_output=True, text=True,
            )
            if completed.returncode != 0:
                sys.stderr.write(completed.stderr)
                raise SystemExit("Scan failed")
            summary = json.loads(completed.stdout.strip().splitlines()[-1])
            for key, value in wanted.items():
                if summary.get(key) != value:
                    raise SystemExit(f"{key} is {summary.get(key)}, expected {value}; {summary}")
            if any(out.read_text().splitlines()):
                raise SystemExit("Scan wrote a candidate")
    elapsed = time.time() - started
    print(f"C022 holds. Record paths miss the new high-score cycles, {elapsed:.1f}s.")


if __name__ == "__main__":
    sys.exit(main())
