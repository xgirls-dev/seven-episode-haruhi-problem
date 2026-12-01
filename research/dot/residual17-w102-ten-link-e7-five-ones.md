# The even shortfall quota 7 + 1 + 1 + 1 + 1 + 1 is excluded

Scope: retained weight 102, value 35, ten weight-four joins, eleven chains, 42 holes and 127 rows, with even hole counts throughout. One chain has shortfall seven, five have shortfall one, and five have shortfall zero. This is not a global length bound.

Defer the shortfall-seven chain. The outer runs use shortfalls zero and one, with total at most five per run, and their combined shortfall must equal five. Two independent occupancy modes generate identical packed run data. Reversal puts the deferred chain at an endpoint or leaves one to five chains on its left.

For an interior split, normalize a left run at its exit and a right run at its entrance. The left equivalence key is the occupied mask after that relabeling plus the full ordered hole and shortfall histories; the right key is the already normalized occupied mask plus those histories. Earlier or later open endpoints impose no additional condition. These exact equivalences preserve all joins to the deferred chain, the disjointness test, and every arithmetic and interval-cap test. All 5,040 relative labels are allowed for each eligible representative pair. The deferred chain must use the exact complement and satisfy both weight-four joins.

The two modes excluded all 872,412 raw endpoint runs (73,176 admissible budgets; 2,345,712 logical visits). Their interior results match across 223 shards: 178,517,304 eligible arithmetic pairs, 899,727,212,160 logical labelings, 6,746,150 disjoint placements and 184,102,375 logical fill visits.

| Chains on left | Right representatives | Tested shards |
|---:|---:|---:|
| 1 | 73,128 | 32 |
| 2 | 87,552 | 47 |
| 3 | 80,123 | 58 |
| 4 | 52,602 | 53 |
| 5 | 25,685 | 33 |

At the split with five chains on each side, compare the outward resource histories lexicographically: total shortfall and holes first, then cumulative shortfall and holes from the deferred boundary outward. Whole-word reversal swaps the compared histories, so it is enough to keep pairs with the left key no larger. Entangled class/frame placements are still all considered, and ties are retained.

The arithmetic bucket expands every run in an exactly equal resource-history class. The class-order permutation just changes the order of the same occupancy intersections. The negative fill memo keeps logical counters and checks the full key. Neither optimum pruning nor representative selection depends on a checksum collision.

## Replay

```sh
node research/dot/verify-residual17-w102-ten-link-two-odd-max4-input.js capD.txt capD_r.txt /tmp/haruhi-grid.txt
c++ -O3 -std=c++20 research/dot/verify-residual17-w102-ten-link-e7-typed-build.cpp -o /tmp/haruhi-build
/tmp/haruhi-build /tmp/haruhi-grid.txt /tmp/haruhi-five-ones.bin bits 10 5 1
c++ -O3 -std=c++20 research/dot/verify-residual17-w102-ten-link-e8-flex-fill.cpp -o /tmp/haruhi-fill
node research/dot/verify-residual17-w102-ten-link-e7-five-ones-replay.js /tmp/haruhi-five-ones.bin /tmp/haruhi-fill
```

Repeat the builder command with `literal` and `HARUHI_COMPARE_PACKED=1` to independently verify the packed input without writing a second copy. Append `coverage-only` to validate the [manifest](e7-five-ones-certificate.json) and pinned input digest, or `smoke` for independent role counts and selected matched geometry. Full replay is longer. It uses no prebuilt role sidecar.
