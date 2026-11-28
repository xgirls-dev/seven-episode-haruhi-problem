"""Try to shorten the 98 archived 5905-play words.

Three exhaustive neighbourhoods, each checked by rebuilding the word:

1. Delete 1, 2, or 3 consecutive symbols and keep every permutation.
2. Delete the block between two equal six-symbol states when every permutation
   in that block also occurs outside it.
3. In one supplementary decomposition, replace the open path between two of
   its states by the unique shortest de Bruijn walk, when that walk is
   shorter, introduces no permutation arc, keeps every class that the cycles
   do not already cover, and avoids vertices used by the cycles.

A word is written only after the independent playlist checker accepts it.
The decomposition control rebuilds each archived word before any shortcut is
accepted from that word.
"""

from collections import defaultdict
from itertools import permutations
from pathlib import Path
import argparse
import json
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from scan_long_attachments import load_euler, profile, states

ROOT = Path(__file__).resolve().parents[1]
CATALOGUE = ROOT / "research/sol/delivery/catalogue.txt"
ALPHABET = "1234567"


def permutation_counts(word):
    counts = defaultdict(int)
    for index in range(len(word) - 6):
        window = word[index:index + 7]
        if len(set(window)) == 7:
            counts[window] += 1
    return counts


def deletion_keeps_cover(word, start, count, counts):
    """True if deleting word[start:start+count] preserves every permutation."""
    if count <= 0 or start < 0 or start + count > len(word):
        return False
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
    for index in range(max(0, len(fragment) - 6)):
        if index < junction < index + 7:
            window = fragment[index:index + 7]
            if len(set(window)) == 7:
                regained.add(window)
    for window, copies in lost.items():
        if counts[window] <= copies and window not in regained:
            return False
    return True


def repeated_state_cuts(word, counts):
    seen = defaultdict(list)
    hits = []
    for index in range(len(word) - 5):
        state = word[index:index + 6]
        for earlier in seen[state]:
            if deletion_keeps_cover(word, earlier, index - earlier, counts):
                hits.append((earlier, index - earlier))
                return hits
        seen[state].append(index)
    return hits


def supplementary_arcs(word):
    """Arcs left after one copy of every permutation is removed.

    A repeated permutation stays. Its second copy is a supplementary arc, not
    another required permutation.
    """
    arcs = []
    seen = set()
    for index in range(len(word) - 6):
        window = word[index:index + 7]
        if len(set(window)) == 7 and window not in seen:
            seen.add(window)
            continue
        arcs.append((word[index:index + 6], word[index + 1:index + 7]))
    return arcs


def trail_from(arcs, start):
    pending = defaultdict(list)
    for source, target in arcs:
        pending[source].append(target)
    stack = [start]
    trail = []
    while stack:
        vertex = stack[-1]
        if pending[vertex]:
            stack.append(pending[vertex].pop())
        else:
            trail.append(stack.pop())
    trail.reverse()
    unused = [(source, target) for source, targets in pending.items() for target in targets]
    return trail, unused


def functional_cycles(arcs):
    """Decompose a balanced directed graph into simple cycles.

    Outdegree may exceed 1. Returns None when a walk fails to close.
    """
    pending = defaultdict(list)
    indeg = defaultdict(int)
    for source, target in arcs:
        pending[source].append(target)
        indeg[target] += 1
    for vertex in set(pending) | set(indeg):
        if len(pending[vertex]) != indeg[vertex]:
            return None
    cycles = []
    for start in list(pending):
        while pending[start]:
            stack = [start]
            trail = []
            while stack:
                vertex = stack[-1]
                if pending[vertex]:
                    stack.append(pending[vertex].pop())
                else:
                    trail.append(stack.pop())
            trail.reverse()
            if len(trail) < 2 or trail[0] != trail[-1]:
                return None
            sequence, peeled = split_closed_walks(trail)
            if len(sequence) != 1:
                return None
            cycles.extend(peeled)
    if any(pending.values()):
        return None
    return cycles


def split_closed_walks(trail):
    sequence = trail
    cycles = []
    while True:
        previous = {}
        cut = None
        for index, vertex in enumerate(sequence):
            if vertex in previous:
                cut = (previous[vertex], index)
                break
            previous[vertex] = index
        if cut is None:
            return sequence, cycles
        left, right = cut
        cycles.append(sequence[left:right])
        sequence = sequence[:left] + sequence[right:]


def cyclic_word(vertices):
    letters = [vertex[0] for vertex in vertices]
    word = "".join(letters)
    doubled = word + word
    for index, vertex in enumerate(vertices):
        if doubled[index:index + 6] != vertex:
            return None
    return word


def path_word(vertices):
    if not vertices:
        return ""
    return vertices[0] + "".join(vertex[-1] for vertex in vertices[1:])


