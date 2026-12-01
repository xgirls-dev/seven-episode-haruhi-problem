# Odd-chain shortfalls (2, 5), even-chain shortfalls (3, 1, 1)

This maximum-five profile is excluded. The proof scope has retained weight 102, value 35, ten weight-four joins, eleven chains, 42 holes and 127 rows. Exactly two chains have odd holes, with shortfalls 2, 5. The even chains have nonzero shortfalls 3, 1, 1 and 6 additional zero shortfalls. This does not exclude an all-even profile or improve the unrestricted length bound.

Defer any odd-hole chain with shortfall five. This type is guaranteed by the profile. Reversal leaves the endpoint and five interior splits. The remaining shortfall and hole-parity multiset is tracked by the builder and verified from the two ordered resource histories at each merge; having the same sum is not enough. The [arithmetic cut](residual17-w102-ten-link-profile-arithmetic-pruning.md) excludes a run only if its remaining typed shortfalls and possible hole counts cannot fill the unused positions. The necessary cut is before the independently implemented bit and literal occupancy traversals, which agree on the complete coarse role files. Both ways then use the boundary-triple quotient, with parity fixed by the ordered hole differences of the kept role.

The [deferred catalogue](residual17-w102-ten-link-catalogue-method.md) covers all 946 normalized odd-hole shortfall-five chains and each of their 24 possible weight-four embeddings before identifying identical occupied masks. The right-run signature rejects only after comparing the exact orbit counts; a hit must still pass every ordered interval cap and an exact relative relabeling. Not finding a signature hit is sufficient, but not necessary, for rejection.

| Chains left | Left roles | Right roles | Embedded mask tests | Disjoint left/deferred | Right signature hits |
|---:|---:|---:|---:|---:|---:|
| 1 | 107 | 344,434 | 1,466,616 | 18,337 | 0 |
| 2 | 4,765 | 1,518,601 | 45,258,360 | 106,447 | 0 |
| 3 | 74,716 | 2,696,443 | 610,574,472 | 310,255 | 0 |
| 4 | 447,234 | 2,326,894 | 2,840,209,680 | 685,747 | 0 |
| 5 | 1,221,408 | 1,221,408 | 6,608,339,520 | 477,643 | 0 |

No interior split or endpoint completes the exact cover. At the endpoint there were 1,966 reduced roles from 25,716 retained outer runs, with 1,838 eligible for the geometric check. The [certificate](two-odd-25-even311-catalogue-certificate.json) records the independent negative endpoint scans, deferred catalogue lookup and pinned role-file digests. This result is tracked in the [two-odd maximum-five index](residual17-w102-ten-link-two-odd-max5-index.md).

## Replay

Run from the repository root with Node.js and a C++20 compiler:

```sh
set -eu
p=research/dot
w=$(mktemp -d)
node "$p/verify-residual17-w102-ten-link-two-odd-max5-table.js" "$p/two-odd-max5-profiles.json"
node "$p/verify-residual17-w102-ten-link-two-odd-five-input.js" capD.txt capD_r.txt "$w/chains.txt"
c++ -O3 -std=c++20 "$p/verify-residual17-w102-ten-link-two-odd-max5-role-build.cpp" -o "$w/build"
c++ -O3 -std=c++20 "$p/verify-residual17-w102-ten-link-two-odd-max5-role-reduce.cpp" -o "$w/reduce"
c++ -O3 -std=c++20 "$p/verify-residual17-w102-ten-link-two-odd-max5-join.cpp" -o "$w/join"
sh "$p/rebuild-residual17-profile-multiplex.sh" "$w/chains.txt" "$w/build" "$w/reduce" "$w/roles" 5 -109
node "$p/verify-residual17-w102-ten-link-catalogue-replay.js" "$p/two-odd-25-even311-catalogue-certificate.json" "$w/roles" "$w/chains.txt" "$w/join"
```

Add `coverage-only` to check pinned artifacts and range coverage without the geometric search. Normal mode reruns the five exact complement joins, both occupancy endpoint scans, both exact endpoint catalogue checks, and positive and negative catalogue fixtures. `shards` replays the original endpoint shards individually instead of summing their counters and testing the consolidated endpoint with both engines.
