# The remaining weight-100 kernel slices

This closes the weight-100, value-35 sequence stratum with 11 weight-four links (34 holes and 124 rows), not the full cost-137 problem or the unrestricted 5,902 lower bound. The [first three slices](residual17-w100-slack.md) deal with two odd-hole chains, one shortfall-four chain, and four shortfall-one chains. The only remaining possibilities use even holes in every chain and share total shortfall four as follows.

| Positive local shortfalls | Normalized literal chains | Prefixes | Prefixes with ten chains |
|---|---:|---:|---:|
| 3 + 1 | 99 | 901,274 | 4,792 |
| 2 + 2 | 41 | 569,413 | 6,288 |
| 2 + 1 + 1 | 56 | 2,388,199 | 28,028 |

None has a prefix of length eleven; a sequence in the target stratum would need twelve chains. Across the six disjoint slices both replays inspect 5,030,271 prefixes. This is a count of checks including roots and internal prefixes, not distinct full playlists.

The exact quota DP stores the number of remaining chains, remaining holes, and the number of slots left at each positive shortfall. A chain with zero shortfall consumes no quota. Since rows are `5 + 2h - shortfall`, exhausting the hole and shortfall quotas gives the required row total as well. No assumption is made about the order of the chains. Each slice's literal catalogue is regenerated with and without the optional interval bounds. The relative-seam/bit-mask search and the independent all-24-literal-successor search agree on the full depth vectors.

```sh
node research/dot/verify-residual17-w100-slack.js capD.txt
node research/dot/verify-residual17-w100-quota.js capD.txt
```

The quota checker also accepts an optional last argument `3+1`, `2+2`, or `2+1+1`. The whole sequence obstruction is independent of any ordinary complement, because no required kernel sequence reaches twelve chains. See [prefix padding](residual17-prefix-padding.md) for further consequences of the empty prefix levels.