def walks_between(source, target, longest):
    """Every de Bruijn walk of length 1..longest from source to target."""
    for distance in range(1, longest + 1):
        if source[distance:] != target[:6 - distance]:
            continue
        walk = []
        cursor = source
        for symbol in target[6 - distance:]:
            cursor = cursor[1:] + symbol
            walk.append(cursor)
        if walk and walk[-1] == target:
            yield walk


def permutation_arc(source, target):
    return len(set(source + target[-1])) == 7


def assemble(path, cycles):
    adjacency = defaultdict(list)
    for perm in permutations(ALPHABET):
        spelling = "".join(perm)
        adjacency[spelling[:6]].append(spelling[1:])
    def add_piece(word, circular):
        text = word + (word[:6] if circular else "")
        steps = len(word) if circular else len(word) - 6
        for index in range(steps):
            adjacency[text[index:index + 6]].append(text[index + 1:index + 7])
    add_piece(path, False)
    for cycle in cycles:
        add_piece(cycle, True)
    stack = [path[:6]]
    order = []
    while stack:
        vertex = stack[-1]
        if adjacency[vertex]:
            stack.append(adjacency[vertex].pop())
        else:
            order.append(stack.pop())
    if any(adjacency.values()):
        return None
    order.reverse()
    return order[0] + "".join(vertex[-1] for vertex in order[1:])


def covered_classes(vertices, classes):
    found = set()
    for vertex in vertices:
        cls = classes.get(vertex)
        if cls is not None:
            found.add(cls)
    return found


def iter_shortcuts(path_vertices, cycle_vertex_lists, classes, stats=None):
    """Yield shorter simple paths whose class union with the cycles stays connected.

    Every class that lies only on the open path has to survive. Every cycle has
    to meet the surviving path, or meet another cycle that does, through a
    shared class. The walk is the unique shortest de Bruijn path between two
    states of the open path. Every de Bruijn length from 1 through 6 is tried.
    """
    cycle_vertices = set()
    cycle_class_sets = []
    for vertices in cycle_vertex_lists:
        cycle_vertices.update(vertices)
        cycle_class_sets.append(covered_classes(vertices, classes))
    positions = defaultdict(list)
    for index, vertex in enumerate(path_vertices):
        cls = classes.get(vertex)
        if cls is not None:
            positions[cls].append(index)
    path_classes = set(positions)
    only_on_path = [cls for cls in path_classes if all(cls not in group for group in cycle_class_sets)]
    on_path = set(path_vertices)
    for left, source in enumerate(path_vertices):
        for right in range(left + 2, len(path_vertices)):
            removed = path_vertices[left + 1:right]
            if any(vertex in cycle_vertices for vertex in removed):
                continue
            removed_set = set(removed)
            span = right - left
            for walk in walks_between(source, path_vertices[right], min(6, span - 1)):
                if stats is not None:
                    stats["walks"] += 1
                saved = span - len(walk)
                cursor = source
                blocked = False
                for vertex in walk:
                    if permutation_arc(cursor, vertex):
                        blocked = True
                        break
                    cursor = vertex
                if blocked:
                    if stats is not None:
                        stats["permutationArc"] += 1
                    continue
                interior = walk[:-1]
                if any(vertex in cycle_vertices or (vertex in on_path and vertex not in removed_set)
                       for vertex in interior):
                    if stats is not None:
                        stats["vertex"] += 1
                    continue
                if len(set(interior)) != len(interior):
                    continue
                kept_classes = covered_classes(walk, classes)
                lost = False
                for cls in only_on_path:
                    if cls in kept_classes:
                        continue
                    if any(index <= left or index >= right for index in positions[cls]):
                        continue
                    lost = True
                    break
                if lost:
                    if stats is not None:
                        stats["class"] += 1
                    continue
                reached = set(kept_classes)
                for cls, indexes in positions.items():
                    if any(index <= left or index >= right for index in indexes):
                        reached.add(cls)
                pending = list(cycle_class_sets)
                progressed = True
                while progressed and pending:
                    progressed = False
                    rest = []
                    for group in pending:
                        if group & reached:
                            reached |= group
                            progressed = True
                        else:
                            rest.append(group)
                    pending = rest
                if pending:
                    if stats is not None:
                        stats["connectivity"] += 1
                    continue
                kept = path_vertices[:left + 1] + walk + path_vertices[right + 1:]
                if len(kept) != len(set(kept)):
                    continue
                if stats is not None:
                    stats["yielded"] += 1
                yield saved, kept


