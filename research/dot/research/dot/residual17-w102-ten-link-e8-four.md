# The even shortfall quota 8 + 4 is excluded

Scope: retained weight 102, value 35, ten weight-four joins, eleven chains, 42 holes and 127 rows. All eleven chains have even holes. One chain has shortfall eight, one has shortfall four and the other nine have zero.

The two occupancy modes independently generate all normalized ordinary runs of length at most ten, using shortfalls zero and four with total at most four. Input bytes agree. Reversal places the deferred shortfall-eight chain last or after one of the first five positions. On the interior, its remaining holes and rows follow from the budgets of the two outer runs. Their total shortfall must be four; every interval crossing the deferred chain must obey its cap. Each disjoint relative placement leaves exactly the class mask the deferred chain must cover. Both weight-four joins have to match three shared symbols.

## Exact role quotient

Use different keys for the two outer positions:

* Left: relabel so its final permutation is `0123456`, and keep the resulting full occupied mask and ordered hole and shortfall histories.
* Right: its entrance is already normalized to `0123456`. Keep the full occupied mask and ordered histories. Its exit can be dropped because it is the endpoint of the whole open path.

The histories determine all arithmetic and crossing-interval checks. The masks determine geometric disjointness and the exact complement. The normalized boundary determines all admissible joins to the missing chain. Thus left aliases differ only by a global relabeling, absorbed by the exhaustive relative-label loop. Right aliases have identical inputs to every remaining test. An accepted configuration with a discarded run transfers to a retained representative. Earlier or later endpoints impose no restrictions. Key equality compares the full data; it is not a hash-only comparison. The independent Python input audit recomputes both role counts per split.

The optional negative-result memo uses the exact occupied mask, physical left end, right required three-symbol prefix, and remaining holes and rows. Only a complete negative fill is saved. Logical visit counts are retained on a cache hit; physical visits can differ. The raw endpoint and every representative interior shard must terminate negatively in both modes. A timed-out or missing shard never closes a range.

## Verified coverage

The [manifest](e8-four-manifest.json) gives identical negative results in both modes. The endpoint uses all 385,104 ordinary runs, with 13,544 budget choices and 959,760 logical fill visits. The five interior right-role bounds are 17,646, 26,330, 29,527, 26,478 and 19,982. The 199 contiguous interior shards cover 10,626,783 arithmetic pairs, 53,558,986,320 logical relative labels, 650,437 disjoint placements and 34,395,962 logical fill visits.

This closes only the stated partition. It is not an exclusion of every largest-eight partition or a global length proof.

## Replay

```sh
node research/dot/verify-residual17-w102-ten-link-two-odd-max4-input.js capD.txt capD_r.txt /tmp/haruhi-grid.txt
c++ -O3 -std=c++20 research/dot/verify-residual17-w102-ten-link-e9-roles-build.cpp -o /tmp/haruhi-build
c++ -O3 -std=c++20 research/dot/verify-residual17-w102-ten-link-e9-roles-fill.cpp -o /tmp/haruhi-fill
/tmp/haruhi-build /tmp/haruhi-grid.txt /tmp/haruhi-e8.bin bits 10 4 4
node research/dot/verify-residual17-w102-ten-link-e8-roles-replay.js four /tmp/haruhi-e8.bin /tmp/haruhi-fill
```

Change `bits` to `literal` to independently regenerate the same input. Append `coverage-only` to verify the pinned input digest and exact manifest partition. Use `smoke` for the independent role counts and one shard per split, or `uncached` to replay all geometry without memoization.
