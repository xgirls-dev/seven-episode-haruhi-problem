# The o3 + e3 four-odd quota at weight 102

Scope: value 35, ten weight-four links, 42 holes and 127 rows. This excludes `o3+o2+o2+o2+e3` in the usual shortfall notation. The six remaining chains have zero shortfall and even hole counts. This is the eighth excluded four-odd allocation of twenty; the overall 5,901–5,905 range is unchanged.

The unique odd shortfall-three chain is the anchor. The excluded repertoire is split by its exact hole count. The verified caps and literal catalogues give the six values below. A hypothetical sequence or its reversal has the anchor among the first six chains. Normalize the anchor's entry and grow the sequence in both directions using exact weight-four joins. Both [central splices](residual17-w102-ten-link-o6.md) checked each root, applying the same interval, ownership and resource constraints. Neither mode found a full sequence.

| Anchor holes | Normalized templates | Template-position roots | Visited states per mode |
|--:|--:|--:|--:|
| 1 | 2 | 12 | 1,409,949 |
| 3 | 6 | 36 | 1,781,508 |
| 5 | 12 | 72 | 2,965,048 |
| 7 | 14 | 84 | 1,490,414 |
| 9 | 12 | 72 | 1,321,693 |
| 11 | 6 | 36 | 138,301 |

The independent representations agree on all depth and root counts: 312 roots and 9,106,913 visits per mode. This is the first of the three allocations whose odd shortfalls are 3+2+2+2. The other two even allocations, `2+1` and `1+1+1`, remain open.

```sh
node research/dot/verify-residual17-w102-ten-link-four-odd.js capD.txt capD_r.txt o3-e3
```

An optional last argument such as `11/1` selects one hole-count shard.