def analyse_word(word, classes, delete_widths, skip_shortcuts=False):
    counts = permutation_counts(word)
    report = {
        "playLength": len(word),
        "permutations": sum(counts.values()),
        "distinctPermutations": len(counts),
        "repeatedPermutations": sum(1 for value in counts.values() if value > 1),
    }
    for width in delete_widths:
        found = None
        for start in range(len(word) - width + 1):
            if deletion_keeps_cover(word, start, width, counts):
                found = start
                break
        report[f"deletionWidth{width}"] = found
    cuts = repeated_state_cuts(word, counts)
    report["stateCut"] = None if not cuts else {"at": cuts[0][0], "drop": cuts[0][1]}
    arcs = supplementary_arcs(word)
    report["supplementaryArcs"] = len(arcs)
    trail, unused = trail_from(arcs, word[:6])
    report["unusedArcs"] = len(unused)
    report["trailStates"] = len(trail)
    if not trail or trail[0] != word[:6] or trail[-1] != word[-6:]:
        report["decomposition"] = "failed"
        return report, None
    path_vertices, loop_lists = split_closed_walks(trail)
    extracted = functional_cycles(unused)
    if extracted is None:
        report["decomposition"] = "leftover is not a cycle packing"
        return report, None
    cycle_lists = loop_lists + extracted
    cycle_words = []
    for vertices in cycle_lists:
        spelling = cyclic_word(vertices)
        if spelling is None:
            report["decomposition"] = "bad cycle"
            return report, None
        cycle_words.append(spelling)
    rebuilt = assemble(path_word(path_vertices), cycle_words)
    report["pathArcs"] = len(path_vertices) - 1
    report["cycles"] = len(cycle_words)
    report["cycleLengths"] = sorted(len(item) for item in cycle_words)
    mask, hubs = profile(path_vertices, classes)
    score = 6 * (mask.bit_count() - 1) - 5 * (len(path_vertices) - 1)
    report["pathClasses"] = mask.bit_count()
    report["pathHubs"] = len(hubs)
    report["pathScore"] = score
    report["rebuiltLength"] = None if rebuilt is None else len(rebuilt)
    report["rebuiltMatchesCover"] = rebuilt is not None and permutation_counts(rebuilt) and len(permutation_counts(rebuilt)) == 5040
    if report["rebuiltMatchesCover"] and not skip_shortcuts:
        # Largest arc savings first. Every yielded shortcut already preserves
        # coverage and connectivity, so a successful Euler tour is a real word.
        stats = {"walks": 0, "permutationArc": 0, "vertex": 0, "class": 0, "connectivity": 0, "yielded": 0}
        ranked = sorted(iter_shortcuts(path_vertices, cycle_lists, classes, stats), reverse=True)
        report["shortcutStats"] = stats
        report["shortcutCandidates"] = len(ranked)
        tested = 0
        for saved, _kept in ranked:
            tested += 1
            candidate = assemble(path_word(_kept), cycle_words)
            if candidate is not None and len(candidate) < len(word) and len(permutation_counts(candidate)) == 5040:
                report["shortcutSaved"] = saved
                report["shortcutLength"] = len(candidate)
                report["shortcutWord"] = candidate
                break
        report["shortcutsTested"] = tested
    report["decomposition"] = "ok"
    return report, path_word(path_vertices) if report["decomposition"] == "ok" else None


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--paths", type=Path, required=True)
    parser.add_argument("--witness", type=Path, required=True)
    parser.add_argument("--delete-widths", type=int, nargs="+", default=(1, 2, 3))
    parser.add_argument("--word-limit", type=int, default=98)
    parser.add_argument("--skip-shortcuts", action="store_true")
    args = parser.parse_args()
    euler = load_euler()
    words = [line.strip() for line in CATALOGUE.read_text().splitlines() if line.strip()]
    words = words[:args.word_limit]
    saved_paths = []
    found = None
    with args.output.open("w", encoding="utf-8") as sink:
        for index, word in enumerate(words, 1):
            report, path = analyse_word(word, euler.classes, args.delete_widths, args.skip_shortcuts)
            report["word"] = index
            if "shortcutWord" in report:
                found = report.pop("shortcutWord")
            sink.write(json.dumps(report) + "\n")
            sink.flush()
            print(json.dumps({key: report[key] for key in (
                "word", "supplementaryArcs", "pathArcs", "pathScore", "cycles",
                "rebuiltLength", "deletionWidth1", "stateCut", "shortcutSaved",
            ) if key in report}), flush=True)
            if path:
                saved_paths.append(path)
            if found is not None:
                break
    args.paths.write_text("\n".join(saved_paths) + "\n", encoding="ascii")
    if found is not None:
        args.witness.write_text(found + "\n", encoding="ascii")
        print(json.dumps({"witness": str(args.witness), "length": len(found)}), flush=True)


if __name__ == "__main__":
    main()
