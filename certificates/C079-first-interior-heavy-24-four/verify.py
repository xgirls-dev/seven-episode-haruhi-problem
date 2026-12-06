"""Replay four first-interior heavy-24 exclusions."""
import hashlib
import json
import os
import shutil
import subprocess
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
COLLECTOR = HERE.parent / "C043-first-interior-0-32" / "check-cached.cjs"
LEGACY = HERE.parents[1] / "research" / "dot"
CASES = ((6, 6946, 8, 40320, 272766, 8, 2, '952f1a1cb58ba28bdb6a262be9311672343c77a171c54e9bb0f08f5a45d467d9', (2, '6255741eea221025381c0a2d630b0ff407ccf23b3c7c2088f1f983a31007109f')), (8, 9554, 128, 2741760, 2977094, 128, 12, '0cc80b1824463414776e9b8781482612fa98c5369d96ec98596b93173d4b1b4c', (8, '74ee4f40b57a2a83c31170ed38c49b5a27514917d3a9c9c8a7c37454304f8a5b')), (10, 9044, 144, 4919040, 5141266, 0, 0, '4766f10ac16b624ede866af5417aed1492e45e71745c3cb0b62cca3941216451', None), (16, 1911, 800, 12096000, 12129239, 0, 0, '6de48503b54770ccda1c41d0362c5b4be17b3b04171aecca607a700f1ade7ac3', None))

def require(ok, reason):
    if not ok:
        raise SystemExit("C079 failed: " + reason)


def main():
    require(hashlib.sha256(COLLECTOR.read_bytes()).hexdigest() ==
            "85f627910a101e8ee630f8ae71ec763392ede38ba50af31bdca0303966ed57dd",
            "collector digest")
    bounds = LEGACY / "residual17-w102-nine-link-315-even-2-42-capD.txt"
    env = dict(os.environ)
    env.pop("RIGHT_ONLY", None)
    for light, profiles, right, joins, work, legal, signatures, digest, reach in CASES:
        with tempfile.TemporaryDirectory(prefix="haruhi-c079-") as td:
            d = Path(td)
            for name in ("defect17-sequence-cap-overlay.json", "defect17-shortfall-budget6.json"):
                shutil.copyfile(LEGACY / name, d / name)
            shutil.copyfile(COLLECTOR, d / "check.cjs")
            subprocess.run(["node", "check.cjs", str(bounds), str(light), "24", "16000000"],
                           cwd=d, env=env, check=True, timeout=100, stdout=subprocess.DEVNULL)
            raw = (d / "pilot.json").read_bytes()
            require(hashlib.sha256(raw).hexdigest() == digest, "census digest")
            x = json.loads(raw)
            require(x["pair"] == [light, 24] and x["hit"] is False and x["endpointY"] == "0123456"
                    and len(x["profiles"]) == len(x["details"]) == profiles
                    and x["rightCount"] == right and x["joinAttempts"] == joins and x["work"] == work
                    and x["legal"] == legal and x["signatures"] == len(x["records"]) == signatures,
                    "unclipped exterior census")
            if reach is None:
                require(legal == 0 and signatures == 0, "empty join census")
                continue
            for name in ("reach.cjs", "reach-literal.cjs"):
                subprocess.run(["node", str(HERE / name), "pilot.json"], cwd=d, env=env, check=True,
                               timeout=80, stdout=subprocess.DEVNULL)
                y = (d / "reach.json").read_bytes()
                require(hashlib.sha256(y).hexdigest() == reach[1], "reach digest")
                q = json.loads(y)
                require(q["pair"] == [light, 24] and q["raw"] == signatures and not q["open"]
                        and q["orbits"] == len(q["closed"]) == reach[0]
                        and sum(z["count"] for z in q["closed"]) == legal
                        and all(type(z["missing"]) is int and 0 <= z["missing"] < 720 and z["R"] == 38
                                for z in q["closed"]), "all placements obstructed by reachability")
    print("C079 verified: four heavy-24 pairs are excluded.")


if __name__ == "__main__":
    main()
