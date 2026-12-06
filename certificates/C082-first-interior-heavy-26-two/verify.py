"""Replay both first-interior heavy-26 exclusions."""
import hashlib
import json
import lzma
import os
import shutil
import subprocess
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
COLLECTOR = HERE.parent / "C043-first-interior-0-32" / "check-cached.cjs"
LEGACY = HERE.parents[1] / "research" / "dot"
CASES = ((6, 9554, 584, 5040000, 5420058, 1184, 125, 86, 69, 944, 17, 240, 'fbe4c2a1d0672716ff50dd674a035de95c6ced3e7fafeacea0f9d1b5aaf4671e', '6f1b549e694f6af18100187dde45bcf4d89eb43970dc764c477290e8004e3f33'), (8, 9044, 248, 5443200, 5717450, 480, 45, 30, 21, 336, 9, 144, '75c8ff9fcbcdbcc0d2e65585bbc027b31bcf9832fcda114c0b562a3b1eccd60f', 'df669796915cdc9a3473ab2829220e5df6926ca20141962e04d1beac2225f9e5'))

def require(ok, reason):
    if not ok:
        raise SystemExit("C082 failed: " + reason)


def main():
    require(hashlib.sha256(COLLECTOR.read_bytes()).hexdigest() ==
            "85f627910a101e8ee630f8ae71ec763392ede38ba50af31bdca0303966ed57dd",
            "collector digest")
    proofs = json.loads(lzma.decompress((HERE / "proofs.json.xz").read_bytes()))
    require(set(proofs) == {"6", "8"}, "exact proof scope")
    bounds = LEGACY / "residual17-w102-nine-link-315-even-2-42-capD.txt"
    env = dict(os.environ)
    env.pop("RIGHT_ONLY", None)
    for light, profiles, right, joins, work, legal, signatures, orbits, closed, reach_count, singles, single_count, pilot_sha, reach_sha in CASES:
        with tempfile.TemporaryDirectory(prefix="haruhi-c082-") as td:
            d = Path(td)
            for name in ("defect17-sequence-cap-overlay.json", "defect17-shortfall-budget6.json"):
                shutil.copyfile(LEGACY / name, d / name)
            shutil.copyfile(COLLECTOR, d / "check.cjs")

            def run(script, *args):
                subprocess.run(["node", str(script), *args], cwd=d, env=env, check=True,
                               timeout=130, stdout=subprocess.DEVNULL)

            def fixed_json(name, digest):
                raw = (d / name).read_bytes()
                require(hashlib.sha256(raw).hexdigest() == digest, name + " digest")
                return json.loads(raw)

            run(d / "check.cjs", str(bounds), str(light), "26", "8000000")
            x = fixed_json("pilot.json", pilot_sha)
            require(x["pair"] == [light, 26] and x["hit"] is False and x["endpointY"] == "0123456"
                    and len(x["profiles"]) == len(x["details"]) == profiles
                    and x["rightCount"] == right and x["joinAttempts"] == joins and x["work"] == work
                    and x["legal"] == legal and x["signatures"] == len(x["records"]) == signatures,
                    "unclipped exterior census")
            for name in ("reach.cjs", "reach-literal.cjs"):
                run(HERE / name, "pilot.json")
                q = fixed_json("reach.json", reach_sha)
                require(q["pair"] == [light, 26] and q["raw"] == signatures
                        and q["orbits"] == len(q["closed"]) + len(q["open"]) == orbits
                        and len(q["closed"]) == closed and len(q["open"]) == singles
                        and sum(z["count"] for z in q["closed"]) == reach_count
                        and all(type(z["missing"]) is int and 0 <= z["missing"] < 720 and z["R"] == 42
                                for z in q["closed"]), "exact reachability partition")
            (d / "single-input.json").write_text(json.dumps(q["open"], separators=(",", ":")))
            rows = proofs[str(light)]
            require(len(rows) == singles and all(set(z) == {"key", "R", "method", "W", "scale", "net"}
                                                 and z["method"] == "dual" for z in rows),
                    "exact integer receipt format")
            (d / "compact.json").write_text(json.dumps(rows, separators=(",", ":")))
            run(HERE / "compact-phase.cjs", "exact", "single-input.json", "compact.json", "checked.json")
            c = json.loads((d / "checked.json").read_bytes())
            require(not c["weak"] and not c["todo"] and len(c["c"]) == singles
                    and sum(z["count"] for z in c["c"]) == single_count
                    and all(z["exact"]["value"] > z["exact"]["threshold"] for z in c["c"])
                    and reach_count + single_count == legal,
                    "strict integer bounds complete the coverage")
    print("C082 verified: both heavy-26 pairs are excluded at all 1664 placements.")


if __name__ == "__main__":
    main()
