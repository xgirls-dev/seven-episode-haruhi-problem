# U53 normal search: bounded replay improvements

The path enumeration remains the one established in C1013, with the U53 filtered bank and normalized census already reconciled. The following changes affect only how the same branches are enumerated:

* [Lazy resource options](w7d5-normal53-lazy.patch): retain the original eligible profile groups, construct the original sorted kept-index vector only when its resource state is visited. The additional reachability check is redundant: if the state is not reachable, no qualifying profile can have a reachable complementary state. Both ordered censuses are byte-identical to the earlier ones. Exact replay of the first ten S1/P0 roots matches every ledger depth.
* [Coarse intersections](w7d5-normal53-coarse.patch): combine the existing intersections of 16 literal masks into intersections of up to 256. Skipping a group whose intersection overlaps the normalized used mask cannot remove a disjoint continuation; otherwise the original 16-mask and individual checks are unchanged and run in the same order. An exact replay of S0/P1 roots [0,15) matches the lazy solver's ledger depths.
* [First-target decomposition](w7d5-normal53-split.patch): for a fixed root, partition the first long join into its actual length and destination state. Every path has exactly one such pair. Both patterns have 304 or 52 choices (respectively). Restrict only the first DFS join; all downstream tests are unchanged. Each shard starts with one depth-1 visit; to reconstruct a whole-root row, retain a single depth-1 visit and sum depths 2–6 over all choices. The complete 52-shard control on S1/P1 root 0 sums to (1,1055,1790,84,0,0), matching the original ledger. The [independent shard audit](audit-w7d5-53-shards.py) reconstructs the starting state's actual permutation from the census word, then enumerates all destination permutations and checks exact overlap and intervening bad windows before reconciling log rows. The [list option](w7d5-normal53-split-list.patch) selects a strictly increasing set of shard indices; a replay of 0,7,19,51 matches the control exactly.

The builder now applies these patches in order; ordinary invocation still uses the complete root loop. Example for one root, first-target choices 2 and 3 only:
```sh
FIRST_SPLIT=1 FIRST_FROM=2 FIRST_TO=4 /tmp/u53/normal53 /tmp/u53/bank53.tsv 53 1 0 393 394 > shard-census.txt 2> shards.log
python3 -B continuation/audit-w7d5-53-shards.py 1 0 393 /tmp/u53/census53s1.txt shards.log
```
Individual capped/interrupted shards receive no credit, and an entire root can be excluded only after all its shards have completed with zero terminal depth. These are scoped search optimizations, not a new theorem or change in the unrestricted interval.
