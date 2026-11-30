# The ordinary-kernel shortfall caps through budget four

This extends the [budget-two histogram proof](defect17-exact-shortfall.md), preserving its typed packing caps. It enumerates all normalized ordinary kernels with weight at most 102 in two more shortfall budgets, with no assumption on other components or on how many chains have odd holes.

A zero-link chain with h holes and r rows uses 6r−h classes, so at most 720. Its shortfall is 5+2h−r. The pinned zero-link bound gives nonnegative shortfall for h≤64; the class limit gives it for larger h. If shortfall is at most four, the class limit and r≥1+2h imply h≤64. The checker verifies that the pinned bound rules out h=43 through 64 in this budget, and that odd h≤42 requires shortfall at least two. Two local catalogue generations, with and without interval pruning, agree on every entry and exit and the occupied classes.

At a join, the overlap fixes the next chain's first three symbols. Both traversals cover every possible order of the remaining four symbols. One packs normalized bit masks and composes relative placements; the other computes the 24 absolute successor entries and uses literal class marks. An arithmetic filter in the literal iteration selects only templates within the remaining holes and shortfall budgets. Each new histogram contains the entire preceding histogram as its lower-shortfall subset.

| Budget | Templates | Visits per mode | Histogram bins | Cap improvements vs. pre-histogram baseline |
|---|---:|---:|---:|---:|
| 2 | 65 | 1,308,082 | 385 | 189 |
| 3 | 198 | 8,498,820 | 664 | 233 |
| 4 | 652 | 48,959,145 | 1,001 | 267 |

The visit totals include one empty root. For each cap, skip row counts with an absent histogram bin until the first present bin or the end of the budget. Every cap changed relative to the earlier published table has at least four joins. Thus none of the typed packing rules (which use at most three joins) or the zero-link directed repairs changes identity.

| Applied budget | Mixed profiles | Mixed profiles at W≥91 |
|---|---:|---:|
| 2 (previously published) | 1,000,377 | 887,948 |
| 3 | 998,203 | 885,999 |
| 4 | 996,429 | 884,455 |

Thus the budget-four screen removes 3,948 additional relaxed profiles from the previous budget-two result. This does not exclude a complete playlist length. The overall range remains 5,901–5,905.

```sh
c++ -O3 -std=c++20 research/dot/verify-defect17-shortfall-budget34.cpp -o /tmp/haruhi-cap34
node research/dot/verify-defect17-shortfall-budget34.js capD.txt capD_r.txt /tmp/haruhi-cap34 /tmp/haruhi-cap34-input
```

Append `geometry-only` to omit the final complement census. Each mode's complete histogram, not only its hash, is checked against the manifest.
