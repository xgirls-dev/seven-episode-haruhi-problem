"""Recompute C001 from the catalogue. Exit 0 only if every short deletion loses a permutation."""

from collections import defaultdict
from hashlib import sha256
from pathlib import Path
import sys
import time

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
CATALOGUE = ROOT / "research/sol/delivery/catalogue.txt"
SUMS = HERE / "SHA256SUMS"


def check_manifest():
    """Reject a catalogue or statement that no longer matches the manifest."""
    lines = [line for line in SUMS.read_text().splitlines() if line.strip()]
    for line in lines:
        digest, name = line.split(maxsplit=1)
        # sha256sum writes two spaces, or space-asterisk for binary. Accept either.
        name = name[1:] if name.startswith((" ", "*")) else name
        path = HERE / name
        actual = sha256(path.read_bytes()).hexdigest()
        if actual != digest:
            raise SystemExit(f"Hash mismatch for {name}")


def permutation_counts(word):
    counts = defaultdict(int)
    for index in range(len(word) - 6):
        window = word[index:index + 7]
        if len(set(window)) == 7:
            counts[window] += 1
    return counts


def deletion_loses_a_permutation(word, start, count, counts):
    if count <= 0 or start < 0 or start + count > len(word):
        return True
    lost = defaultdict(int)
    first = max(0, start - 6)
    last = min(len(word) - 6, start + count)
    for index in range(first, max(first, last)):
        window = word[index:index + 7]
        if len(set(window)) == 7:
            lost[window] += 1
    left = word[max(0, start - 6):start]
    right = word[start + count:start + count + 6]
    fragment = left + right
    junction = len(left)
    regained = set()
    for index in range(len(fragment) - 6):
        if index < junction < index + 7:
            window = fragment[index:index + 7]
            if len(set(window)) == 7:
                regained.add(window)
    for window, copies in lost.items():
        if counts[window] <= copies and window not in regained:
            return True
    return False


def self_test():
    """A one-symbol deletion of a tiny non-covering word is not the claim; the loss test must notice a unique window."""
    word = "12345671234567"
    counts = permutation_counts(word)
    # The first permutation occurs once. Deleting its middle symbol must be reported as a loss.
    if not deletion_loses_a_permutation(word, 3, 1, counts):
        raise SystemExit("Self-test failed: a unique permutation was not reported lost")


def main():
    started = time.time()
    check_manifest()
    self_test()
    words = [line.strip() for line in CATALOGUE.read_text().splitlines() if line.strip()]
    if len(words) != 98:
        raise SystemExit(f"Expected 98 catalogue words, found {len(words)}")
    symbol_tests = state_tests = 0
    for number, word in enumerate(words, 1):
        if len(word) != 5905:
            raise SystemExit(f"Word {number} has length {len(word)}")
        counts = permutation_counts(word)
        if len(counts) != 5040:
            raise SystemExit(f"Word {number} covers {len(counts)} permutations")
        for width in (1, 2, 3):
            for start in range(len(word) - width + 1):
                symbol_tests += 1
                if not deletion_loses_a_permutation(word, start, width, counts):
                    raise SystemExit(f"Word {number} survives deleting {width} symbols at {start}")
        positions = defaultdict(list)
        for index in range(len(word) - 5):
            positions[word[index:index + 6]].append(index)
        for indexes in positions.values():
            for i, right in enumerate(indexes):
                for left in indexes[:i]:
                    state_tests += 1
                    if not deletion_loses_a_permutation(word, left, right - left, counts):
                        raise SystemExit(
                            f"Word {number} survives deleting {right - left} symbols at {left}"
                        )
    elapsed = time.time() - started
    print(
        f"C001 holds. 98 words, {symbol_tests} symbol deletions, "
        f"{state_tests} repeated-state deletions, {elapsed:.1f}s."
    )


if __name__ == "__main__":
    sys.exit(main())
