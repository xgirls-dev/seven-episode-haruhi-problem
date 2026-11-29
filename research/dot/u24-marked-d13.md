# Deficit 24 at 5,904 plays: no deficit-13 marked component

A deficit-13 core leaves odd exterior deficit 11, requiring at least two excess. Its charge is at most `2*13 + 9 - 2 = 33`, so no heavy chain fits. The thin whole-mask replay finds 2,114 normalized bodies: 44 of excess five, 382 of excess six, and 1,688 of excess seven.

The [deficit-15 reduction](u24-marked-d15.md) covers the allowable cuts and cycles. A lone core has at most four excess available, at least two of which are required by the odd exterior. No positive O/q-only cycle fits: deficit one fails the [literal winding-free closure test](verify-u24-small-q-cycles.js), deficit two uses four excess and leaves odd deficit requiring two more, and larger deficits cost at least six. There is no missed cut or nonrotor. Repeat cuts must touch the core. The exact q/B flank and literal mixed A/B closure tests yield no repeat extension and no mixed body.

With two cores, an even second core would cost at least three excess plus two for the remaining odd exterior, exceeding the budget. An odd second core is possible by charge only if its excess is four and the larger core's is five. This spends the whole margin, so there are no repeat cuts, mixed cycles, rotors, or positive exterior loss. The exact smaller bank has 56 bodies, with none at deficit one or 11. Orient the larger first and enumerate neutral A-chain transit at the actual states. In 242,944 T3 attempts there are 1,886 physical placements of the second core, giving 1,172 distinct joined bodies.

The combined wing scan uses 420 shapes, with 1,234,625 numerical matches and 25,674 physical ones. The eligible-ring/rotor union leaves 38 profiles without rotors and two with one. Exact completion rejects all 40, with no undecided profiles.

Replay with `bash research/dot/verify-u24-marked-d13.sh THIN46 BANK9 WORKDIR` from the complete banks in the [marked short wrapper](verify-u24-marked-short.sh). With the [previous exclusions](u24-marked-d14.md), every surviving marked component at 5,904 plays and total deficit 24 has deficit at most 12. The optimum is still open.
