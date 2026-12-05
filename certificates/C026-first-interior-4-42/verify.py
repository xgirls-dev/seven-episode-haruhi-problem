"""Recompute geometry, reachability, and both exact phase certificates for C026."""
import hashlib
import json
import subprocess
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
DOT = HERE.parents[1] / "research" / "dot"
PRE = "residual17-w102-315-interior-4-42"


def require(condition, label):
    if not condition:
        raise SystemExit(f"C026 failed: {label}")


def read(path):
    return json.loads(path.read_text(encoding="utf-8"))


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def run(work, filename, *args):
    result = subprocess.run(
        ["node", str(DOT / filename), *map(str, args)],
        cwd=work, check=True, capture_output=True, text=True, timeout=240,
    )
    return json.loads(result.stdout.strip().splitlines()[-1])


def main():
    with tempfile.TemporaryDirectory(prefix="haruhi-C026-") as directory:
        work = Path(directory)
        run(work, "residual17-w102-315-interior-6-40-collect.cjs",
            DOT / "residual17-w102-nine-link-315-even-2-42-capD.txt", 4, 42, 15000000)
        reach_path = work / "reach.json"
        summary = run(work, PRE + "-reach.cjs", "pilot.json")
        require(digest(work / "pilot.json") ==
                "00c705e73f62e82a3c9fab67bbf9cf8101c84c37f02f9d1feef537a7bf151fc9",
                "geometry digest")
        require(digest(reach_path) ==
                "e3ac2a2e311e1dcd99ed6550003711c9c44c54058b6dd027e68816e1d435749b",
                "reachability digest")
        require(summary == {"pair": [4, 42], "raw": 23000, "orbits": 5750,
                            "closed": [4281, 547968], "open": [1469, 188032], "q": 24},
                "reachability census")
        first = run(work, PRE + "-verify-conditioned-sample.cjs", reach_path)
        second = run(work, PRE + "-verify-direct-pair-sample.cjs", reach_path)
        require(first["parent"] != second["parent"], "phase orbits must be distinct")
        reach = read(reach_path)
        closed = {x["key"] for x in reach["closed"]}
        opened = {x["key"] for x in reach["open"]}
        for proof in (first, second):
            require(proof["parent"] in opened and proof["parent"] not in closed,
                    "phase proof must not overlap reachability exclusions")
            require(proof["normalizedPlacements"] == 128, "phase orbit size")
        require(first["rootProofs"] == 2 and first["single"] == 1 and first["paired"] == 1,
                "conditioned proof coverage")
        require((second["value"], second["threshold"], second["rows"], second["seams"])
                == (37328584, 37000111, 103770, 9942), "direct proof replay")
        total = summary["closed"][1] + sum(x["normalizedPlacements"] for x in (first, second))
        require(total == 548224, "total")
        print(f"C026: excluded {total:,} of 736,000 placements in the stated slice")


if __name__ == "__main__":
    main()
