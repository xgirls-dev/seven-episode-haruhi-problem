# Deficit 24 with two marked components of deficit two

**Result.** No such pair in the winding-free repeat-cut reduction completes a 5,904-play word. This is the two-core counterpart of the [small single-core certificate](../U24-small-marked/STATEMENT.md). Of the 50 distinct path masks at the end of the search, even the union of all individually eligible ordinary rings leaves **14 to 19 classes uncovered** in each mask.

## Scope and reduction

Use [the deficit-24 excess budget](../../research/dot/README.md#deficit-24-three-special-components-excluded) of nine with zero long penalty. A marked component, or core, is a disjoint sequence of A-chains containing at least one $q$ or B seam after the prescribed cuts. The two cores together use four deficit units. Their excesses are at least three each. The [direct small-core census](../U24-small-marked/STATEMENT.md) leaves 23 spellings at excess three through six, with counts 4, 6, 6 and 7. A core of greater excess cannot have a partner. Both cores can use the same normalized spelling.

At most three excess units remain for everything else. As in the [earlier paired case](../../research/dot/u24-marked-d4-pair.md), a missed cut, a nonrotor or a positive-deficit ordinary/$q$ cycle cannot fit. The small-cycle verifier explicitly tests the last possibility at low deficit. The remaining ordinary A-chains have total deficit 20. They must all have even deficit because an odd deficit needs at least two units of loss and the number of odd deficits would be even.

A repeat cut costs one unit for B and two for $q$. The verifier checks both ends of each core, allowing all the slack left after reserving three units for its partner. There is no singleton repeat against an unmarked chain and no affordable A or B return. Unmarked pairs were also checked directly. This leaves only a direct repeat between the two cores, with the obligatory shared $q$ class removed before counting overlaps. Two implementations agree on 212 affordable ordered seam tests. A single B join of two excess-four cores gives a singleton repeat, uses all available slack and cannot close a mixed cycle. The program keeps this body for the exterior search. A mixed cycle containing a T3 would need an unaffordable missed cut. An accounted mixed cycle without a marked core would need an unmarked repeat or a single B return changing the omitted symbol.

## Enumeration

Normalize the first core's initial state to 1234567. For the nonrepeat case, follow all eight literal T3 transitions after that core and after each transit chain. At every step try every affordable second core, or another transit chain. Grow compatible exterior chains before the first core and after the second. Each extension spends its actual deficit and loss and must be disjoint from the occupied circular classes. The left wing uses inverse O, A and T3 moves. All placements retain their endpoint phases.

Reversal exchanges the two exterior wings, so the left wing can spend at most half the excess left after reserving the minimum partner cost. The verifier checks the normalized core and ordinary chain sets for closure under reversal and tries every ordered core pair. The computation may count a placement in both orientations. The masks are deduplicated only after the wings have been matched. A deficit-zero chain with zero loss is still tried when the budget is exhausted. It adds 30 classes, so the walk is finite.

The search generates 276,815 left wings and visits 3,003,089 transit prefixes. In 57,230,423 second-core tests at available entrance classes, 1,785,185 placements fit the current prefix. Matching actual exterior deficits and losses gives the following counts.

| Connection | Budget-compatible matches | Disjoint matches | Distinct masks | Union survivors |
| --- | ---: | ---: | ---: | ---: |
| One or more T3 joins | 692,043,100 | 274 | 50 | 0 |
| Direct B repeat | 34,776 | 0 | 0 | 0 |

All 274 disjoint matches use zero rotors. The 50 masks cover 450, 455, 460, 510 or 515 classes, with multiplicities 8, 8, 2, 16 and 16. In this tight incidence count an ordinary ring must contribute five new classes. A ring meeting the path in more than one class cannot do so. The C++ program allows every other ring, including rings disjoint from the path that might attach later. The Python checker reconstructs all 840 rings independently and repeats the union test on every emitted mask.

Together with the [deficit-three cutoff](../../research/dot/u24-marked-d3-pair.md), the [lone excess-three cases](../../research/dot/u24-marked-d2-low-accounted.md), and the [small single-core result](../U24-small-marked/STATEMENT.md), this removes the remaining **surviving marked cores** at this boundary under the cited reductions. The earlier higher-deficit and three-core exclusions are dependencies. This replay does not rerun those exclusions, treat paths with no surviving marked core, or prove a new unrestricted length bound.

## Replay

From the repository root, with Python 3.10+, Node.js and GNU C++20, run

~~~sh
python certificates/U24-paired-marked/verify.py
~~~

This regenerates the bank and all small cores from source in a fresh temporary directory. It requires the full counts and the SHA-256 of the newly enumerated masks. The search has no node or time cap. To check the local certificate files separately, run `sha256sum -c SHA256SUMS` in this directory in an LF checkout.
