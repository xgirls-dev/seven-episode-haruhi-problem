# Even chains of maximum shortfall five

Scope: retained weight 102, value 35, ten weight-four joins, eleven chains, 42 holes and 127 rows. Every chain has even holes, every individual shortfall is at most five, and at least one is five. The total shortfall is 12. This is one geometry check for all 13 partitions with maximum part five, not 13 independent assumptions or a global length claim.

## Exhaustive search

The pinned input generator starts from the cap tables and independently builds the normalized catalogue twice, with and without local interval pruning. The two results agree at 2,307 templates of both parities. Of these, 1,069 have even holes. The generator overlays the certified interval caps for shortfall at most four. The exhaustive geometry requires that the normalized first template be no larger in the resource order (hole count, shortfall) than the last, which loses no solutions by reversal. It checks the exact remaining holes, remaining shortfall, need for a five, interval caps, every weight-four overlap choice, and one-time class coverage. A positive leaf would retain all template and relabeling ordinals.

Most normalized roots are searched directly. Larger roots are divided by the first admissible move; root zero also uses exact first-move aliases. Only one first-move representative, ordinal zero, requires the second-move replay. The [manifest](defect17-w102-ten-link-even-max5-manifest.json) and replay track root and move coverage separately. Both modes must complete a shard with matching statistics, no positive result, and no budget cutoff.

The two modes finish all 1,069 roots. The manifest contains 86 whole-root shards, 56 first-move shards for root one, and 31 for root five. For root zero, 1,936 first moves have 929 exact representatives; 62 first-representative shards and 33 second-representative shards suffice. Under first ordinal zero the 1,402 second moves have 662 representatives. There is no completion.

## Move equivalence

For a fixed root, normalize the current endpoint to `0123456` and retain the full occupied circular-class mask, total holes, total shortfall, parity count, and whether a five has occurred. At depth two the earlier resource history is fixed by the root. At depth three a second-move alias is taken only under a fixed first move, so the entire earlier history is fixed again. Therefore equality also preserves every future crossing-interval check and the resource floor imposed by reversal. The next join only uses the normalized endpoint. The pairwise prefilter can remove an overlapping next template, but this overlap is already excluded by the full occupied mask. It does not require the last template to agree between aliases. The exact key is compared as an integer array, not a hash. Relabel any future continuation at the endpoint to transfer it to another representative.

## Replay

```sh
node research/dot/verify-residual17-w102-ten-link-even-max5-input.js capD.txt capD_r.txt /tmp/haruhi-max5-grid.txt
c++ -O3 -std=c++20 research/dot/verify-residual17-w102-ten-link-even-max5.cpp -o /tmp/haruhi-max5
node research/dot/verify-residual17-w102-ten-link-even-max5-replay.js /tmp/haruhi-max5-grid.txt /tmp/haruhi-max5
```

The replay builds and removes its own pose cache, requiring about 520 MB of temporary space, and compares literal occupancy against packed class masks. Use `coverage-only` to validate the grid digest and manifest, or `smoke` to check aliases and one shard of each kind. Full replay is long.
