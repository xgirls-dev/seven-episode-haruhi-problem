"""Re-run the cycle census for periods 110 through 124 at score 6 or more."""

from hashlib import sha256
from pathlib import Path
import json
import subprocess
import sys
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
    program = ROOT / "continuation/check-cycles.js"
    completed = subprocess.run(
        ["node", str(program), "110", "124", "6"],
        cwd=ROOT,
        check=False,
        capture_output=True,
        text=True,
    )
    if completed.returncode != 0:
        sys.stderr.write(completed.stderr)
        raise SystemExit(f"check-cycles.js exited {completed.returncode}")
    periods = []
    for line in completed.stdout.splitlines():
        if not line.startswith("{"):
            continue
        row = json.loads(line)
        periods.append(row["period"])
        if row.get("minScore") != 6:
            raise SystemExit(f"Unexpected minimum score in {row}")
        if row["cycles"]:
            raise SystemExit(f"Period {row['period']} returned {len(row['cycles'])} cycles")
    if periods != list(range(110, 125)):
        raise SystemExit(f"Unexpected period list {periods}")
    elapsed = time.time() - started
    print(f"C002 holds. Periods 110-124, score at least 6, no cycles, {elapsed:.1f}s.")


if __name__ == "__main__":
    sys.exit(main())
