# Odd shortfalls (2, 5), even shortfalls (2, 2, 1) at W102

This profile is excluded in the fixed open, nonborrowed retained sequence with weight 102, value 35, ten weight-four links, eleven chains, 42 holes, and 127 rows. It has exactly two odd-hole chains of shortfalls 2 and 5, three even-hole chains of shortfalls 2, 2, and 1, and six saturated chains. There is no implication here for borrowed or multi-piece configurations.

Use the [maximum-five table](residual17-w102-ten-link-two-odd-max5-index.md), profile -110, and defer the odd shortfall-five chain. Reversal leaves five interior splits and the endpoint. The builder uses the same typed remaining-hole and interval cuts as [the previous profile](residual17-w102-ten-link-two-odd-25-even311.md). Bitset and literal outer-role generation match byte for byte for all six splits. The exact joins use the catalogue of 946 normalized deferred chains and their 22,704 embeddings.

| Chains left | Left roles | Right roles | Embedded mask tests | Disjoint left/deferred | Signature hits |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | 64 | 517,076 | 887,376 | 11,711 | 0 |
| 2 | 3,262 | 2,160,578 | 46,558,056 | 252,141 | 0 |
| 3 | 74,154 | 4,326,727 | 717,228,192 | 836,884 | 0 |
| 4 | 632,383 | 3,982,624 | 3,648,688,512 | 973,506 | 0 |
| 5 | 2,062,403 | 2,062,403 | 9,859,106,952 | 813,400 | 0 |

At the endpoint, 2,490 reduced roles came from 22,688 retained outer runs. Both occupancy modes agree that no completion exists across the 2,282 eligible roles. They also agree with the catalogue lookup. The [certificate](two-odd-25-even221-catalogue-certificate.json) was replayed in normal mode, checking all five joins, both endpoint modes, and the positive and negative catalogue controls.

This brings the ten-link W102 ledger to 209 of 211 exact profiles excluded. The remaining two have the same odd shortfalls and even shortfalls (2, 1, 1, 1) or (1, 1, 1, 1, 1). The unrestricted range is still 5,901 to 5,905.

## Replay

```sh
set -eu
p=research/dot
w=$(mktemp -d)
node "$p/verify-residual17-w102-ten-link-two-odd-max5-table.js" "$p/two-odd-max5-profiles.json"
node "$p/verify-residual17-w102-ten-link-two-odd-five-input.js" capD.txt capD_r.txt "$w/chains.txt"
c++ -O3 -std=c++20 "$p/verify-residual17-w102-ten-link-two-odd-max5-role-build.cpp" -o "$w/build"
c++ -O3 -std=c++20 "$p/verify-residual17-w102-ten-link-two-odd-max5-role-reduce.cpp" -o "$w/reduce"
c++ -O3 -std=c++20 "$p/verify-residual17-w102-ten-link-two-odd-max5-join.cpp" -o "$w/join"
sh "$p/rebuild-residual17-profile-multiplex.sh" "$w/chains.txt" "$w/build" "$w/reduce" "$w/roles" 5 -110
node "$p/verify-residual17-w102-ten-link-catalogue-replay.js" "$p/two-odd-25-even221-catalogue-certificate.json" "$w/roles" "$w/chains.txt" "$w/join"
```

The combined rebuild requires several gigabytes of scratch space. The recorded run collected one split at a time: for an isolated split s, stop at depth max(s,10-s), collect left roles only at depth s and right roles only at depth 10-s, and emit only file s. The traversal and row format are otherwise identical; no geometry rule was changed.
