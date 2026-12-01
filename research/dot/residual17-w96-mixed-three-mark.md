# Two mixed three-mark quotas at W96 and W90

This is a further exact exclusion in the [W96 ten-link lane](residual17-w96-even-two-mark.md). The target remains a nonborrowed open sequence of retained value 35 with 36 holes, 11 chains and 121 rows. The two covered even-only quotas are `e4+e1+e1` and `e3+e2+e1`, all other chains saturated. These do not exhaust the lane.

## Reversal of the typed mark order

A block entry p has exit `inverse(p)`, its right cyclic rotation by one symbol. Reverse a sequence's entry order and send each entry p to `reverse(inverse(p))`. The reversed block's exit is `reverse(p)`. This reverses the weight-two row orbit, and reverses every exact weight-three and four join with its weight preserved: reversing the spellings exchanges prefixes and suffixes. Physical circular classes are carried to their reversed classes, an invertible map. Hence the reflection preserves distinctness, row lengths, hole count and each chain's shortfall. The checker verifies the map directly on all 5,040 entries, 30,240 weight-three joins and 120,960 weight-four joins.

Read only the positive typed shortfalls, ignoring steps at saturated chains. A valid sequence or its full reversal has the lexicographically smaller type order. Thus the search can reject any prefix of positive types that cannot extend to a canonical order. A palindromic type order keeps both orientations. This is a choice of representative, not a restriction on physical row order. Because saturated types are ignored, it still permits arithmetic virtual padding of a shorter real sequence **after all of its marks are present**. First orient that real sequence, then append the virtual saturated suffix arithmetically.

For a control on a [previous complete](residual17-w96-even-two-mark.md) e4+e2 replay, the oriented search visits 1,004,661 states instead of 1,694,124. At every depth **after both marks**, its count is exactly half the unrestricted count, as the two distinct mark orders pair under reflection. Counts before both marks need not halve.

## Checked scopes

Both modes regenerate the literal catalogue and exact mixed-radix resource cells. The bit mode uses relative pair-compatible links and occupancy masks. The other tries all 24 literal successors and verifies each surviving footprint from the spelling. Both use the valid reversal choice independently of the geometry.

| Positive shortfalls | Catalogue chains | States per oriented replay | Deepest after all marks |
| --- | ---: | ---: | ---: |
| e4+e1+e1 | 241 | 3,077,803 | 9 |
| e3+e2+e1 | 137 | 3,993,604 | 9 |

The two exact modes agree and find no full 11-chain sequence or cap. They also reach no ten-chain prefix after all marks. Thus both quotas are absent at 10 chains with 32, 34 or 36 holes, by arithmetically padding with one saturated chain. In particular this excludes the corresponding W90 nine-link, value-35 cases at 36 holes. Five quotas remain in each fixed W90 and W96 lane. Other geometric lanes and the unrestricted numerical range are unchanged.

```sh
node research/dot/verify-residual17-w96-mixed-three-mark.js capD.txt
```

The replay checks the pinned cap table. It verifies reflection directly, checks its oriented versus unoriented control, then compares both modes of the two target profiles to the certificate.
