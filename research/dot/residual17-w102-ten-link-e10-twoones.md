# The even shortfall quota 10 + 1 + 1 is excluded

Scope: retained weight 102, value 35, ten weight-four joins, 42 holes and 127 rows. All eleven chains have even holes. One chain has shortfall ten, exactly two others have shortfall one, and eight have shortfall zero.

The two input builders independently enumerate every ordinary run of at most ten chains whose individual shortfalls are zero or one and whose total shortfall is at most two. They use a catalogue of 18 normalized local templates from the pinned grid. Both occupancy modes produce the same input bytes. A run record retains its end permutation, hole and shortfall prefixes, and occupied circular classes. These are all the data used when attaching the deferred chain.

Reversal puts the deferred chain either last or after s=1,2,3,4,5 chains. At the endpoint, 76,236 remaining-budget choices from 127,236 outer runs are tested. The two modes agree on 6,260,812 fill visits and no completion. For an interior split, select one run on each side, require their total shortfall to be two, and derive the deferred chain's holes and rows from the remaining budgets. The checks include every interval that crosses the deferred chain. Normalize the left run and try all relative labellings of the right. A disjoint pair leaves exactly the classes that the deferred chain would have to occupy. Its entrance must be a weight-four successor of the left exit, and its exit must agree with the right entrance in the three symbols shared across a weight-four join.

For the first three splits the verifier may instead transform the left side for overlap tests. It inverts the relabelling before passing an admissible placement to the filler. The same physical pairings are considered. Both methods agree in small control windows at each split.

The [manifest](defect17-w102-ten-link-e10-twoones-manifest.json) covers every right-run ordinal, through 146,200, 136,468, 92,046, 51,521 and 22,714, respectively. Across 213 contiguous windows the two modes agree on 100,549,728 arithmetic pairs and 110,996,416 disjoint relative placements. None gives a completion. The logical fill-visit count is 9,248,167,122 for each mode. This is not a claim about physical calls: repeating an already resolved negative fill with the same exact boundary permutations (only the required right prefix is needed), occupied-class mask, remaining holes and remaining rows has the same answer and counts. The optional memo uses exactly that key. An uncached replay is also available.

This excludes the single stated quota. The overall 5,901–5,905 range is unchanged.

```sh
node research/dot/verify-residual17-w102-ten-link-two-odd-max4-input.js capD.txt capD_r.txt /tmp/haruhi-grid.txt
c++ -O3 -std=c++20 research/dot/verify-residual17-w102-ten-link-e10-twoones-build.cpp -o /tmp/haruhi-build
c++ -O3 -std=c++20 research/dot/verify-residual17-w102-ten-link-e10-twoones-fill.cpp -o /tmp/haruhi-fill
/tmp/haruhi-build /tmp/haruhi-grid.txt /tmp/haruhi-e10.bin bits 10
node research/dot/verify-residual17-w102-ten-link-e10-twoones-replay.js /tmp/haruhi-e10.bin /tmp/haruhi-fill
```

Use `literal` instead of `bits` to independently regenerate the same input. The builder needs about 1.7 GB of scratch space while writing one input. Append `smoke` to replay the endpoint and the small interior controls, `coverage-only` to check the input digest and manifest partition, or `uncached` to replay all geometry without memoization.
