# Deficit 24 at 5,904 plays: no deficit-15 marked component

A deficit-15 marked component leaves odd exterior deficit nine, costing at least two excess. The core charge is therefore at most `2*15 + 9 - 2 = 37`, below the heavy-chain threshold. The exact thin replay gives 1,230 bodies: four with excess five, 154 with excess six, and 1,072 with excess seven.

## One marked component

A lone core leaves at most four excess, of which at least two must pay for odd exterior deficit. No missed cut or nonrotor fits. An ordinary/q-only cycle of deficit one is excluded by the [winding-free cycle replay](verify-u24-small-q-cycles.js); deficit two would cost four and still leave odd exterior needing at least two; deficit three or more costs at least six. Any repeat cut must touch the core by the prior low-loss singleton check, so at most one mixed cycle can occur, and it must contain the marked core.

Enumerate affordable q and B repeats at the actual states (including two B cuts when the budget and parity allow) and test literal A/B closure for every prospective mixed body, including affordable repeat extensions. All repeats and mixed closures fail. The remaining T3 wing scan has 321 affordable shapes, 148,307 numerical matches, and 11,586 physical ones. The eligible-ring/rotor union leaves 15 masks, all with zero rotors. Exact completion rejects all 15.

## Two marked components

An even second component would cost at least three and leave an odd exterior requiring two more, while the first has already spent at least five. Thus only an odd second component can fit: the first must have excess five, the second excess four, and the rest must be neutral. There can be no repeat, mixed cycle, or rotor. The small odd bank gives 56 physical bodies at deficits one, three, five, seven and nine (respectively zero, four, 16, 24 and 12).

Orient the larger first. Between the two there may be any number of neutral A-chains joined by T3s. The physical transfer tracks the occupied mask, actual exit and used transit deficit. Across the four larger and 56 smaller bodies there are 1,792 actual T3 attempts to place the second core. None is class-disjoint, and no neutral transit can begin within a compatible residual deficit. The paired case therefore has no physical assembly.

Replay with `bash research/dot/verify-u24-marked-d15.sh THIN46 BANK9 WORKDIR` using the complete banks in the [marked short replay](verify-u24-marked-short.sh). With the [previous exclusions](u24-marked-d16.md), any marked component at 5,904 plays and total deficit 24 must use at most 14 deficit units. Other cases and the overall minimum remain open.
