# Exact shortfalls tighten 189 row caps

This certificate tightens ordinary-kernel caps in the defect-17 complement screen. It does not assume the kernel is the only component, nor does it fix the number of odd-hole chains or require any component to attain a cap.

Write an ordinary kernel as n zero-link chains connected by n−1 weight-four joins. With h holes and r rows in total, its weight is W=h+6(n−1) and its shortfall is δ=5n+2h−r. Each chain contributes d=5+2hᵢ−rᵢ to this shortfall. The pinned zero-link bound D₀(hᵢ) is at most 5+2hᵢ for hᵢ≤63. For hᵢ≥64 the class count 6rᵢ−hᵢ≤720 itself gives d>2. Therefore each contribution is nonnegative and an ordinary kernel with δ≤2 cannot contain a chain with d>2. For 43≤hᵢ≤63 the pinned bound is strictly below 3+2hᵢ; for smaller odd hᵢ it is strictly below 4+2hᵢ. The checker tests these table inequalities. The resulting catalogue has 65 normalized templates. Its two generations, with and without local interval-cap pruning, agree in full.

Fix the first entry at 0123456. From each chain exit, a weight-four join fixes the next entry's first three symbols; the other four can be placed in 24 orders. The literal traversal enumerates those entries in the absolute frame and tests class occupancy with literal marks. The mask traversal caches relative compatible joins and composes relabelings into the current frame, testing against the prefix mask. Both record every nonempty prefix with W≤102 and δ within the chosen budget. No cap on a multi-chain interval or assumption about parity counts is imposed during this traversal. Weight and shortfall are monotone, so pruning outside these budgets is safe.

The two modes agree on every histogram entry. With budget 1 they visit 164,034 nodes and fill 170 bins; with budget 2 they visit 1,308,082 nodes and fill 385 bins. Node counts include the empty root, which is not in a bin. Each bin is keyed by (number of chains, holes, shortfall).

For an old row cap P[s][h] with s joins, start with R=min(P[s][h],5(s+1)+2h). Lower R by one as long as its shortfall is at most two and the corresponding histogram bin is absent. Stopping below that range does not assert attainability. There are 189 strict improvements, all at s≥4. For example P[10][38] falls from 130 to 128 rows, corresponding to a value drop from 42 to 40. Because all existing typed packing rules use s≤3 and the directed repairs are zero-link, the new overlay leaves their cap identities intact.

| Screen | Before | After | Difference |
|---|---:|---:|---:|
| Scalar only | 1,108,886 | 1,105,349 | 3,537 |
| With existing mixed packing rules | 1,003,893 | 1,000,377 | 3,516 |

These are two alternative comparisons, not additive. The mixed screen loses 3,187 profiles at weight 91 or higher. It counts relaxed profiles, not complete playlists. The overall range remains 5,901–5,905.

```sh
c++ -O3 -std=c++20 research/dot/verify-defect17-exact-shortfall.cpp -o /tmp/haruhi-shortfall
node research/dot/verify-defect17-exact-shortfall.js capD.txt capD_r.txt /tmp/haruhi-shortfall /tmp/haruhi-shortfall.txt
```

Append `geometry-only` to replay the histograms and the 189 cap drops without the census. The full replay regenerates the one-, two-, and three-link packing data and uses the prior verified [mixed triples](defect17-mixed-triple-packing.md) and [expanded capped supports](defect17-capped-support-expanded.md).
