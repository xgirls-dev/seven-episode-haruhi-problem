# Complete raw score 36 exclusion for two low-score short donors

In the pinned [two-short-cycle construction](two-low-short-tight-2429.md), the only way to reach raw score 36 is a score-30 path with donors 3+3 or the unique score-31 path with donors 2+3. The [score-31 case](two-low-short-high-paths.md) is already excluded. This replay covers every one of the 6,415 score-30 normalized paths.

## Tight rank and mandatory classes

There are no hub-only contacts in this combination, by the [direct and relative placement results](two-low-short-hub-overlaps.md). Thus the repeated class count r and number of anchors K obey r+K≥3. The score condition at raw 36 gives D=2−r, with zero unused plays; D≥K−1 forces r+K=3. The remaining ordinary loops must be a tight rank completion, of length 5,904 if one existed.

In particular, any class outside the open path whose seven incident ordinary insertion lines all touch the path in at least two classes must be covered by the donors. Those lines have at least one repeated contact with the path anchor and cannot be used in a tight completion.

For the first three shards the verifier applies all 5,040 relabelings to every donor shape, rejects placements with more than two common path classes, then tries unordered pairs including shape repetition. It counts r exactly and contracts class or repeated-state contacts before checking all mandatory classes. Every retained individual placement is rebuilt as a word and its class map checked directly.

For the last two shards it first chooses one mandatory class of the path, if present. Each donor class can be sent there by exactly seven mappings: match a fixed spelling of that source class to each rotation of the target. Those seven assignments each determine a full label bijection. If no mapped score-three donor placement contains this mandatory class while sharing at most two classes with the path, there is no completion. If the test passes, the same exhaustive scan and pair checks follow; passing does not prove a feasible completion.

## Result

| Normalized path ordinal interval | Paths | Proved impossible by single-class probe | Trial pairs after individual screens | Pairs satisfying overlap and anchor budgets | Pairs covering all mandatory classes |
| --- | ---: | ---: | ---: | ---: | ---: |
| [0, 128) | 128 | 0 | 8,314 | 15 | 0 |
| [128, 1024) | 896 | 0 | 292,081 | 3,870 | 0 |
| [1024, 2304) | 1,280 | 0 | 1,393,806 | 1,184 | 0 |
| [2304, 4096) | 1,792 | 1,791 | 1,891 | 0 | 0 |
| [4096, 6415) | 2,319 | 2,318 | 10 | 0 | 0 |

The single-class probe rejected 4,109 of the last 4,111 paths before full placement enumeration. Its two survivors had no pair with r≤2. The first three shards had 5,069 pairs satisfying overlap and anchor budgets; none covered all required classes. No rank search cap or pair cap was hit and no candidate reached the final ordinary completion search.

Together with the unique score-31 path check this closes raw 36 (all 9,882,015 normalized path/two-shape choices, including their allowed relabelings). The numerical bound for the unrestricted minimum remains unchanged.

```sh
node research/dot/verify-two-low-short-raw36.js 0   # one shard, numbered 0 through 4
node research/dot/verify-two-low-short-raw36.js all # all five shards
```

The checks require the pinned data digests and compare every reported count to the certificate. Earlier shards also report the original raw-35 side check; raw 35 now has a separate complete proof.
