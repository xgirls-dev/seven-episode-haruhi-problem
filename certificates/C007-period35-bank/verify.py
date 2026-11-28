"""Re-run the period-35 scan and exact cover. Exit 0 only if every candidate is empty."""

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
        raise SystemExit(f"Command failed ({completed.returncode}): {' '.join(args[:4])}")
    return completed.stdout


def main():
    started = time.time()
    check_manifest()
    with tempfile.TemporaryDirectory() as tmp:
        pairs = Path(tmp) / "pairs.jsonl"
        scan_out = run([
            "python3", "-B", "continuation/scan_long_attachments.py",
            "continuation/cycles-7-109.jsonl", "35",
            "--minimum-cycle-score", "5",
            "--output", str(pairs),
        ])
        summary = json.loads(scan_out.strip().splitlines()[-1])
        if summary.get("paths") != 17589 or summary.get("candidates") != 7150:
            raise SystemExit(f"Unexpected scan summary {summary}")
        if summary.get("periods") != [35]:
            raise SystemExit(f"Unexpected periods {summary.get('periods')}")
        lines = [line for line in pairs.read_text().splitlines() if line.strip()]
        if len(lines) != 7150:
            raise SystemExit(f"Scan wrote {len(lines)} lines")
        for line in lines:
            row = json.loads(line)
            if len(row["circle"]) != 35:
                raise SystemExit("Scan emitted a cycle that is not period 35")
        cover_out = run([
            "python3", "-B", "continuation/finish-attachments.py",
            str(pairs), "--limit", "250000", "--witness", str(Path(tmp) / "witness.txt"),
        ])
        rows = [json.loads(line) for line in cover_out.splitlines() if line.startswith("{")]
        if len(rows) != 7150:
            raise SystemExit(f"Cover returned {len(rows)} rows")
        if any(row["length"] is not None or row["capped"] or row["method"] != "exact cover" for row in rows):
            raise SystemExit("A period-35 candidate produced a word or hit the cap")
        if any(row["periods"] != [35] for row in rows):
            raise SystemExit("Cover reported a period other than 35")
    elapsed = time.time() - started
    print(f"C007 holds. 7150 period-35 candidates re-derived and re-solved, no word, {elapsed:.1f}s.")


if __name__ == "__main__":
    sys.exit(main())
