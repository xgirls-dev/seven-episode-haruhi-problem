# Three weight-101 shortfall slices

Scope: the sequence stratum with 11 exact weight-four links, 35 holes and 125 rows, hence retained weight 101 and value 35. The whole weight-101 stratum and the unrestricted lower-bound target remain open.

Cut at the links into twelve link-free chains. For each chain write its local shortfall as `d = 5 + 2h - r`. The arithmetic cap test gives 53 local shapes. Each shortfall is nonnegative, and every odd-hole chain spends at least two. There are 35 holes and total shortfall five, so the number of odd-hole chains is exactly one.

Label an odd-hole chain with shortfall `d` by `o<d>`, and an even-hole chain by `e<d>`. All chains not listed in the quota are even with shortfall zero. This gives seven cases for the positive-shortfall quota. Three are excluded here:

| Quota | Normalized chains | Prefixes per replay | Prefixes of length ten |
|---|---:|---:|---:|
| o2 + e3 | 93 | 807,076 | 1,216 |
| o3 + e2 | 93 | 1,574,403 | 5,504 |
| o5 | 949 | 597,681 | 960 |

The [quota method](residual17-w100-quota.md) now tracks parity and shortfall together. Both the relative seam/bit-mask procedure and the all-24 literal-successor procedure with explicit class marks complete, agree on the entire depth vector, and find no prefix of length eleven or twelve. Local catalogues regenerated with and without interval cap pruning agree. These are exclusions of the sequence itself, independent of any remaining attachments.

The four open quotas are `o2+e2+e1`, `o2+e1+e1+e1`, `o3+e1+e1`, and `o4+e1`. Neither a capped search nor a partial prefix count rules out any of those quotas.

```sh
node research/dot/verify-residual17-w101-slack.js capD.txt
```

The same pinned zero-link cap table is used as in the [weight-98/99 verifier](residual17-near-max-kernel.md). An optional last argument selects one verified quota, for example `o2+e3`.
