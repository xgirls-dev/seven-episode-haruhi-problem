# The even shortfall quota 8 + 3 + 1 is excluded

Scope: retained weight 102, value 35, ten weight-four joins, eleven chains, 42 holes and 127 rows, with even hole counts throughout. One chain has shortfall eight, one has shortfall three, one has shortfall one, and eight have shortfall zero. This is not a global length bound.

Defer the shortfall-eight chain. The outer runs use shortfalls zero, one and three, with at most one of each positive shortfall per run, and their combined shortfall must equal four with one three. Two independent occupancy modes generate identical packed run data. Reversal puts the deferred chain at an endpoint or leaves one to five chains on its left.

For an interior split, normalize a left run at its exit and a right run at its entrance. The left equivalence key is the occupied mask after that relabeling plus the full ordered hole and shortfall histories; the right key is the already normalized occupied mask plus those histories. Earlier or later open endpoints impose no additional condition. These exact equivalences preserve all joins to the deferred chain, the disjointness test, and every arithmetic and interval-cap test. All 5,040 relative labels are allowed for each eligible representative pair. The deferred chain must use the exact complement and satisfy both weight-four joins.

The two modes excluded all 1,400,184 raw endpoint runs (46,348 admissible budgets; 1,962,554 logical visits). Their interior results match across 379 shards: 58,832,720 eligible arithmetic pairs, 296,516,908,800 logical labelings, 2,681,672 disjoint placements and 119,106,885 logical fill visits.

| Chains on left | Right representatives | Tested shards |
|---:|---:|---:|
| 1 | 90,268 | 31 |
| 2 | 123,426 | 62 |
| 3 | 134,295 | 90 |
| 4 | 117,832 | 118 |
| 5 | 77,400 | 78 |

At the split with five chains on each side, compare the outward resource histories lexicographically: total shortfall and holes first, then cumulative shortfall and holes from the deferred boundary outward. Whole-word reversal swaps the compared histories, so it is enough to keep pairs with the left key no larger. Entangled class/frame placements are still all considered, and ties are retained.

The arithmetic bucket expands every run in an exactly equal resource-history class. The class-order permutation just changes the order of the same occupancy intersections. The negative fill memo keeps logical counters and checks the full key. Neither optimum pruning nor representative selection depends on a checksum collision.

## Replay

```sh
node research/dot/verify-residual17-w102-ten-link-two-odd-max4-input.js capD.txt capD_r.txt /tmp/haruhi-grid.txt
c++ -O3 -std=c++20 research/dot/verify-residual17-w102-ten-link-e8-typed-build.cpp -o /tmp/haruhi-build
/tmp/haruhi-build /tmp/haruhi-grid.txt /tmp/haruhi-threeone.bin bits 10 4 -3
c++ -O3 -std=c++20 research/dot/verify-residual17-w102-ten-link-e8-flex-fill.cpp -o /tmp/haruhi-fill
node research/dot/verify-residual17-w102-ten-link-e8-threeone-replay.js /tmp/haruhi-threeone.bin /tmp/haruhi-fill
```

To independently verify the raw input byte-for-byte without keeping a second copy, run the same builder command with `literal` instead of `bits` and set `HARUHI_COMPARE_PACKED=1`. The builder counts records by depth before writing, then emits or compares them in the packed order. Append `coverage-only` to validate the [manifest](e8-threeone-certificate.json) and pinned input digest, or `smoke` for independent role counts and selected matched geometry. Full replay is longer. It uses no prebuilt role sidecar.
