# The four-odd quota at W92 and W98

This excludes an open nonborrowed retained sequence at H=38 and V=35 having four odd-hole shortfall-two chains and all other chains saturated. The shorter target is W92 with nine links, ten chains and 118 rows; the longer is W98 with ten links, eleven chains and 123 rows. This W98 target is different from the eleven-link H32 case.

## Target-specific pruning

The total shortfall is eight, because a chain with h holes and r rows spends 5+2h−r. The number of odd-hole chains is even, and each odd chain costs at least two. Exactly four therefore forces the quota tested here.

The [preceding coverage proof](residual17-w91-w97-complete.md) excludes V=35 at W91 and all V≥35 at W97. Hence a deletable five-block row is impossible in either new target: the [five-block bypass](residual17-five-block-bypass.md) lowers H by one while keeping V and the link count. This does not exclude single-row chains of length five.

Deleting an outer row with x holes at a multirow endpoint leaves H'=38−x and V'=34+x. At nine links the pinned and proved exclusions allow x in {0,2,3,4}. At ten links they allow only x=0, using the W96 and W97 caps for x=2 and x=1. The scanner checks these masks separately. It uses the same known exact-value and upper-cap distinctions for any actual suffix and contiguous segment deletion. In particular it does not replace the W90 or W91 exact V35 exclusions with upper caps.

## Exact replay

Of 12 raw templates, six remain after the five-block rule. The contiguous segment check removes none in this quota. The exact bit and literal occupancy replays agree at every depth: 4,151 union visits, with 718 flagged for W92 and 4,151 for W98. Neither ever places all four marked chains, completes a kernel, or hits the cap. This closes the only four-odd quota. Of the 40 typed partitions of eight, 22 have no odd-hole chain and 17 have two; those cases are not addressed here. The unrestricted 5,901 to 5,905 interval is unchanged.

```sh
node research/dot/verify-residual17-w98-o2222.js capD.txt
```
