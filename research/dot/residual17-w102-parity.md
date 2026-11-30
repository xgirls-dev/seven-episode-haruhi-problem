# The odd-hole branch and one more even quota at weight 102

Scope: eleven weight-four links, 36 holes, 126 rows (weight 102, value 35). Eleven of sixteen quotas are now excluded, including **every quota with odd-hole chains**. Five even-only quotas and the unrestricted bound remain open.

The [earlier replays](residual17-w102-slack.md) and [cap-based checks](residual17-w102-cap-splice.md) rule out four of the five quotas with two odd-hole chains. The last one, `o2+o2+e1+e1`, has 27 normalized local chains. Both exact splices check 707,133 prefixes with identical depth vectors and no full sequence. Because an odd-hole chain costs at least two shortfall units, the even total of 36 holes and budget of six allow only zero or two odd-hole chains. Thus no surviving sequence in this stratum can use any odd-hole chain.

## Even shortfalls 4+1+1

The unsharded pilot reached a search cap. A complete candidate has exactly one shortfall-four chain, so partition by its hole count. The local cap and literal catalogue allow exactly the nine displayed counts, and the checker checks complete coverage.

| Holes of the shortfall-four chain | Normalized chains available in shard | Prefix checks per replay |
|---:|---:|---:|
| 0 | 19 | 85,879 |
| 2 | 26 | 260,219 |
| 4 | 39 | 318,754 |
| 6 | 59 | 504,618 |
| 8 | 64 | 359,658 |
| 10 | 62 | 345,796 |
| 12 | 46 | 300,508 |
| 14 | 39 | 314,582 |
| 16 | 31 | 344,998 |

In every shard the relative bit-mask and explicit-class stencils agree at every depth, with no full sequence. These are **full-target** searches: the interval caps, both endpoint caps and the exact suffix resource cap are enabled. Their prefix counts are not an unfiltered prefix certificate. The five remaining even shortfall partitions are `1+1+1+1+1+1`, `2+1+1+1+1`, `2+2+1+1`, `3+1+1+1`, and `3+2+1`.

```sh
node research/dot/verify-residual17-w102-parity.js capD.txt capD_r.txt
```

The command rebuilds the [cap overlay](defect17-sequence-cap-overlay.md) from the pinned tables. An optional final argument selects an individual check; for example `e4+e1+e1/h16`.

Update: [the even 3+2+1, 3+1+1+1, and 2+1+1+1+1 quotas are now excluded](residual17-w102-e3-shards.md), leaving two of the sixteen quotas.

The [all-ones quota is also excluded](residual17-w102-final-quotas.md), and that replay also excludes `2+2+1+1`. All sixteen quotas are now closed for this branch.
