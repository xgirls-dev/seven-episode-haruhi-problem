# The all-even shortfall quota 6 + 1 + 1 + 1 + 1 + 1 + 1 is excluded

Scope: retained weight 102, value 35, ten weight-four joins, eleven chains, 42 holes and 127 rows, with every chain's hole count even and total shortfall 12. The eleven chain shortfalls are this partition padded with zeros. This is not a global playlist-length bound.

We defer the unique chain of shortfall 6. Whole-word reversal reduces its positions to an endpoint or an interior split with one through five chains on the left. The proof uses the [exact deferred-catalogue complement method](residual17-w102-ten-link-catalogue-method.md). In particular, the outer runs are enumerated with disjoint occupied circular classes and the exact allowed shortfall budget. They keep their full cumulative hole and shortfall histories. An interior left boundary uses the ordered exit suffix triple; a right boundary uses the ordered entry prefix triple. Minimizing normalized masks under the respective 24 remaining symbol permutations is exact: a replacement left role can relabel the whole completion, and a replacement right role can compose its free relative label with the role equivalence. This also preserves all arithmetic history tests, including the midpoint reversal restriction.

Across the five interior splits, no complement completed the two weight-four seams while filling all 720 classes. The 30-cell orbit index is only a rejection filter; a signature hit would still require every exact equality and ordered resource test.

| Chains left | Left roles | Right roles | Embedded mask checks | Disjoint left/deferred | Right signature hits |
|---:|---:|---:|---:|---:|---:|
| 1 | 18 | 69,442 | 538,008 | 5,671 | 0 |
| 2 | 277 | 81,026 | 10,695,048 | 41,884 | 0 |
| 3 | 2,169 | 70,482 | 87,077,088 | 105,570 | 0 |
| 4 | 8,627 | 45,776 | 318,296,112 | 153,536 | 0 |
| 5 | 22,443 | 22,443 | 846,288,672 | 311,955 | 0 |

The endpoint examined all 45,291 boundary roles from 976,892 literal outer runs. Both original occupancy DFS modes found no completion, and the exact catalogue lookup also found none among 935 eligible endpoint roles. The [certificate](e6-six-ones-catalogue-certificate.json) includes full counts and SHA-256 digests.

## Replay

Start in the repository root, with Node.js and a C++20 compiler. This example uses an empty temporary directory. The outer grid, the deferred-chain catalogue, and all role files are regenerated from the repository inputs.

```sh
set -eu
p=research/dot
w=$(mktemp -d)
node "$p/verify-residual17-w102-ten-link-two-odd-max4-input.js" capD.txt capD_r.txt "$w/outer.txt"
node "$p/verify-residual17-w102-ten-link-catalogue-input.js" capD.txt capD_r.txt "$w/deferred.txt"
c++ -O3 -std=c++20 "$p/verify-residual17-w102-ten-link-catalogue-role-build.cpp" -o "$w/build"
c++ -O3 -std=c++20 "$p/verify-residual17-w102-ten-link-catalogue-role-reduce.cpp" -o "$w/reduce"
c++ -O3 -std=c++20 "$p/verify-residual17-w102-ten-link-catalogue-join.cpp" -o "$w/join"
sh "$p/rebuild-residual17-catalogue-roles.sh" "$w/outer.txt" "$w/build" "$w/reduce" "$w/roles" 6 1
node "$p/verify-residual17-w102-ten-link-catalogue-replay.js" "$p/e6-six-ones-catalogue-certificate.json" "$w/roles" "$w/deferred.txt" "$w/join"
```

The builder repeats the coarse enumeration using literal occupancy and compares the emitted bytes in the same order, without writing a second copy. The reducer uses the boundary-triple equivalence described above. The replay pins the deferred catalogue, hashes of all six reduced files and the exact covers of the split ranges, tests positive and negative catalogue controls, and reruns every listed result. The optional final argument `coverage-only` checks the input digests and certificate structure without running enumeration.
