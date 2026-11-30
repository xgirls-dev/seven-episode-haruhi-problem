# First five weight-101 shortfall slices

Scope: the sequence stratum with 11 exact weight-four links, 35 holes and 125 rows, hence retained weight 101 and value 35. The [last two slices](residual17-w101-odd-shards.md) finish this sequence stratum. The unrestricted lower-bound target remains open.

Cut at the links into twelve link-free chains. For each chain write its local shortfall as `d = 5 + 2h - r`. The arithmetic cap test gives 53 local shapes. Each shortfall is nonnegative, and every odd-hole chain spends at least two. There are 35 holes and total shortfall five, so the number of odd-hole chains is exactly one.

Label an odd-hole chain with shortfall `d` by `o<d>`, and an even-hole chain by `e<d>`. All chains not listed in the quota are even with shortfall zero. This gives seven cases for the positive-shortfall quota. Five are excluded here:

| Quota | Normalized chains | Prefixes per replay | Prefixes of length ten |
|---|---:|---:|---:|
| o2 + e3 | 93 | 807,076 | 1,216 |
| o3 + e2 | 93 | 1,574,403 | 5,504 |
| o5 | 949 | 597,681 | 960 |
| o2 + e1 + e1 + e1 | 27 | 2,656,248 | 27,656 |
| o4 + e1 | 249 | 1,790,647 | 2,464 |

The [quota method](residual17-w100-quota.md) now tracks parity and shortfall together. Both the relative seam/bit-mask procedure and the all-24 literal-successor procedure with explicit class marks complete, agree on the entire depth vector, and find no prefix of length eleven or twelve. Local catalogues regenerated with and without interval cap pruning agree. These are exclusions of the sequence itself, independent of any remaining attachments.

The final quotas `o2+e2+e1` and `o3+e1+e1` are checked in the [continuation](residual17-w101-odd-shards.md).

```sh
node research/dot/verify-residual17-w101-slack.js capD.txt
```

The same pinned zero-link cap table is used as in the [weight-98/99 verifier](residual17-near-max-kernel.md). An optional last argument selects one verified quota, for example `o2+e3`.

## A tighter cap at weight 95

The absence of depth eleven in the o2+e3 slice already lowers one neighboring cap. A sequence with 10 weight-four links, 35 holes and value 38 would have eleven chains and 123 rows. Pad it *arithmetically* with a zero-hole two-row chain to reach the weight-101 target of twelve chains and 125 rows. This virtual chain has even-hole shortfall three. The original eleven chains have total shortfall two and an odd number of holes. Since the padded arithmetic is admitted by the local shape census, the original eleven must include one odd-hole shortfall-two chain and otherwise shortfall-zero chains. They would occur at depth eleven in o2+e3. That depth is empty.

This is [prefix padding](residual17-prefix-padding.md); the added chain is not assumed to have a physical seam. The pinned 10-link cap at 35 holes already bounds the value by 38, so the new value cap at retained weight 95 with ten links is **37**. This is a cap on that local sequence geometry, not an unrestricted playlist-length bound.
