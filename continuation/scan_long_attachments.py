"""Check saved open paths against one nonordinary cycle and ordinary six-cycles."""

from collections import defaultdict
from itertools import combinations, permutations
from pathlib import Path
import argparse
import json

from importlib.util import module_from_spec, spec_from_file_location


ROOT = Path(__file__).resolve().parents[1]
ALPHABET = "1234567"
SOURCES = (
    "research/round3/forest/target-density-words.txt",
    "research/round3/forest/top-density-words.txt",
    "research/round3/forest/varied-density-words.txt",
    "research/turn3/dna/kernel-donors.txt",
    "research/turn3/dna/trim-donors.txt",
    "research/turn3/dna/words-extend91.txt",
)


def load_euler():
    filename = ROOT / "research/turn3/dna/euler_mixed.py"
    spec = spec_from_file_location("archived_euler", filename)
    module = module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def states(word, circular=False):
    spelling = word + word[:5] if circular else word
    return [spelling[i:i + 6] for i in range(len(spelling) - 5)]


def profile(vertices, classes):
    covered = 0
    repeated = set()
    for vertex in vertices:
        cls = classes.get(vertex)
        if cls is None:
            repeated.add(vertex)
        else:
            covered |= 1 << cls
    return covered, frozenset(repeated)


def anchor_components(profiles):
    components = []
    for mask, hubs in profiles:
        pending = []
        for old_mask, old_hubs in components:
            if mask & old_mask or hubs & old_hubs:
                mask |= old_mask
                hubs = hubs | old_hubs
            else:
                pending.append((old_mask, old_hubs))
        pending.append((mask, hubs))
        components = pending
    return [mask for mask, _ in components]


def normalize(word):
    mapping = str.maketrans("".join(dict.fromkeys(word[:6] + ALPHABET)), ALPHABET)
    return word.translate(mapping)


def read_paths(files, classes):
    result = {}
    for filename in files:
        for raw in (ROOT / filename).read_text().splitlines():
            if len(raw) < 6 or not set(raw) <= set(ALPHABET):
                continue
            word = normalize(raw)
            vertices = states(word)
            if vertices[0] not in classes or vertices[-1] not in classes:
                continue
            if len(set(vertices)) != len(vertices):
                continue
            mask, hubs = profile(vertices, classes)
            result.setdefault((len(word), mask, hubs), word)
    return result


def read_donors(audit, classes, periods, minimum_score):
    tested = set()
    translations = [str.maketrans(ALPHABET, "".join(p)) for p in permutations(ALPHABET)]
    for row in map(json.loads, audit.read_text(encoding="utf-8-sig").splitlines()):
        if row["period"] not in periods:
            continue
        for normalized, score in row["cycles"].items():
            if score < minimum_score:
                continue
            for rename in translations:
                word = normalized.translate(rename)
                mask, hubs = profile(states(word, circular=True), classes)
                key = len(word), mask, hubs
                if key in tested:
                    continue
                tested.add(key)
                yield word, score, mask, hubs


def search(audit, path_files, periods, minimum_score, euler, output):
    donors = list(read_donors(audit, euler.classes, periods, minimum_score))
    paths = read_paths(path_files, euler.classes)
    ordinary = [sum(1 << cls for cls in group) for word, group, _ in euler.rings if len(word) == 6]
    by_hub = defaultdict(list)
    for index, (_, _, _, hubs) in enumerate(donors):
        for hub in hubs:
            by_hub[hub].append(index)
    maximum_score = max(score for _, score, _, _ in donors)
    comparisons = 0
    density_hits = 0
    candidates = 0
    checked_unions = set()
    all_classes = (1 << 720) - 1
    for (length, mask, hubs), path in paths.items():
        path_score = 6 * (mask.bit_count() - 1) - 5 * (length - 6)
        if path_score + maximum_score < 24:
            continue
        if path_score + maximum_score < 30:
            indices = {index for hub in hubs for index in by_hub[hub]}
        else:
            indices = range(len(donors))
        for index in indices:
            circle, score, ring_mask, ring_hubs = donors[index]
            comparisons += 1
            overlap = (mask & ring_mask).bit_count()
            touches_path = bool(overlap or hubs & ring_hubs)
            if not touches_path:
                overlap = 1
            if path_score + score - 6 * overlap < 24:
                continue
            missing_mask = all_classes ^ (mask | ring_mask)
            missing = missing_mask.bit_count()
            ordinary_slots = (864 - length - len(circle)) // 6
            slack = 5 * ordinary_slots - missing
            if slack < 0:
                continue
            density_hits += 1
            if not touches_path and slack == 0:
                continue
            key = missing_mask, ordinary_slots, (0, 0) if touches_path else (mask, ring_mask)
            if key in checked_unions:
                continue
            checked_unions.add(key)
            potential = 0
            for bitmask in ordinary:
                available = bitmask & missing_mask
                if available.bit_count() >= 5 - slack:
                    potential |= available
            if potential != missing_mask:
                continue
            candidates += 1
            output.write(json.dumps({
                "path": path,
                "circle": circle,
                "ordinarySlots": ordinary_slots,
                "missingClasses": missing,
            }) + "\n")
            output.flush()
    print(json.dumps({
        "periods": sorted(periods),
        "minimumCycleScore": minimum_score,
        "paths": len(paths),
        "donors": len(donors),
        "comparisons": comparisons,
        "densityHits": density_hits,
        "checkedUnions": len(checked_unions),
        "candidates": candidates,
    }), flush=True)


