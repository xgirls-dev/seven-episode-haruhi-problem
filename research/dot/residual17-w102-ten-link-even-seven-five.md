# The even shortfall quota 7 + 5 is excluded

Scope: retained weight 102, value 35, ten weight-four joins, eleven chains, 42 holes and 127 rows, with every chain even in holes. The only positive shortfalls are seven and five. This is not a global length claim.

Reverse the episode word if needed so the first chain has key (holes, shortfall) no larger than the last. A zero-shortfall chain has at most four holes. A first key above (4, 0) therefore forces both ends to be marked, and the [endpoint certificate](residual17-w102-ten-link-even-seven-five-endpoints.md) rules out that region.

The checked catalogue has exactly nineteen possible normalized roots at or below (4, 0). The low-root verifier traverses every disjoint weight-four join, respecting the exact remaining multiset of positive shortfalls, row caps for all crossing intervals, and the endpoint order. When one chain remains, its mask is exactly the complement of the occupied mask. It checks that complement in each of the 24 admissible entry labelings against the complete local catalogue at the required shape. The discarded final exit is unrestricted.

Root zero has 15,482 admissible first moves. Two moves are equivalent when their occupied class masks agree after normalizing the last permutation, and their entire ordered hole and shortfall histories agree. This equality preserves both future overlap tests and every interval cap. Every continuation from the discarded representative transfers through the corresponding symbol relabeling. All 6,315 representatives are covered. The [manifest](defect17-w102-ten-link-even-seven-five-low-roots.json) includes the exact alias map, matched low-root shards and the remaining contiguous representative slices. The optional incidence filter removes only templates containing an already occupied class. The memo stores only completed negative continuations with exact keys. Both modes must agree without cutoff.

## Replay

Generate the same grid used by the endpoint certificate:

```sh
node research/dot/verify-residual17-w102-ten-link-even-seven-five-input.js capD.txt capD_r.txt /tmp/haruhi-seven-five.txt
c++ -O3 -std=c++20 research/dot/verify-residual17-w102-ten-link-even-seven-five-low-roots.cpp -o /tmp/haruhi-low-roots
node research/dot/verify-residual17-w102-ten-link-even-seven-five-low-roots.js /tmp/haruhi-seven-five.txt /tmp/haruhi-low-roots
```

Use `coverage-only` to audit the manifest's range and alias-class bookkeeping. The full replay checks both ownership modes and regenerates the alias map rather than trusting the supplied partition.
