"""Replay the first-interior (6,30) exclusion."""
from collections import defaultdict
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
CASES = ((6, 7040, 5228, 64350720, 64817402, 85280, 9659, 3894, 2099, 37940, 1795, 47340, '2f1edd8a11fd6545fba7986ca4fb8e43ced2af8ee7310dc2f5d2fa18d89ea4b1', 'a10324df9d1771a27b0f7aaeb200cea9cad6a7ec1b83ed808aac24c1e40c8641'),)

def require(ok, reason):
    if not ok:
        raise SystemExit("C090 failed: " + reason)


def main():
    require(hashlib.sha256(COLLECTOR.read_bytes()).hexdigest() ==
            "85f627910a101e8ee630f8ae71ec763392ede38ba50af31bdca0303966ed57dd",
            "collector digest")
    require(hashlib.sha256(FLOW.read_bytes()).hexdigest() ==
            "d1129dee584ea06875a531e9482f2ae17c4cd5be446f000e99daf4e1c99e315e", "integer checker digest")
    files = ['proofs-00.json.xz', 'proofs-01.json.xz', 'proofs-02.json.xz', 'proofs-03.json.xz', 'proofs-04.json.xz', 'proofs-05.json.xz', 'proofs-06.json.xz', 'proofs-07.json.xz']
    proofs = [z for n in files for z in json.loads(lzma.decompress((HERE / n).read_bytes()))]
    require(len(proofs) == 941 and len({z["key"] for z in proofs}) == 941, "distinct mask receipts")
    bounds = LEGACY / "residual17-w102-nine-link-315-even-2-42-capD.txt"
    env = dict(os.environ)
    env.pop("RIGHT_ONLY", None)
    for light, profiles, right, joins, work, legal, signatures, orbits, closed, reach_count, singles, single_count, pilot_sha, reach_sha in CASES:
        with tempfile.TemporaryDirectory(prefix="haruhi-c090-") as td:
            d = Path(td)
            for name in ("defect17-sequence-cap-overlay.json", "defect17-shortfall-budget6.json"):
                shutil.copyfile(LEGACY / name, d / name)
            shutil.copyfile(COLLECTOR, d / "check.cjs")

            def run(script, *args):
                subprocess.run(["node", str(script), *args], cwd=d, env=env, check=True,
                               timeout=390, stdout=subprocess.DEVNULL)

            def fixed_json(name, digest):
                raw = (d / name).read_bytes()
                require(hashlib.sha256(raw).hexdigest() == digest, name + " digest")
                return json.loads(raw)

            run(d / "check.cjs", str(bounds), str(light), "30", "80000000")
            x = fixed_json("pilot.json", pilot_sha)
            require(x["pair"] == [light, 30] and x["hit"] is False and x["endpointY"] == "0123456"
                    and len(x["profiles"]) == len(x["details"]) == profiles
                    and x["rightCount"] == right and x["joinAttempts"] == joins and x["work"] == work
                    and x["legal"] == legal and x["signatures"] == len(x["records"]) == signatures,
                    "unclipped exterior census")
            for name in ("reach.cjs", "reach-literal.cjs"):
                run(HERE / name, "pilot.json")
                q = fixed_json("reach.json", reach_sha)
                require(q["pair"] == [light, 30] and q["raw"] == signatures
                        and q["orbits"] == len(q["closed"]) + len(q["open"]) == orbits
                        and len(q["closed"]) == closed and len(q["open"]) == singles
                        and sum(z["count"] for z in q["closed"]) == reach_count
                        and all(type(z["missing"]) is int and 0 <= z["missing"] < 720 and z["R"] == 50
                                for z in q["closed"]), "exact reachability partition")
            (d / "single-input.json").write_text(json.dumps(q["open"], separators=(",", ":")))
            by = defaultdict(list)
            for z in q["open"]:
                by[z["mask"]].append(z)
            lookup = {z["key"]: z for z in proofs}
            rows = []
            for mask, members in sorted(by.items()):
                suffixes = sorted(z["suffix"] for z in members)
                require(len(set(suffixes)) == len(members), "exact distinct suffixes")
                group_key = mask + ":" + ",".join(suffixes)
                require(group_key in lookup, "missing mask receipt")
                z = lookup.pop(group_key)
                require(set(z) == {"key", "R", "method", "W", "scale", "net"}
                        and z["method"] == "dual" and z["R"] == 50, "exact receipt format")
                rows.extend(dict(z, key=x["key"]) for x in members)
            require(not lookup and len(rows) == singles, "exact projection coverage")
            (d / "compact.json").write_text(json.dumps(rows, separators=(",", ":")))
            run(FLOW, "exact", "single-input.json", "compact.json", "checked.json")
            c = json.loads((d / "checked.json").read_bytes())
            require(not c["weak"] and not c["todo"] and len(c["c"]) == singles
                    and sum(z["count"] for z in c["c"]) == single_count
                    and all(z["exact"]["value"] > z["exact"]["threshold"] for z in c["c"])
                    and reach_count + single_count == legal,
                    "strict integer bounds complete the coverage")
    print("C090 verified: all first-interior (6,30) placements are excluded.")


if __name__ == "__main__":
    main()
