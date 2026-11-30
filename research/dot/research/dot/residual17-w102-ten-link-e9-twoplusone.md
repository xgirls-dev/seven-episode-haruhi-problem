# The even shortfall quota 9 + 2 + 1 is excluded

The target is retained weight 102, value 35, ten weight-four joins, 42 holes and 127 rows. All eleven chains have even holes and one chain has shortfall nine. The partitions of the other three shortfall units are (3), (2+1), and (1+1+1). This certificate is for 9 + 2 + 1. The 9 + 3 and 9 + 1 + 1 + 1 partitions have separate certificates.

## Generation and completeness

For each family, build all normalized ordinary runs of at most ten chains and of total shortfall at most three. For (2+1), allow at most one chain of each positive shortfall and shortfalls only from 0, 1, 2. For (1+1+1), allow shortfalls only 0 or 1. An interior pair must have total shortfall exactly three and, in the first family, a shortfall-two chain. Each run record carries its end permutation, the full ordered cumulative hole and shortfall histories (including zero), and a 720-bit occupied-class mask.

Reversing the entire episode word preserves this scope; it puts the deferred chain either last or after (s=1,2,3,4,5) ordinary chains. The endpoint uses the full catalogue of ordinary runs of length ten. At an interior split, the remaining hole and row budgets determine the missing run length and hole count. Check all interval caps across the missing chain. Enumerate all relative relabelings of the two outer runs and test disjointness. The exact complement is the missing chain's required class set. Its entrance must be a weight-four successor of the left exit. Its exit must match the right entrance in the three symbols required at a weight-four join.

## Exact role quotient

Use different keys for the two outer positions:

* Left: relabel so its final permutation is `0123456`, and keep the resulting full occupied mask and ordered hole and shortfall histories.
* Right: its entrance is already normalized to `0123456`. Keep the full occupied mask and ordered histories. Its exit can be dropped because it is the endpoint of the whole open path.

The histories determine all arithmetic and crossing-interval checks. The masks determine geometric disjointness and the exact complement. The normalized boundary determines all admissible joins to the missing chain. Thus left aliases differ only by a global relabeling, absorbed by the exhaustive relative-label loop. Right aliases have identical inputs to every remaining test. An accepted configuration with a discarded run transfers to a retained representative. Earlier or later endpoints impose no restrictions. Key equality compares the full data; it is not a hash-only comparison. The independent Python input audit recomputes both role counts per split.

The optional negative-result memo uses the exact occupied mask, physical left end, right required three-symbol prefix, and remaining holes and rows. Only a complete negative fill is saved. Logical visit counts are retained on a cache hit; physical visits can differ. The raw endpoint and every representative interior shard must terminate negatively in both modes. A timed-out or missing shard never closes a range.

## Verified coverage

The [manifest](e9-twoplusone-manifest.json) matches bit-mask and literal exclusion for every endpoint run and each of the five interior splits. The endpoint uses all 675,520 ordinary runs. There are 197,044 endpoint budget choices and 13,078,528 logical endpoint fill visits. The exact numbers of right-role representatives for the interior splits are 44,550, 64,420, 70,466, 63,428 and 42,902. Across 218 contiguous interior shards, both modes agree on 51,495,485 arithmetic pairs, 259,537,244,400 logical relabeling trials, 11,606,898 disjoint placements and 707,481,759 logical fill visits. None yields a completion.

This completes the three all-even partitions with a largest part of nine, at all positions in the stated scope. It does not change the global 5,901 to 5,905 range.

## Replay

```sh
node research/dot/verify-residual17-w102-ten-link-two-odd-max4-input.js capD.txt capD_r.txt /tmp/haruhi-grid.txt
c++ -O3 -std=c++20 research/dot/verify-residual17-w102-ten-link-e9-roles-build.cpp -o /tmp/haruhi-build
c++ -O3 -std=c++20 research/dot/verify-residual17-w102-ten-link-e9-roles-fill.cpp -o /tmp/haruhi-fill
/tmp/haruhi-build /tmp/haruhi-grid.txt /tmp/haruhi-twoplusone.bin bits 10 3 0
node research/dot/verify-residual17-w102-ten-link-e9-roles-replay.js twoplusone /tmp/haruhi-twoplusone.bin /tmp/haruhi-fill
```

The build's `literal` mode independently generates the same bytes using direct occupancy marks. `coverage-only` verifies the input digest and manifest partition; `smoke` also checks role counts and replays the first shard of each populated range in both modes. `uncached` replays complete geometry without memoization. Full replay is long, and each generated input uses up to roughly 520 MB of disk. A completed certificate here excludes only the stated quotas; it is not a global length proof.
