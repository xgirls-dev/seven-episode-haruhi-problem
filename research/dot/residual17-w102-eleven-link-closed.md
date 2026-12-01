# The fixed W102 eleven-link branch is closed

This is the single open, nonborrowed twelve-chain kernel with retained weight 102, value 35, and eleven weight-four links in the residual-17 model. It has 36 holes and 126 rows. Its distinct ownership requirement is (6cdot126-36=720) circular classes. The chain shortfalls (5+2h-r) sum to six. At least one mark is necessary, where a mark is a chain of positive shortfall.

A chain with odd holes needs shortfall at least two. The number of odd-hole chains is even, so it is zero or two in this budget. Hence the arithmetic types are precisely the eleven integer partitions of six with all chains even, and the five types obtained from an ordered-by-size odd pair (minimum values two) plus a partition of the remaining debt among even chains. All unspecified chains are even and unmarked. This gives 16 types, distributed by number of marks as follows:

| Marks | Types | Geometry proof |
|---:|---:|:---|
| 1 | 1 | [Single mark](residual17-w102-eleven-link-single-mark.md) |
| 2 | 5 | [Two marks](residual17-w102-eleven-link-two-mark.md) |
| 3 | 5 | Central split, below |
| 4 | 3 | Central split, below |
| 5 | 1 | Central split, below |
| 6 | 1 | Central split, below |

## Central split for three or more marks

Cut the ordered twelve-chain list at its middle join. Independently normalize each resulting six-chain run by its first row entry. The checker builds all such runs for each fixed typed profile, using the exact normalized chain catalogue, all allowed weight-four seams, and disjoint circular-class ownership.

During enumeration keep a count for each marked type. No count can exceed its full-profile quota. A finite sum table for remaining chains and type counts lists relaxed attainable hole totals from their template supports. The target holes must be in that table. Every contiguous subrun must also respect the row caps in the pinned grid. These tests only impose necessary conditions: the sum table ignores geometry, and a row cap applies to a contiguous subrun. Together they limit work without removing an extendable six-chain run.

At the middle seam, the left exit fixes the first three symbols of the right run. Its remaining four symbols can be relabeled in 24 ways. The right run needs exactly the missing holes, complementary marked counts, and the full class-mask complement. First match the 30 class counts determined by the two ordered cyclic offsets from the first fixed symbol. These counts are independent of the four unspecified symbols. Literal and bitwise scans compute the counts in different ways, and the control checks the bin map under all 5,040 relabelings of each of the 720 classes. If a signature matches, both modes check exact mask equality under all 24 permitted relative frames.

The ten remaining types gave **1,625,107** recorded normalized six-chain runs across their separate catalogues. Of these, **1,336,927** left runs had a right partner with complementary arithmetic totals. Not one had matching class-bin counts, so no exact complement exists. Both occupancy modes reproducibly agree. The separate arithmetic checker regenerates all 16 types and verifies that the three certificates account for them without gaps.

This excludes exactly the fixed eleven-link branch above. It does not close the separate ten-link branch, other residual-17 configurations, or the unrestricted 5,901 to 5,905 interval.

## Replay

Use the pinned D/RX tables described by the [exact-shortfall verifier](verify-defect17-exact-shortfall.js) and run from the repository root:

```sh
p=research/dot
node "$p/verify-residual17-w102-ten-link-two-odd-middle-input.js" capD.txt capD_r.txt grid.txt
node "$p/verify-residual17-w102-eleven-link-single-mark.js" grid.txt capD.txt 6 bits
node "$p/verify-residual17-w102-eleven-link-single-mark.js" grid.txt capD.txt 6 literal
c++ -O3 -std=c++20 "$p/verify-residual17-w102-eleven-link-two-mark.cpp" -o check-two-mark
node "$p/verify-residual17-w102-eleven-link-two-mark.js" grid.txt ./check-two-mark
c++ -O3 -std=c++20 "$p/verify-residual17-w102-eleven-link-central.cpp" -o check-central
node "$p/verify-residual17-w102-eleven-link-central.js" grid.txt ./check-central
```

For the last command, an optional `coverage-only` argument checks the arithmetic ledger and recorded reports without rerunning geometry.
