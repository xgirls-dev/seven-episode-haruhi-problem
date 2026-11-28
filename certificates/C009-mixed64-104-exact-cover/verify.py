"""Re-solve the 4,226 mixed period-64 and period-104 pairs."""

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


def cycle_score(word):
    doubled = word + word
    states = [doubled[i:i + 6] for i in range(len(word))]
    if len(set(states)) != len(states):
        raise SystemExit("Cycle repeats a state")
    covered = {cls for state in states if (cls := rotation_class(state)) is not None}
    return 6 * len(covered) - 5 * len(word), states


def classes_of(euler, states):
    mask = 0
    for state in states:
        cls = euler.classes.get(state)
        if cls is not None:
            mask |= 1 << cls
    return mask


def require_geometry(euler, row):
    circles = row["circles"]
    if len(circles) != 2:
        raise SystemExit("Expected two cycles")
    masks = []
    periods = []
    for circle in circles:
        score, states = cycle_score(circle)
        if len(circle) not in (64, 104) or score < 4:
            raise SystemExit(f"Unexpected cycle period {len(circle)} score {score}")
        periods.append(len(circle))
        masks.append(classes_of(euler, states))
    path = row["path"]
    pstates = [path[i:i + 6] for i in range(len(path) - 5)]
    if len(set(pstates)) != len(pstates):
        raise SystemExit("Path repeats a state")
    covered = classes_of(euler, pstates)
    for mask in masks:
        covered |= mask
    missing = 720 - covered.bit_count()
    slots = row["ordinarySlots"]
    slack = 5 * slots - missing
    arcs = (len(path) - 6) + sum(periods) + 6 * slots
    if not 0 <= slack <= 4 or arcs > 858:
        raise SystemExit(f"Outside the slack model: slack {slack} arcs {arcs}")
    return tuple(periods)


def main():
    started = time.time()
    check_manifest()
    finish = load_finish()
    euler = finish.load_euler()
    rows = [json.loads(line) for line in (HERE / "pairs.jsonl").read_text().splitlines() if line.strip()]
    if len(rows) != 4226:
        raise SystemExit(f"Expected 4226 pairs, found {len(rows)}")
    kinds = { (64, 104): 0, (64, 64): 0 }
    for index, row in enumerate(rows, 1):
        periods = tuple(sorted(require_geometry(euler, row)))
        if periods not in kinds:
            raise SystemExit(f"Pair {index} has periods {periods}")
        kinds[periods] += 1
        answer, _nodes, capped, method = finish.solve(
            euler, row["path"], row["circles"], row["ordinarySlots"], NODE_CAP,
        )
        if capped or method != "exact cover" or answer is not None:
            raise SystemExit(f"Pair {index} did not come back empty")
    if kinds[(64, 104)] != 4074 or kinds[(64, 64)] != 152:
        raise SystemExit(f"Unexpected period mix {kinds}")
    elapsed = time.time() - started
    print(f"C009 holds. 4074 mixed pairs and 152 double period-64 pairs, no word, {elapsed:.1f}s.")


if __name__ == "__main__":
    sys.exit(main())
