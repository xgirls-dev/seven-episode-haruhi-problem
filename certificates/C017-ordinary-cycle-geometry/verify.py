"""Check that every ordinary six-cycle has six classes and no repeated letter."""

from hashlib import sha256
from pathlib import Path
import sys
import time

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
SUMS = HERE / "SHA256SUMS"
ALPHABET = "1234567"
CYCLES = ROOT / "research/turn3/dna/cycles-6.txt"


def check_manifest():
    for line in SUMS.read_text().splitlines():
        if not line.strip():
            continue
        digest, name = line.split(maxsplit=1)
        name = name[1:] if name.startswith((" ", "*")) else name
        actual = sha256((HERE / name).read_bytes()).hexdigest()
        if actual != digest:
            raise SystemExit(f"Hash mismatch for {name}")


def rotation_class(state):
    missing = next(symbol for symbol in ALPHABET if symbol not in state)
    cycle = state + missing
    cut = cycle.index(min(cycle))
    return cycle[cut:] + cycle[:cut]


def main():
    started = time.time()
    check_manifest()
    seen = set()
    count = 0
    for line in CYCLES.read_text().splitlines():
        if not line.strip():
            continue
        parts = line.split()
        word, listed = parts[0], parts[1:]
        count += 1
        if len(word) != 6 or len(set(word)) != 6:
            raise SystemExit(f"{word} is not six distinct letters")
        doubled = word + word
        states = [doubled[i:i + 6] for i in range(6)]
        if len(set(states)) != 6:
            raise SystemExit(f"{word} does not have six distinct rotations")
        classes = []
        for state in states:
            if len(set(state)) != 6 or state[0] == state[5]:
                raise SystemExit(f"{word} has a repeated-letter state {state}")
            classes.append(rotation_class(state))
        if len(set(classes)) != 6:
            raise SystemExit(f"{word} does not meet six classes")
        if frozenset(classes) in seen:
            raise SystemExit(f"Duplicate class set for {word}")
        seen.add(frozenset(classes))
        if len(listed) != 6:
            raise SystemExit(f"{word} does not list six classes")
    if count != 840:
        raise SystemExit(f"Expected 840 cycles, found {count}")
    # Match the stored indices to the same numbering the exact-cover solver uses.
    sys.path.insert(0, str(ROOT / "continuation"))
    from scan_long_attachments import load_euler
    euler = load_euler()
    ordinary = [(word, group) for word, group, _hubs in euler.rings if len(word) == 6]
    if len(ordinary) != 840:
        raise SystemExit("Solver did not load 840 ordinary cycles")
    for word, group in ordinary:
        doubled = word + word
        classes = set()
        for index in range(6):
            state = doubled[index:index + 6]
            cls = euler.classes.get(state)
            if cls is None or state[0] == state[-1]:
                raise SystemExit(f"Solver cycle {word} is not six distinct classes")
            classes.add(cls)
        if classes != set(group) or len(classes) != 6:
            raise SystemExit(f"Stored classes of {word} disagree with its states")
    elapsed = time.time() - started
    print(f"C017 holds. 840 ordinary cycles, six classes each, no repeated letter, {elapsed:.1f}s.")


if __name__ == "__main__":
    sys.exit(main())
