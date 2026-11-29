# Deficit 24 at 5,904 plays: no deficit-20 marked component

The repeat-cut ledger leaves at most nine excess units. A deficit-20 component therefore has charge at most 49. The thin whole-mask replay finds 6,418 spellings. If a chain has intrinsic charge at least 47, it is unique, has deficit at least 11, and leaves at most two charge and nine deficit for its outward tails. The heavy scan uses 14 tiny shapes, 11 tails and 34 gates. It checks 2,116,702 compatible tail pairs for 901,838 centers, finding 20 spellings. Together there are 6,436 distinct normalized bodies with excess five through nine in counts 6, 42, 116, 884 and 5,388.

## One marked component

At most four excess units remain. Missed cuts and nonrotors do not fit. No positive-deficit ordinary/q-only cycle can occur: its exterior deficit is at most four, and the [small winding-free cycle check](verify-u24-small-q-cycles.js) excludes all of those. Any repeat cut must touch the core, because otherwise two unmarked chains would have a singleton overlap at combined loss at most three, beyond what the existing low-loss pair check permits. Therefore there are at most two repeat cuts, one on each flank if there are two, and at most one mixed cycle, which must contain the core.

The physical cut scan tests every affordable q or B singleton repeat and any literal A/B closure. It charges the extra unit for q and ignores only its trivial adjacent class merge. Two repeat extensions may not intersect outside the original core. No repeat extension or mixed closure occurs.

## Two marked components

A third core cannot fit. An odd second core would spend at least four excess and leave odd exterior deficit requiring at least two more, exceeding the margin. The even second core spends two or four deficit units and at least three excess. Its excess is therefore at most four. The exact short replay supplies 43 bodies across these two deficits and two excess values.

The combined budget has at most one extra unit. With a mixed cycle, there are no repeat cuts, and each surviving core on the cycle must be alone because any long seam would prevent the accounted initial A/B cycle cut. Literal core closure is impossible: the larger was checked above, and the smaller excess-three bodies do not close. With a repeat cut, it must be B and touch a core. The larger has no singleton B extension by an unmarked chain. The smaller is also checked against every affordable neutral unmarked neighbor on both flanks. A direct B between the two cores gives no singleton repeat in 84 tests. These exclude the extra-unit cases with mixed cycles or repeats.

For the remaining bodies use T3 joins, allowing affordable A-chain transit between the cores. Orient the larger first, enumerate the actual phases and masks, and retain both orientations of each assembly for exterior-wing matching. The 13,104 T3 attempts give 75 physical matches, or 114 distinct oriented assemblies.

## Completion and replay

The combined exterior-wing scan matches 39,192 budgets and finds 18,957 class-disjoint paths. Ring/rotor union support leaves 251, 21 and three profiles with zero, one and two rotors respectively, and none with more. Exact incidence-tree completion rejects all 275, without any undecided result.

Replay with `bash research/dot/verify-u24-marked-d20.sh THIN46 BANK9 SMALL_CORES WORKDIR`, using the full banks and `small.tsv` from the [marked short wrapper](verify-u24-marked-short.sh). Combined with the [previous exclusions](u24-marked-d21.md), every surviving special component at 5,904 plays and total deficit 24 has deficit at most 19. Other marked and unmarked families and the overall minimum remain open.
