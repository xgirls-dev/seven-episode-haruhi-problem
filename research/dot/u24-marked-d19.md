# Deficit 24 at 5,904 plays: no deficit-19 marked component

A deficit-19 marked component leaves odd exterior deficit five. The odd exterior costs at least two excess, so the core charge is at most `2*19 + 9 - 2 = 45`. Heavy chains have intrinsic charge at least 47 and cannot occur. The thin whole-mask replay finds 194 physical spellings: eight with excess six and 186 with excess seven.

No second marked component can fit. An odd second core costs at least four excess; an even one costs at least three and leaves odd exterior deficit that itself costs at least two. There is no budget for a nonrotor or a missed cut. The [small winding-free cycle check](verify-u24-small-q-cycles.js) excludes an ordinary/q-only cycle of deficit one, and a larger positive deficit on such a cycle would cost at least four excess.

Only the excess-six case has a unit beyond the exterior's necessary odd loss. It can pay for at most one mixed cycle or one B repeat cut; a q repeat costs too much. If a repeat cut were between two unmarked chains it would fail the prior low-loss singleton-overlap check, so it must touch the core. The literal phase scan finds no affordable B extension on either side and no A/B closure of a mixed core.

The T3 wing scan uses 60 affordable A-chain shapes and finds 789 physical matches out of 1,691 numerical matches. The eligible ring/rotor union leaves 33 zero-rotor profiles and six one-rotor profiles. Exact completion rejects all 39. With the [previous exclusions](u24-marked-d20.md), every surviving special component at 5,904 plays and total deficit 24 now has deficit at most 18. The overall minimum is still open.

Replay with `bash research/dot/verify-u24-marked-d19.sh THIN46 BANK9 WORKDIR` using the complete banks specified in the [marked short replay](verify-u24-marked-short.sh).
