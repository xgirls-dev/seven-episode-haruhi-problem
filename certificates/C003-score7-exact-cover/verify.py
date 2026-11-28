"""Re-solve the 18 score-7 pairs. Exit 0 only if every cover is empty and uncapped."""

from hashlib import sha256
from importlib.util import module_from_spec, spec_from_file_location
from pathlib import Path
import json
import sys
import time

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
SUMS = HERE / "SHA256SUMS"
ALPHABET = "1234567"
NODE_CAP = 250000


def check_manifest():
    for line in SUMS.read_text().splitlines():
        if not line.strip():
            continue
        digest, name = line.split(maxsplit=1)
        name = name[1:] if name.startswith((" ", "*")) else name
        actual = sha256((HERE / name).read_bytes()).hexdigest()
        if actual != digest:
            raise SystemExit(f"Hash mismatch for {name}")


def load_finish():
    sys.path.insert(0, str(ROOT / "continuation"))
    spec = spec_from_file_location("finish_attachments", ROOT / "continuation/finish-attachments.py")
    module = module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def rotation_class(state):
    if len(set(state)) < 6:
        return None
    missing = next(symbol for symbol in ALPHABET if symbol not in state)
    cycle = state + missing
    cut = cycle.index(min(cycle))
    return cycle[cut:] + cycle[:cut]


def classes_of(euler, states):
    mask = 0
    for state in states:
        cls = euler.classes.get(state)
        if cls is not None:
            mask |= 1 << cls
    return mask


def cycle_states(word):
    doubled = word + word
    return [doubled[index:index + 6] for index in range(len(word))]


def path_states(word):
    return [word[index:index + 6] for index in range(len(word) - 5)]


def require_geometry(euler, row):
    path = row["path"]
    circle = row["circle"]
    slots = row["ordinarySlots"]
    if not isinstance(slots, int) or slots < 0:
        raise SystemExit("Bad slot count")
    pstates = path_states(path)
    cstates = cycle_states(circle)
    if len(set(pstates)) != len(pstates) or len(set(cstates)) != len(cstates):
        raise SystemExit("Path or cycle repeats a state")
    if euler.classes.get(pstates[0]) is None or euler.classes.get(pstates[-1]) is None:
        raise SystemExit("Path endpoint is not a six-distinct state")
    covered = set()
    for state in cstates:
        cls = rotation_class(state)
        if cls is not None:
            covered.add(cls)
    score = 6 * len(covered) - 5 * len(circle)
    if score != 7 or len(circle) not in (133, 139, 145):
        raise SystemExit(f"Cycle is not a claimed score-7 shape: period {len(circle)} score {score}")
    path_mask = classes_of(euler, pstates)
    circle_mask = classes_of(euler, cstates)
    path_classes = path_mask.bit_count()
    path_score = 6 * (path_classes - 1) - 5 * (len(path) - 6)
    overlap = (path_mask & circle_mask).bit_count()
    missing = 720 - (path_mask | circle_mask).bit_count()
    slack = 5 * slots - missing
    arcs = (len(path) - 6) + len(circle) + 6 * slots
    if not 0 <= slack <= 4 or arcs > 858:
        raise SystemExit(f"Instance is outside the slack model: slack {slack} arcs {arcs}")
    if path_score + score - 6 * overlap - 6 * slack < 24:
        raise SystemExit("Instance cannot reach length 5904 under the score identity")


def main():
    started = time.time()
    check_manifest()
    finish = load_finish()
    euler = finish.load_euler()
    rows = [json.loads(line) for line in (HERE / "pairs.jsonl").read_text().splitlines() if line.strip()]
    if len(rows) != 18:
        raise SystemExit(f"Expected 18 pairs, found {len(rows)}")
    for index, row in enumerate(rows, 1):
        require_geometry(euler, row)
        answer, _nodes, capped, method = finish.solve(
            euler, row["path"], row["circle"], row["ordinarySlots"], NODE_CAP,
        )
        if capped or method != "exact cover" or answer is not None:
            raise SystemExit(f"Pair {index} did not come back empty: capped={capped} method={method}")
    elapsed = time.time() - started
    print(f"C003 holds. 18 score-7 pairs, no word, none capped, {elapsed:.1f}s.")


if __name__ == "__main__":
    sys.exit(main())
