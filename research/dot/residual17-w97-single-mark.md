# A single odd shortfall-seven chain cannot complete the W97 ten-link kernel

This is a sequence exclusion in the [cost-137 search](u25-global-5902-coverage.md). It concerns a nonborrowed open sequence of retained weight 97, retained value 35, ten weight-four links, 37 holes and 122 rows. It would occupy 695 distinct circular classes. The corresponding complement is not needed in this proof.

Cut at the links. A chain with h holes and r rows has shortfall d=5+2h−r. At these resources the eleven chains have total shortfall seven. This check restricts to the case where one chain spends all seven and ten are saturated. A saturated chain is necessarily even-hole and has h=0,2,4; the marked chain must therefore have an odd number of holes.

Normalize the first entry of each individual chain to `0123456`. Use the pinned Halfar zero-link row cap to bound its rows, advance literal entries along the weight-two orbit inside each row, and try every exact weight-three row join. Catalogues generated with and without intermediate interval cap pruning agree on every sequence. There are 8,264 marked chains, for odd hole counts 3 to 23, and three saturated chains.

Place the mark in each of eleven possible positions and normalize the whole sequence by its first entry. An exact weight-four join fixes the next three symbols and leaves all 24 possible orders of the other four. The bit replay indexes pair-compatible relative seams; the independent literal mode tries all 24 seams and checks ordinary exact integer class occupancy, rebuilding each surviving footprint from its spelling. The only resource lookahead is the arithmetic fit of remaining hole totals. Both replays agree at every depth, exhaust 1,537,860 prefixes each, and find no complete sequence. Neither is truncated.

## Virtual padding transfers the exclusion

After the mark has appeared, neither replay reaches depth nine. A shorter real sequence with k chains, H holes and one odd shortfall-seven chain would have been visited as a prefix if the remaining `11−k` saturated chains could arithmetically supply `37−H` holes. No physical continuation is assumed. In particular:

| Real chains | Real links | Excluded H for this quota | Retained weight at H=37 | Retained value at H=37 |
| ---: | ---: | --- | ---: | ---: |
| 9 | 8 | 29, 31, 33, 35, 37 | 85 | 35 |
| 10 | 9 | 33, 35, 37 | 91 | 35 |
| 11 | 10 | 37 | 97 | 35 |

These are exclusions of this particular quota, not of the other ways to distribute shortfall seven or a change to the unrestricted length bound. The comparable even-hole case at shortfall six is [separate](residual17-w96-single-mark.md).

```sh
node research/dot/verify-residual17-w97-single-mark.js capD.txt
```

Use the pinned capD blob named in the W96 proof. This replay verifies its digest and compares every depth count to the two-mode certificate.
