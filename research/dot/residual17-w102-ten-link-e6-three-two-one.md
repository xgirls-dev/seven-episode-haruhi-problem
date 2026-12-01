# The all-even shortfall quota 6 + 3 + 2 + 1 is excluded

Scope: retained weight 102, value 35, ten weight-four joins, eleven chains, 42 holes and 127 rows, with every chain's hole count even and total shortfall 12. The eleven chain shortfalls are this partition padded with zeros. This is not a global playlist-length bound.

We defer the unique chain of shortfall 6. Whole-word reversal reduces its positions to an endpoint or an interior split with one through five chains on the left. The proof uses the [exact deferred-catalogue complement method](residual17-w102-ten-link-catalogue-method.md). In particular, the outer runs are enumerated with disjoint occupied circular classes and the exact allowed shortfall budget. They keep their full cumulative hole and shortfall histories. An interior left boundary uses the ordered exit suffix triple; a right boundary uses the ordered entry prefix triple. Minimizing normalized masks under the respective 24 remaining symbol permutations is exact: a replacement left role can relabel the whole completion, and a replacement right role can compose its free relative label with the role equivalence. This also preserves all arithmetic history tests, including the midpoint reversal restriction.

Across the five interior splits, no complement completed the two weight-four seams while filling all 720 classes. The 30-cell orbit index is only a rejection filter; a signature hit would still require every exact equality and ordered resource test.

| Chains left | Left roles | Right roles | Embedded mask checks | Disjoint left/deferred | Right signature hits |
|---:|---:|---:|---:|---:|---:|
| 1 | 137 | 345,588 | 4,724,064 | 38,184 | 0 |
| 2 | 8,723 | 1,330,962 | 281,149,728 | 853,647 | 0 |
| 3 | 146,143 | 2,382,218 | 2,760,960,144 | 1,709,930 | 0 |
| 4 | 594,469 | 2,195,617 | 8,827,451,976 | 1,516,166 | 0 |
| 5 | 1,358,974 | 1,358,974 | 19,641,101,400 | 1,387,873 | 0 |

The role build uses a [necessary arithmetic test](residual17-w102-ten-link-profile-arithmetic-pruning.md) on remaining shortfall multiplicities and possible hole counts before the geometric checks.

The endpoint examined all 5,876 boundary roles from 84,024 literal outer runs. Both original occupancy DFS modes found no completion, and the exact catalogue lookup also found none among 5,824 eligible endpoint roles. The [certificate](e6-three-two-one-catalogue-certificate.json) includes full counts and SHA-256 digests.

## Replay

Start in the repository root, with Node.js and a C++20 compiler. This example uses an empty temporary directory. The outer grid, the deferred-chain catalogue, and all role files are regenerated from the repository inputs.

```sh
set -eu
p=research/dot
w=$(mktemp -d)
node "$p/verify-residual17-w102-ten-link-two-odd-max4-input.js" capD.txt capD_r.txt "$w/outer.txt"
node "$p/verify-residual17-w102-ten-link-catalogue-input.js" capD.txt capD_r.txt "$w/deferred.txt"
c++ -O3 -std=c++20 "$p/verify-residual17-w102-ten-link-profile-role-build-bounded.cpp" -o "$w/build"
c++ -O3 -std=c++20 "$p/verify-residual17-w102-ten-link-profile-role-reduce.cpp" -o "$w/reduce"
c++ -O3 -std=c++20 "$p/verify-residual17-w102-ten-link-profile-join.cpp" -o "$w/join"
sh "$p/rebuild-residual17-profile-bounded.sh" "$w/outer.txt" "$w/build" "$w/reduce" "$w/roles" 6 -12
node "$p/verify-residual17-w102-ten-link-catalogue-replay.js" "$p/e6-three-two-one-catalogue-certificate.json" "$w/roles" "$w/deferred.txt" "$w/join"
```

The builder repeats the coarse enumeration using literal occupancy and compares the emitted bytes in the same order, without writing a second copy. The reducer uses the boundary-triple equivalence described above. The replay pins the deferred catalogue, hashes of all six reduced files and the exact covers of the split ranges, tests positive and negative catalogue controls, and reruns every listed result. The optional final argument `coverage-only` checks the input digests and certificate structure without running enumeration.