def search_two(audit, path_files, periods, minimum_score, euler, output):
    donors = list(read_donors(audit, euler.classes, periods, minimum_score))
    paths = read_paths(path_files, euler.classes)
    ordinary = [sum(1 << cls for cls in group) for word, group, _ in euler.rings if len(word) == 6]
    max_score = max(score for _, score, _, _ in donors)
    all_classes = (1 << 720) - 1
    comparisons = density_hits = candidates = 0
    checked = set()
    for (length, root, hubs), path in paths.items():
        path_score = 6 * (root.bit_count() - 1) - 5 * (length - 6)
        if path_score + 2 * max_score < 24:
            continue
        nearby = []
        for circle, score, mask, repeated in donors:
            overlap = (root & mask).bit_count()
            if path_score + score + max_score - 6 * overlap >= 24:
                nearby.append((circle, score, mask, repeated, overlap))
        for left, right in combinations(nearby, 2):
            comparisons += 1
            a, score_a, mask_a, hubs_a, shared_a = left
            b, score_b, mask_b, hubs_b, shared_b = right
            overlap = shared_a + shared_b + (mask_a & mask_b & ~root).bit_count()
            if path_score + score_a + score_b - 6 * overlap < 24:
                continue
            missing = all_classes ^ (root | mask_a | mask_b)
            ordinary_slots = (864 - length - len(a) - len(b)) // 6
            slack = 5 * ordinary_slots - missing.bit_count()
            if slack < 0:
                continue
            density_hits += 1
            components = anchor_components([(root, hubs), (mask_a, hubs_a), (mask_b, hubs_b)])
            if slack < len(components) - 1:
                continue
            key = ordinary_slots, tuple(sorted(components))
            if key in checked:
                continue
            checked.add(key)
            potential = 0
            for bitmask in ordinary:
                available = bitmask & missing
                if available.bit_count() >= 5 - slack:
                    potential |= available
            if potential != missing:
                continue
            candidates += 1
            output.write(json.dumps({
                "path": path,
                "circles": [a, b],
                "ordinarySlots": ordinary_slots,
                "missingClasses": missing.bit_count(),
            }) + "\n")
    print(json.dumps({
        "periods": sorted(periods), "minimumCycleScore": minimum_score, "circles": 2,
        "paths": len(paths), "donors": len(donors), "comparisons": comparisons,
        "densityHits": density_hits, "checkedUnions": len(checked), "candidates": candidates,
    }), flush=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("audit", type=Path)
    parser.add_argument("periods", nargs="+", type=int)
    parser.add_argument("--minimum-cycle-score", type=int, default=1)
    parser.add_argument("--copies", type=int, choices=(1, 2), default=1)
    parser.add_argument("--paths", nargs="*", type=Path, default=())
    parser.add_argument("--paths-only", action="store_true")
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    euler = load_euler()
    # Extra files are supplementary open paths, in addition to the archived bank.
    # An absolute path is kept; a relative path is read from the repository root.
    path_files = [] if args.paths_only else list(SOURCES)
    if args.paths_only and not args.paths:
        parser.error("--paths-only requires --paths")
    for filename in args.paths:
        path_files.append(filename if filename.is_absolute() else Path(filename))
    with args.output.open("x", encoding="utf-8") as output:
        scan = search if args.copies == 1 else search_two
        scan(args.audit, path_files, set(args.periods), args.minimum_cycle_score, euler, output)
