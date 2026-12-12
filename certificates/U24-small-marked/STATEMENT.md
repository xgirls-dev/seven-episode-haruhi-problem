# Deficit 24 with one small marked component

At 5,904 plays, a single surviving marked component with deficit one, or with deficit two and excess at least four, has **no completion** by the remaining length-three joins, rotors and ordinary rings. This is a computational exclusion in the [repeat-cut reduction](../../research/dot/README.md#deficit-nineteen-excluded-by-charging-cuts-to-repeats). It uses the winding-free representative, total deficit 24 and zero long penalty. It does not set an unrestricted lower bound on playlist length.

The [earlier deficit-three result](../../research/dot/u24-marked-d3-pair.md) reduced the marked cases to deficits one and two. The [four deficit-two forms of excess three](../../research/dot/u24-marked-d2-low-accounted.md) were treated separately in the lone case. The single-component claim here does not cover a pair of cores.

## Two ways to count the cores

Normalize the starting six letters and the omitted letter to 1234567. Each A-chain is a word of strand lengths, with an A step between successive strands. For a word of length $r$, its deficit $d$ is the sum of five minus each digit and its loss is $5+2d-r$. A marked core is a sequence of such chains with at least one internal extra permutation step $q$ or type B seam. Its excess is total loss minus four for each $q$ and five for each B. All circular classes must be disjoint except that a $q$ step stays in its source class.

The direct Python walk tries every strand until a class repeats or the deficit budget is exceeded. The counts of chains at deficits zero, one and two are 5, 9 and 29. The walk appends both kinds of special step and every chain fitting the remaining deficit. It checks the full mask and keeps extending even when a partial excess exceeds nine. The second replay uses the existing C++ transfer program on these 43 chains. The two sets of literal traces, masks, deficits and excesses agree exactly.

| Deficit | Excess 3 | 4 | 5 | 6 | 7 | 8 | 9 |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | 0 | 0 | 0 | 2 | 0 | 0 | 0 |
| 2 | 4 | 6 | 6 | 7 | 6 | 6 | 0 |

The two deficit-one traces are $O^4qO^5$ and $O^5qO^4$. Their excess is six. A second deficit-one core already exceeds nine. Adding any deficit-two core would spend at least nine and leave odd exterior deficit, which requires two more units. Thus a pair at this boundary must have deficits two and two.

## Remaining cuts and cycles

The [deficit-24 ledger](../../research/dot/README.md#deficit-24-three-special-components-excluded) allows nine units above base 48. At most five units remain in either single-core case here. As in the [deficit-four argument](../../research/dot/u24-marked-d4-high-lone.md), a missed repeat or missed mixed-cycle cut would need at least six, as would an A-only nonrotor. A positive-deficit ordinary/$q$ cycle spends at least twice its deficit, and the small-cycle replay excludes closure through deficit four. A zero-deficit winding has already been removed.

An accounted repeat cut spends one unit for B or two for $q$. The adjacent segments must overlap in exactly one nontrivial class. Across 13,441 affordable tests between unmarked A-chains, none has a singleton overlap after the trivial $q$ merge is removed. Thus every repeat must touch the core. Test either end and both ends, excluding any additional overlap between the extensions. An accounted mixed cycle cannot contain a length-three join, which would give a missed cut. Without a marked segment it would need a forbidden unmarked repeat or a single B return changing the omitted symbol. Test the actual A and B returns of each body with a unit left for the initial cycle cut. None closes. There are six feasible single-repeat extensions, all at deficit two with no remaining margin, and no double extension.

## Exterior census

The verifier rebuilds the [C457 chain bank](../C457-unmarked-twelve-join-first-8-12/STATEMENT.md) from source and selects 1,502 shapes with deficit at most 23 and loss at most five. The odd-deficit filter in the bank removes only losses above seven. Both the body and wing sets are checked for closure under reversal. The existing native wing search grows both sides at their actual phases through all eight length-three transitions, preserving the occupied classes. Reversal permits left loss at most right loss. Match the two sides at total deficit 24, with unspent excess assigned to rotors.

| Core deficit | Repeat cuts | Budget-compatible meets | Class-disjoint meets | Distinct masks with rotor count | Pass union coverage |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | 0 | 71,031,152 | 72 | 64 | 0 |
| 2 | 0 | 3,161,924,953 | 15,253 | 12,013 | 4 |
| 2 | 1 | 2,536 | 0 | 0 | 0 |

At deficit two the distinct counts for zero through three rotors are 10,570, 1,331, 102 and 10. The relaxed test allows the union of every ring and, when permitted, every rotor meeting the main path at most once. More than one contact wastes a class in the tight incidence budget. The four supported masks have no rotors. Two contain 330 classes and two contain 335.

Contract the main path. Each ordinary ring must now merge six distinct components. A component with only one eligible incident ring forces that ring. After one forced ring in two masks and three forced rings in the other two, a component has no eligible incident ring. Further contractions cannot restore eligibility. An independent run of the existing exact solver also rejects all four.

## Replay

From the repository root run

~~~sh
python certificates/U24-small-marked/verify.py
~~~

The replay needs Python 3.10+, Node.js and GNU C++20 with the repository's GNU headers. Set `CXX` to the compiler path if necessary. It uses a fresh temporary directory, rebuilds the banks, checks the source hashes and fails on unexpected counts, incomplete output, an inconclusive forced-ring test or a solver result other than impossible. No saved search output is read. For a separate integrity check run `sha256sum -c SHA256SUMS` from this directory in an LF checkout.
