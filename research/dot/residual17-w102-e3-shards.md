# Even shortfalls 3+2+1 at weight 102

This eliminates the quota `e3+e2+e1` in the [eleven-link case](residual17-w102-parity.md): 126 rows, 36 holes, and twelve chains separated by weight-four links. A chain with (h) holes and (r) rows has shortfall (5+2h-r). The remaining nine chains have shortfall zero. No conclusion about the unrestricted optimum follows from this exclusion alone.

The unique shortfall-three chain partitions the search by its hole count. The checker regenerates the literal catalogue in two ways and derives precisely the nine hole counts below from it. Both exact splices exhaust each shard, with matching depth and pruning counts and no full sequence.

| Holes in the shortfall-three chain | Normalized chains available in shard | Prefixes checked per replay | Position of shortfall-three chain |
|---:|---:|---:|:---|
| 0 | 57 | 351,225 | First six chains |
| 2 | 62 | 412,136 | First six chains |
| 4 | 67 | 416,493 | First six chains |
| 6 | 70 | 887,439 | Unrestricted |
| 8 | 70 | 785,831 | Unrestricted |
| 10 | 70 | 940,773 | Unrestricted |
| 12 | 66 | 857,644 | Unrestricted |
| 14 | 64 | 899,895 | Unrestricted |
| 16 | 59 | 978,638 | Unrestricted |

For the three shards marked **First six chains**, this extra restriction preserves existence. Read the underlying word backwards: every permutation is reversed, every overlap has the same length, and disjoint rotation classes remain disjoint. A row indexed by its entry starts at that entry and ends at its right rotation, so the reversed row starts at the reversal of that right rotation. The order of rows and chains reverses, and the holes, rows, and shortfalls of each chain stay the same. Relabel so the first entry is `0123456` again. This carries the unique shortfall-three chain from position (j) to (13-j); one orientation puts it in positions 1 through 6. The checker also verifies the normalized template involution within each of these three shards.

The interval, endpoint, and exact suffix resource caps apply to full candidates. The prefix counts are not unfiltered prefix bounds. The four open even quotas are `1+1+1+1+1+1`, `2+1+1+1+1`, `2+2+1+1`, and `3+1+1+1`.

```sh
node research/dot/verify-residual17-w102-e3-shards.js capD.txt capD_r.txt
```

An optional last argument such as `h4` selects an individual shard. The command regenerates the [cap overlay](defect17-sequence-cap-overlay.md) from the pinned inputs.
