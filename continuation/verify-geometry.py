"""Verify a playlist and the geometry of the short positive-score cycles."""

from collections import Counter, defaultdict
from itertools import combinations, permutations
from pathlib import Path
import argparse
import json


ALPHABET = "1234567"
ROOT = Path(__file__).resolve().parents[1]
CATALOGUE = ROOT / "research/sol/delivery/catalogue.txt"
RING_76 = "1234516234156234165234162534126534125634125364123564123654123645123465123456"


def require(condition, message):
    if not condition:
        raise ValueError(message)


def cyclic_key(word):
    begin = word.index(min(word))
    return word[begin:] + word[:begin]


def rotation_class(state):
    if len(set(state)) < 6:
        return None
    return cyclic_key(state + next(letter for letter in ALPHABET if letter not in state))


def check_positive_cycles(logs):
    read_periods = {}
    for log in logs:
        for line in Path(log).read_text(encoding="utf-8-sig").splitlines():
            row = json.loads(line)
            require(row["minScore"] == 1 and row["onlyRun"] is None and not row.get("relay"),
                    "Unexpected audit parameters")
            require(row["period"] not in read_periods, "Duplicate period")
            read_periods[row["period"]] = row["cycles"]
    require(set(read_periods) >= set(range(7, 81)), "Missing periods through 80")
    all_classes = {"1" + "".join(tail) for tail in permutations("234567")}
    fibres = defaultdict(set)
    for cls in all_classes:
        for indices in combinations(range(7), 5):
            fibres[cyclic_key("".join(cls[i] for i in indices))].add(cls)
    require(len(fibres) == 504 and all(len(group) == 30 for group in fibres.values()), "Wrong fibres")

    positives = Counter()
    for period, cycles in sorted(read_periods.items()):
        for word, score in cycles.items():
            repeated_word = word * 2
            states = {repeated_word[i:i + 6] for i in range(period)}
            require(len(word) == len(states) == period, "Cycle is not simple")
            classes = {cls for state in states if (cls := rotation_class(state)) is not None}
            require(6 * len(classes) - 5 * period == score and score > 0, "Wrong cycle score")
            if period > 80:
                continue
            positives[period] += 1
            require(score <= 5, "Short cycle exceeds five points")
            for state in states:
                if rotation_class(state) is not None:
                    continue
                require(state[0] == state[-1] and len(set(state[:5])) == 5, "Invalid core")
                core = cyclic_key(state[:5])
                if period <= 75:
                    require(fibres[core] <= classes, "Cycle does not contain the full fibre")
                else:
                    require(score == 4 and len(fibres[core] & classes) == 20,
                            "Period-76 contact has insufficient fibre overlap")
                escape_distances = []
                for forward in (True, False):
                    frontier = {state}
                    distance = 3
                    for step in (1, 2):
                        frontier = {
                            vertex[1:] + letter if forward else letter + vertex[:-1]
                            for vertex in frontier for letter in ALPHABET
                        }
                        if any(
                            (cls := rotation_class(vertex)) is not None and cls not in classes
                            for vertex in frontier
                        ):
                            distance = step
                            break
                        if period <= 75:
                            require(all(
                                (cls := rotation_class(vertex)) is None or cls in fibres[core]
                                for vertex in frontier
                            ), "A nearby state reaches a class outside the fibre")
                    escape_distances.append(distance)
                if period <= 75:
                    require(escape_distances == [3, 3], "Short cycle permits an early escape")
                else:
                    require(sum(escape_distances) >= 4, "Period-76 cycle permits an early escape")
    require(positives == Counter({35: 1, 64: 2, 76: 1}), f"Unexpected short cycles {positives}")
    require(set(read_periods[76]) == {RING_76}, "Unexpected period-76 spelling")
    print(f"Verified explicit cycle scores at {len(read_periods)} periods and short-cycle geometry")


def check_relay_log(path):
    rows = [json.loads(line) for line in Path(path).read_text(encoding="utf-8-sig").splitlines()]
    require([row["period"] for row in rows] == list(range(7, 96)), "Incomplete relay log")
    for row in rows:
        require(row["relay"] == RING_76 and row["minScore"] == -8, "Unexpected relay parameters")
        require(row["raw"] == 0 and not row["cycles"], "Unexpected relay result")
    print("Verified relay log completeness and absence of hits at every period from 7 through 95")


def check_record():
    word = CATALOGUE.read_text().splitlines()[0]
    required = Counter({"".join(letters): 1 for letters in permutations(ALPHABET)})
    window_counts = Counter(word[i:i + 7] for i in range(len(word) - 6))
    require(len(word) == 5905 and required <= window_counts, "Invalid record witness")
    optional = window_counts - required
    edges = defaultdict(Counter)
    for arc, count in optional.items():
        edges[arc[:6]][arc[1:]] += count

    first, last = word[:6], word[-6:]
    predecessor = {first: None}
    queue = [first]
    for source in queue:
        for target in edges[source]:
            if target not in predecessor:
                predecessor[target] = source
                queue.append(target)
    require(last in predecessor, "No open path")
    route = [last]
    while route[-1] != first:
        source = predecessor[route[-1]]
        edges[source][route[-1]] -= 1
        route.append(source)

    periods = Counter()
    while True:
        start = next((source for source in edges if any(edges[source].values())), None)
        if start is None:
            break
        visited = {start: 0}
        trail = [start]
        while True:
            target = next(target for target, count in edges[trail[-1]].items() if count)
            trail.append(target)
            if target in visited:
                closed = trail[visited[target]:]
                for source, destination in zip(closed, closed[1:]):
                    edges[source][destination] -= 1
                periods[len(closed) - 1] += 1
                break
            visited[target] = len(trail) - 1
    require(sum(period * count for period, count in periods.items()) + len(route) - 1 == 859,
            "Wrong supplementary length")
    require(periods == Counter({6: 66}), f"Unexpected record decomposition {periods}")
    print(f"Verified 5905 plays, 5040 orders, {len(route) - 1} path arcs, and 66 period-six cycles")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("logs", nargs="+")
    parser.add_argument("--relay-log")
    args = parser.parse_args()
    check_record()
    check_positive_cycles(args.logs)
    if args.relay_log:
        check_relay_log(args.relay_log)
