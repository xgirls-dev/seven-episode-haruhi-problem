# Odd-chain shortfalls (3, 7), even-chain shortfalls (1, 1)

This maximum-six or maximum-seven profile is excluded. The proof scope has retained weight 102, value 35, ten weight-four joins, eleven chains, 42 holes and 127 rows. Exactly two chains have odd holes, with shortfalls 3, 7. The even chains have nonzero shortfalls 1, 1 and 7 additional zero shortfalls. This does not exclude an all-even profile or improve the unrestricted length bound.

Defer any odd-hole chain with shortfall 7. This type is guaranteed by the profile. Reversal leaves the endpoint and five interior splits. The remaining shortfall and hole-parity multiset is tracked by the builder and verified from the two ordered resource histories at each merge; having the same sum is not enough. The [arithmetic cut](residual17-w102-ten-link-profile-arithmetic-pruning.md) excludes a run only if its remaining typed shortfalls and possible hole counts cannot fill the unused positions. The necessary cut is before the independently implemented bit and literal occupancy traversals, which agree on the complete coarse role files. Both ways then use the boundary-triple quotient, with parity fixed by the ordered hole differences of the kept role.

The [deferred catalogue](residual17-w102-ten-link-catalogue-method.md) covers all 8,264 normalized odd-hole shortfall-7 chains and each of their 24 possible weight-four embeddings before identifying identical occupied masks. The right-run signature rejects only after comparing the exact orbit counts; a hit must still pass every ordered interval cap and an exact relative relabeling. Not finding a signature hit is sufficient, but not necessary, for rejection.

| Chains left | Left roles | Right roles | Embedded mask tests | Disjoint left/deferred | Right signature hits |
|---:|---:|---:|---:|---:|---:|
| 1 | 70 | 79,207 | 4,526,328 | 28,567 | 0 |
| 2 | 1,937 | 236,109 | 173,307,864 | 313,174 | 0 |
| 3 | 22,255 | 320,062 | 1,617,387,960 | 641,013 | 0 |
| 4 | 80,302 | 282,614 | 5,305,624,416 | 556,575 | 0 |
| 5 | 177,813 | 177,813 | 12,307,631,976 | 438,648 | 0 |

No interior split or endpoint completes the exact cover. At the endpoint there were 2,414 reduced roles from 46,736 retained outer runs, with 2,407 eligible for the geometric check. The [certificate](two-odd-middle-37-even11-catalogue-certificate.json) records the independent negative endpoint scans, deferred catalogue lookup and pinned role-file digests. This result is tracked in the [two-odd maximum-six and maximum-seven index](residual17-w102-ten-link-two-odd-middle-index.md).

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
sh "$p/rebuild-residual17-profile-multiplex.sh" "$w/chains.txt" "$w/build" "$w/reduce" "$w/roles" 7 -306
node "$p/verify-residual17-w102-ten-link-two-odd-middle-replay.js" "$p/two-odd-middle-37-even11-catalogue-certificate.json" "$w/roles" "$w/chains.txt" "$w/join"
```

Add `coverage-only` to check pinned artifacts and range coverage without the geometric search. Normal mode reruns the five exact complement joins, both occupancy endpoint scans, both exact endpoint catalogue checks, and positive and negative catalogue fixtures. `shards` replays the original endpoint shards individually instead of summing their counters and testing the consolidated endpoint with both engines.
