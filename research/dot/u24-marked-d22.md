# Deficit 24 at 5,904 plays: no deficit-22 marked component

The repeat-cut ledger allows total charge 57, of which at least four belongs to the deficit-two exterior of a deficit-22 component. Thus the component has charge at most 53. Its chains are either all thin (intrinsic charge at most 46), or there is a unique heavy chain. In the heavy case, the other chains and exposed endpoint charges use at most six charge, and the two tails have combined deficit at most 11 since a heavy chain necessarily consumes at least 11.

The thin whole-mask replay finds 2,318 spellings. The heavy replay gives 61 tiny shapes, 65 tails, and 137 gates. Of 2,080,111 centers, the physical tail join checks 10,049,844 budget-compatible pairs and finds 38 disjoint spellings, all of excess nine. The combined body counts at excess six, seven, eight, and nine are respectively 12, 38, 226, and 2,080. Each body is checked at the literal states.

## Exterior with one or two marked components

The deficit-22 component spends at least six of the nine excess units. A missed cut or a nonrotor does not fit. No positive-deficit ordinary/q-only cycle fits either: spending both exterior deficit units there costs four, and spending one there leaves an odd unit elsewhere whose excess costs at least two more. Zero-deficit windings have already been normalized away.

If there is just one special component, at most three units remain for mixed cycles, repeat cuts, rotor count, and exterior A-chain losses. No two exterior A-chains can give a singleton repeat at an affordable cut, by the prior low-loss pair check (if there is a cut, exterior chain loss is at most two). Thus repeat cuts touch the core and there is at most one mixed cycle, containing that same core. Test singleton repeats on either flank at an actual q or B, excluding q's trivial class merge and charging its additional unit. If both flanks are used, any extra overlap outside the core would spend a third repeated slot. For every budget-compatible mixed body, test literal closure at A or B. The test finds no repeat extension and no mixed closure.

If there are two special components, the second spends the other two deficit units and needs at least three excess. Both budgets are tight: the larger component has excess six, the smaller excess three, and there is no repeat, mixed cycle, rotor, or positive exterior loss. There are 12 larger and four smaller bodies. Orient the path with the larger body first. Between the two there can be any number of neutral A-chains joined by T3s. Enumerating at the actual phase makes 960 attempts to append the smaller body and gives 27 physical matches, collapsing to 18 normalized joined bodies.

All remaining wings use T3 joins and the 18 affordable deficit-at-most-two A-chain shapes. The combined wing scan gives 10,390 numerical matches and 7,232 physical ones. The eligible-ring/rotor union leaves 176, 39, three, and two completion profiles at zero through three rotors. Exact completion rejects all 220 with no undecided result.

## Replay

Run `bash research/dot/verify-u24-marked-d22.sh THIN46 BANK9 SMALL_CORES WORKDIR`. Regenerate `SMALL_CORES` as `small.tsv` in [the short wrapper](verify-u24-marked-short.sh); it supplies the four deficit-two, excess-three spellings. The other banks are the same as in that wrapper. With the earlier exclusions at individual deficits [23](u24-marked-d23.md) and [24](u24-marked-whole57.md), every surviving special component here uses at most 21 deficit units. This does not rule out every deficit-24 candidate or prove the minimum.
