# Weight-102 even quotas with a distinguished chain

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

The interval, endpoint, and exact suffix resource caps apply to full candidates. The prefix counts are not unfiltered prefix bounds. After the 3+2+1 exclusion, the four remaining even quotas are `1+1+1+1+1+1`, `2+1+1+1+1`, `2+2+1+1`, and `3+1+1+1`.

```sh
node research/dot/verify-residual17-w102-e3-shards.js capD.txt capD_r.txt
```

An optional last argument such as `h4` selects an individual shard. The command regenerates the [cap overlay](defect17-sequence-cap-overlay.md) from the pinned inputs.

## Even shortfalls 3+1+1+1

The same nine-way partition also eliminates this quota, with the unique shortfall-three chain restricted to the first six positions in each shard by reversal. Eight other chains have shortfall zero. Both exact splices visited the same prefixes and found no full sequence.

| Holes in the shortfall-three chain | Normalized chains available | Prefixes checked per replay |
|---:|---:|---:|
| 0 | 19 | 447,849 |
| 2 | 24 | 513,407 |
| 4 | 29 | 518,997 |
| 6 | 32 | 505,492 |
| 8 | 32 | 202,790 |
| 10 | 32 | 160,483 |
| 12 | 28 | 73,706 |
| 14 | 26 | 66,096 |
| 16 | 21 | 59,757 |

Use `ones/h16` (or another even hole count from 0 to 16) as the optional final checker argument to replay one of these checks. After this exclusion, three of sixteen quotas remain: `1+1+1+1+1+1`, `2+1+1+1+1`, and `2+2+1+1`. The unrestricted bounds are unchanged.

## Even shortfalls 2+1+1+1+1

A third application distinguishes the unique shortfall-two chain. Its literal catalogue has exactly eight even hole counts between 0 and 14. Reversal again permits restricting the distinguished chain to the first six positions. Both exact searches exhaust each shard and agree on all counters, with no full sequence.

| Holes in the shortfall-two chain | Normalized chains available | Prefixes checked per replay |
|---:|---:|---:|
| 0 | 19 | 1,037,310 |
| 2 | 21 | 1,085,683 |
| 4 | 23 | 797,777 |
| 6 | 25 | 260,040 |
| 8 | 25 | 326,685 |
| 10 | 25 | 81,893 |
| 12 | 23 | 74,236 |
| 14 | 21 | 73,277 |

The optional checker argument for a shard in this family is `two-ones/h14` or another supported hole count. Two of the sixteen quotas remain: `1+1+1+1+1+1` and `2+2+1+1`. This is still a restricted branch result.
