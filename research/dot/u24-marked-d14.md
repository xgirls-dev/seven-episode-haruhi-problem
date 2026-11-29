# Deficit 24 at 5,904 plays: no deficit-14 marked component

A deficit-14 core has charge at most `2*14 + 9 = 37`, below the heavy-chain threshold. The thin whole-mask replay finds 31,450 spellings or 31,442 distinct normalized bodies. Excess four through nine occurs in counts 12, 84, 234, 1,378, 6,610 and 23,124.

## One marked component

At most five excess remains. A missed cut or nonrotor costs at least six. A positive-deficit ordinary/q-only cycle would need deficit one or two to fit, and the [winding-free cycle replay](verify-u24-small-q-cycles.js) excludes both. Every repeat cut must touch the core: otherwise two pure A-chains would have to produce a singleton overlap with combined loss at most four, excluded by the prior [low-loss pair check](README.md#deficit-twenty-excluded-including-the-two-rotor-case). There can be at most two repeat cuts and at most one mixed cycle.

At both flanks enumerate the affordable q/B cuts at the actual phases, including double extensions and the extra charge for q. Check literal A/B closure on every affordable mixed body, including repeat extensions. No repeat or mixed body occurs. The 876-shape T3 wing scan yields 88,547 physical matches in 3,060,128 numerical ones. At zero through three rotors the eligible union leaves 310, 49, 18 and three profiles. All 380 fail exact completion.

## Two marked components

A third cannot fit. An odd second core needs at least four excess and leaves odd deficit costing at least two more. The smaller core is therefore even with deficit two through ten and excess three through five. The complete thin replay supplies 665 such spellings. The combined core excess is at least seven, leaving at most two units. Neither core can close on its own at a literal A/B edge, and no affordable repeat between either core and a neighboring A-chain survives (the larger is covered by the one-core check; the smaller has 1,616 literal end tests).

Thus if a repeat occurs it must directly join the two cores. Two such seams would close a mixed cycle as well and spend at least three units, so only a single q or B is affordable. Test all 5,400 direct seams, removing only the trivial shared q endpoint before requiring a singleton repeat. None works. This also excludes a mixed cycle built from both cores with a repeat: without a repeat the join would instead be a T3, which cannot occur in an accounted A/B-cut cycle.

The remaining bridge uses T3s with any affordable A-chain transit. The total exterior deficit is even, so an odd A-chain would need another odd A-chain; their minimum combined loss four exceeds the two-unit margin. Retain both orientations for exterior-wing matching. Of 2,114,712 bridge attempts, 15,221 are physical, giving 21,030 distinct oriented bodies. The wings give 6,493 physical matches out of 11,342 numerical ones. Exact completion rejects all 180 masks with union support.

Replay both branches with `bash research/dot/verify-u24-marked-d14.sh THIN46 BANK9 WORKDIR` using the complete banks in the [marked short replay](verify-u24-marked-short.sh). With the [previous exclusions](u24-marked-d15.md), every surviving marked component at 5,904 plays and total deficit 24 must use at most 13 deficit units. The minimum remains open.
