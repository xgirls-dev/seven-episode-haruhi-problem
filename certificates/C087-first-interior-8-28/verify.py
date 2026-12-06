"""Replay the first-interior (8,28) exclusion."""
import hashlib
import json
import lzma
import os
import shutil
import subprocess
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
FLOW = HERE / "compact-phase.cjs"
COLLECTOR = HERE.parent / "C043-first-interior-0-32" / "check-cached.cjs"
LEGACY = HERE.parents[1] / "research" / "dot"
CASES = ((8, 7040, 1948, 47819520, 48089034, 12600, 1081, 444, 168, 3968, 276, 8632, 'b50016174b8180f0644d40a330bb058b7080f068dec719ecd91df7472e03f168', 'b908d8b5a77bf248261182e22d4f589cc55e9888a594f2555a00913cab04972b'),)

def require(ok, reason):
    if not ok:
        raise SystemExit("C087 failed: " + reason)


def main():
    require(hashlib.sha256(COLLECTOR.read_bytes()).hexdigest() ==
            "85f627910a101e8ee630f8ae71ec763392ede38ba50af31bdca0303966ed57dd",
            "collector digest")
    require(hashlib.sha256(FLOW.read_bytes()).hexdigest() ==
            "dfe58c7a823d5fac5b98331dca56d80ea505093c8565b8c2960a4905063ca891", "integer checker digest")
    proofs = json.loads(lzma.decompress((HERE / "proofs.json.xz").read_bytes()))
    require(set(proofs) == {"8"}, "exact proof scope")
    bounds = LEGACY / "residual17-w102-nine-link-315-even-2-42-capD.txt"
    env = dict(os.environ)
    env.pop("RIGHT_ONLY", None)
    for light, profiles, right, joins, work, legal, signatures, orbits, closed, reach_count, singles, single_count, pilot_sha, reach_sha in CASES:
        with tempfile.TemporaryDirectory(prefix="haruhi-c087-") as td:
            d = Path(td)
            for name in ("defect17-sequence-cap-overlay.json", "defect17-shortfall-budget6.json"):
                shutil.copyfile(LEGACY / name, d / name)
            shutil.copyfile(COLLECTOR, d / "check.cjs")

            def run(script, *args):
                subprocess.run(["node", str(script), *args], cwd=d, env=env, check=True,
                               timeout=250, stdout=subprocess.DEVNULL)

            def fixed_json(name, digest):
                raw = (d / name).read_bytes()
                require(hashlib.sha256(raw).hexdigest() == digest, name + " digest")
                return json.loads(raw)

            run(d / "check.cjs", str(bounds), str(light), "28", "80000000")
            x = fixed_json("pilot.json", pilot_sha)
            require(x["pair"] == [light, 28] and x["hit"] is False and x["endpointY"] == "0123456"
                    and len(x["profiles"]) == len(x["details"]) == profiles
                    and x["rightCount"] == right and x["joinAttempts"] == joins and x["work"] == work
                    and x["legal"] == legal and x["signatures"] == len(x["records"]) == signatures,
                    "unclipped exterior census")
            for name in ("reach.cjs", "reach-literal.cjs"):
                run(HERE / name, "pilot.json")
                q = fixed_json("reach.json", reach_sha)
                require(q["pair"] == [light, 28] and q["raw"] == signatures
                        and q["orbits"] == len(q["closed"]) + len(q["open"]) == orbits
                        and len(q["closed"]) == closed and len(q["open"]) == singles
                        and sum(z["count"] for z in q["closed"]) == reach_count
                        and all(type(z["missing"]) is int and 0 <= z["missing"] < 720 and z["R"] == 46
                                for z in q["closed"]), "exact reachability partition")
            (d / "single-input.json").write_text(json.dumps(q["open"], separators=(",", ":")))
            rows = proofs[str(light)]
            require(len(rows) == singles and all(set(z) == {"key", "R", "method", "W", "scale", "net"}
                                                 and z["method"] == "dual" for z in rows),
                    "exact integer receipt format")
            (d / "compact.json").write_text(json.dumps(rows, separators=(",", ":")))
            run(FLOW, "exact", "single-input.json", "compact.json", "checked.json")
            c = json.loads((d / "checked.json").read_bytes())
            require(not c["weak"] and not c["todo"] and len(c["c"]) == singles
                    and sum(z["count"] for z in c["c"]) == single_count
                    and all(z["exact"]["value"] > z["exact"]["threshold"] for z in c["c"])
                    and reach_count + single_count == legal,
                    "strict integer bounds complete the coverage")
    print("C087 verified: all first-interior (8,28) placements are excluded.")


if __name__ == "__main__":
    main()
