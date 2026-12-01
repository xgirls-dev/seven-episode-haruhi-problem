# Odd-chain shortfalls (3, 6), even-chain shortfalls (2, 1)

This maximum-six or maximum-seven profile is excluded. The proof scope has retained weight 102, value 35, ten weight-four joins, eleven chains, 42 holes and 127 rows. Exactly two chains have odd holes, with shortfalls 3, 6. The even chains have nonzero shortfalls 2, 1 and 7 additional zero shortfalls. This does not exclude an all-even profile or improve the unrestricted length bound.

Defer any odd-hole chain with shortfall 6. This type is guaranteed by the profile. Reversal leaves the endpoint and five interior splits. The remaining shortfall and hole-parity multiset is tracked by the builder and verified from the two ordered resource histories at each merge; having the same sum is not enough. The [arithmetic cut](residual17-w102-ten-link-profile-arithmetic-pruning.md) excludes a run only if its remaining typed shortfalls and possible hole counts cannot fill the unused positions. The necessary cut is before the independently implemented bit and literal occupancy traversals, which agree on the complete coarse role files. Both ways then use the boundary-triple quotient, with parity fixed by the ordered hole differences of the kept role.

The [deferred catalogue](residual17-w102-ten-link-catalogue-method.md) covers all 2,852 normalized odd-hole shortfall-6 chains and each of their 24 possible weight-four embeddings before identifying identical occupied masks. The right-run signature rejects only after comparing the exact orbit counts; a hit must still pass every ordered interval cap and an exact relative relabeling. Not finding a signature hit is sufficient, but not necessary, for rejection.

| Chains left | Left roles | Right roles | Embedded mask tests | Disjoint left/deferred | Right signature hits |
|---:|---:|---:|---:|---:|---:|
| 1 | 108 | 227,634 | 4,093,656 | 40,008 | 0 |
| 2 | 6,155 | 954,178 | 222,551,184 | 674,754 | 0 |
| 3 | 101,905 | 1,700,255 | 2,320,576,848 | 1,504,490 | 0 |
| 4 | 425,341 | 1,614,779 | 8,111,285,112 | 1,304,902 | 0 |
| 5 | 994,221 | 994,221 | 18,819,697,248 | 861,256 | 0 |

No interior split or endpoint completes the exact cover. At the endpoint there were 3,564 reduced roles from 53,336 retained outer runs, with 3,562 eligible for the geometric check. The [certificate](two-odd-middle-36-even21-catalogue-certificate.json) records the independent negative endpoint scans, deferred catalogue lookup and pinned role-file digests. This result is tracked in the [two-odd maximum-six and maximum-seven index](residual17-w102-ten-link-two-odd-middle-index.md).

## Replay

Run from the repository root with Node.js and a C++20 compiler:

```sh
set -eu
p=research/dot
w=$(mktemp -d)
node "$p/verify-residual17-w102-ten-link-two-odd-middle-input.js" capD.txt capD_r.txt "$w/chains.txt"
c++ -O3 -std=c++20 "$p/verify-residual17-w102-ten-link-two-odd-middle-role-build.cpp" -o "$w/build"
c++ -O3 -std=c++20 "$p/verify-residual17-w102-ten-link-two-odd-middle-role-reduce.cpp" -o "$w/reduce"
c++ -O3 -std=c++20 "$p/verify-residual17-w102-ten-link-two-odd-middle-join.cpp" -o "$w/join"
sh "$p/rebuild-residual17-profile-multiplex.sh" "$w/chains.txt" "$w/build" "$w/reduce" "$w/roles" 6 -320
node "$p/verify-residual17-w102-ten-link-two-odd-middle-replay.js" "$p/two-odd-middle-36-even21-catalogue-certificate.json" "$w/roles" "$w/chains.txt" "$w/join"
```

Add `coverage-only` to check pinned artifacts and range coverage without the geometric search. Normal mode reruns the five exact complement joins, both occupancy endpoint scans, both exact endpoint catalogue checks, and positive and negative catalogue fixtures. `shards` replays the original endpoint shards individually instead of summing their counters and testing the consolidated endpoint with both engines.
