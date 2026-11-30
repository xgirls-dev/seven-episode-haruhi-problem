# Six even-only ten-link quotas with shortfalls at most two

Scope: retained weight 102, value 35, ten weight-four links, 42 holes and 127 rows. All eleven chains have an even number of holes, and every chain's shortfall is 0, 1, or 2. The shortfalls sum to twelve. If x chains have shortfall two, the numbers with shortfalls one and zero must be 12 − 2x and x − 1, respectively. Thus x = 1 through 6 gives six distinct multisets. The same traversal covers all six without a separate search for each.

Generate the 56 normalized chain templates for these local shapes from the pinned cap table. The two catalogue generators agree on the full sequences, exits, and grouping. An exact weight-four join determines the next entry's initial three symbols. Permute the remaining symbols, reject relative placements that collide with the immediately preceding chain, and then relabel the surviving placement into the current absolute frame. Test its classes against the entire prefix's footprint.

Reversal preserves each chain's holes and shortfall. It permits the first chain's shape, ordered by (holes, shortfall), to be no larger than the last. For each starting shape, a suffix table checks arithmetic feasibility with this last-shape restriction. The table also uses the available caps on the still-unplaced suffix. During the geometric traversal, every interval ending at the newly placed chain is checked against its row cap. These are necessary conditions; they never add candidates.

The replay fixes entry 0123456 and exhausts every possible initial template. It compares bit-mask membership with separately maintained literal class marks. Both modes agree on the number of visits at every depth for all 56 roots, for a total of 143,451,529 visits per mode. No full sequence exists in these six quotas.

```sh
node research/dot/verify-residual17-w102-ten-link-even-small-input.js capD.txt capD_r.txt /tmp/haruhi-even-small.txt
c++ -O3 -std=c++20 research/dot/verify-residual17-w102-ten-link-even-small.cpp -o /tmp/haruhi-even-small
node research/dot/verify-residual17-w102-ten-link-even-small-replay.js /tmp/haruhi-even-small.txt /tmp/haruhi-even-small
```

Append a root number from 0 to 55 to the replay to audit one shard. This is a scoped exclusion; the unrestricted range remains 5,901–5,905.
