"""Replay the first-interior (10,26) exclusion."""
import hashlib
import json
import os
import shutil
import subprocess
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
FLOW = HERE.parent / "C082-first-interior-heavy-26-two" / "compact-phase.cjs"
COLLECTOR = HERE.parent / "C043-first-interior-0-32" / "check-cached.cjs"
LEGACY = HERE.parents[1] / "research" / "dot"
CASES = ((10, 7040, 1172, 43908480, 44130238, 272, 21, 14, 6, 80, 8, 192, '83dd8a17ba9346a0421aa0b8c6e1ad2b4d0a513c098555d36753bd5a0b551d2c', '3783fc722194825233e1db407f6a466a0d942e779e02bacba36b92bd6b9945c0'),)

def require(ok, reason):
    if not ok:
        raise SystemExit("C085 failed: " + reason)


def main():
    require(hashlib.sha256(COLLECTOR.read_bytes()).hexdigest() ==
            "85f627910a101e8ee630f8ae71ec763392ede38ba50af31bdca0303966ed57dd",
            "collector digest")
    require(hashlib.sha256(FLOW.read_bytes()).hexdigest() ==
            "c00dccb4681eaf43a74f83e9d375203c87ca21c9c0b79eaab70a3f8116f9b91f", "integer checker digest")
    proofs = json.loads((HERE / "proofs.json").read_bytes())
    require(set(proofs) == {"10"}, "exact proof scope")
    bounds = LEGACY / "residual17-w102-nine-link-315-even-2-42-capD.txt"
    env = dict(os.environ)
    env.pop("RIGHT_ONLY", None)
    for light, profiles, right, joins, work, legal, signatures, orbits, closed, reach_count, singles, single_count, pilot_sha, reach_sha in CASES:
        with tempfile.TemporaryDirectory(prefix="haruhi-c085-") as td:
            d = Path(td)
            for name in ("defect17-sequence-cap-overlay.json", "defect17-shortfall-budget6.json"):
                shutil.copyfile(LEGACY / name, d / name)
            shutil.copyfile(COLLECTOR, d / "check.cjs")

            def run(script, *args):
                subprocess.run(["node", str(script), *args], cwd=d, env=env, check=True,
                               timeout=230, stdout=subprocess.DEVNULL)

            def fixed_json(name, digest):
                raw = (d / name).read_bytes()
                require(hashlib.sha256(raw).hexdigest() == digest, name + " digest")
                return json.loads(raw)

            run(d / "check.cjs", str(bounds), str(light), "26", "80000000")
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
            run(FLOW, "exact", "single-input.json", "compact.json", "checked.json")
            c = json.loads((d / "checked.json").read_bytes())
            require(not c["weak"] and not c["todo"] and len(c["c"]) == singles
                    and sum(z["count"] for z in c["c"]) == single_count
                    and all(z["exact"]["value"] > z["exact"]["threshold"] for z in c["c"])
                    and reach_count + single_count == legal,
                    "strict integer bounds complete the coverage")
    print("C085 verified: all first-interior (10,26) placements are excluded.")


if __name__ == "__main__":
    main()
