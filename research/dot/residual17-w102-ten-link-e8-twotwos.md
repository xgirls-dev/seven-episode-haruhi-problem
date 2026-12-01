# The even shortfall quota 8 + 2 + 2 is excluded

Scope: retained weight 102, value 35, ten weight-four joins, eleven chains, 42 holes and 127 rows, with even hole counts throughout. One chain has shortfall eight, two have shortfall two, and eight have shortfall zero. This is not a global length bound.

Defer the shortfall-eight chain. The outer runs use shortfalls zero and two, with total at most four per run, and their combined shortfall must equal four. Two independent occupancy modes generate identical packed run data. Reversal puts the deferred chain at an endpoint or leaves one to five chains on its left.

For an interior split, normalize a left run at its exit and a right run at its entrance. The left equivalence key is the occupied mask after that relabeling plus the full ordered hole and shortfall histories; the right key is the already normalized occupied mask plus those histories. Earlier or later open endpoints impose no additional condition. These exact equivalences preserve all joins to the deferred chain, the disjointness test, and every arithmetic and interval-cap test. All 5,040 relative labels are allowed for each eligible representative pair. The deferred chain must use the exact complement and satisfy both weight-four joins.

The two modes excluded all 1,014,336 raw endpoint runs (38,072 admissible budgets; 1,783,676 logical visits). Their interior results match across 298 shards: 56,423,101 eligible arithmetic pairs, 284,372,429,040 logical labelings, 1,863,715 disjoint placements and 81,257,845 logical fill visits.

| Chains on left | Right representatives | Tested shards |
|---:|---:|---:|
| 1 | 62,752 | 20 |
| 2 | 92,403 | 36 |
| 3 | 97,122 | 61 |
| 4 | 88,063 | 93 |
| 5 | 57,160 | 88 |

The arithmetic bucket expands every run in an exactly equal resource-history class. The class-order permutation just changes the order of the same occupancy intersections. The negative fill memo keeps logical counters and checks the full key. Neither optimum pruning nor representative selection depends on a checksum collision.

## Replay

```sh
node research/dot/verify-residual17-w102-ten-link-two-odd-max4-input.js capD.txt capD_r.txt /tmp/haruhi-grid.txt
c++ -O3 -std=c++20 research/dot/verify-residual17-w102-ten-link-e9-roles-build.cpp -o /tmp/haruhi-build
/tmp/haruhi-build /tmp/haruhi-grid.txt /tmp/haruhi-two-twos.bin bits 10 4 2
c++ -O3 -std=c++20 research/dot/verify-residual17-w102-ten-link-e8-flex-fill.cpp -o /tmp/haruhi-fill
node research/dot/verify-residual17-w102-ten-link-e8-twotwos-replay.js /tmp/haruhi-two-twos.bin /tmp/haruhi-fill
```

Choose `literal` for the builder to independently produce the same bytes. Append `coverage-only` to validate the [manifest](e8-twotwos-certificate.json) and pinned input digest, or `smoke` for independent role counts and selected matched geometry. Full replay is longer. It uses no prebuilt role sidecar.
