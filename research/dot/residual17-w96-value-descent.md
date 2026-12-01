# Full-row descent caps the W96 ten-link kernel at value 34

The [complete W90/W96 ledger](residual17-w90-w96-complete.md) excludes the open nonborrowed sequence at W96, 36 holes, ten weight-four links and **value exactly 35**. The same sequence shape in fact cannot have any value at least 35. This is a cap in the standard-configuration model, not a new unrestricted playlist lower bound.

## Force a full outer row

If an endpoint chain has more than one row, remove its outermost row. A deletion of x holes changes value V to `V−1+x`, while the link count stays ten. This is the [terminal trim](residual17-terminal-row-trim.md); no inter-chain seam moves, and all retained circular classes remain distinct.

For H=36, x=1 through 5 would leave hole totals 35 through 31. The pinned sequence-value caps there are respectively 34, 34, 32, 32 and 30. But at V≥35 the trimmed values are at least 35, 36, 37, 38 and 39. These contradict the caps. Hence each multirow endpoint has a complete six-block outer row.

## Descend to the ruled-out value

For eleven chains with 36 holes, the total shortfall is `41−V`. Every constituent has nonnegative shortfall, and a single-row chain costs at least four. At V≥36 the total shortfall is at most five, so the two distinct endpoints cannot both be single-row chains. At least one admits a full outer row deletion. That decreases V by exactly one without changing the fixed H=36 or ten-link parameters. The argument can be repeated while V≥36. A sequence of value 35 would result, contradicting the complete typed ledger.

Thus the sequence-value cap at `(links, holes)=(10,36)` is **34**. The raw table cell has value cap 41, and the trivial 720-class limit reduces it to 40; descent improves that to 34. With the trivial class bound and the [already excluded W102 eleven-link case](residual17-w102-eleven-link-closed.md) applied, a fixed-cut repropagation through retained weight at most 102 finds no further improved cell from this seed.

## Consequence for the open W97 lane

The [five-block bypass](residual17-five-block-bypass.md) now rules out a deletable five-block row in a W97, ten-link, H37 sequence at **any** V≥35, not just V=35. It would give W96 at the same value. Similarly a multirow W97 endpoint cannot have holes x≥2, by the pinned trimmed caps, so it too must have a full outer row. At V≥36 its total shortfall `42−V` is at most six. There is again a multirow endpoint and a descent to V=35. This reduces the high-value W97 question to the exact V35 search; that search is not yet fully closed.

```sh
node research/dot/verify-residual17-w96-value-descent.js capD.txt
```

The verifier reads the published 16-quota W96 ledger, pins both cap inputs and checks all trimmed inequalities, integer descent steps and fixed-cut consequences. It does not rerun the full geometry searches.
