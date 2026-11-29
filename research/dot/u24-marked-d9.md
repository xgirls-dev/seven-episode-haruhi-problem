# Deficit 24 at 5,904 plays: no deficit-9 marked component

Deficit nine leaves odd exterior deficit 15, which requires at least two excess. The maximum core charge is `2*9 + 9 - 2 = 25`, so every chain is thin. The exact replay gives 2,416 normalized bodies: 12 at excess four, 130 at five, 534 at six, and 1,740 at seven.

## One marked component

The remaining margin is at most five. An ordinary/q-only cycle of deficit one cannot close in the winding-free representative. Deficit two costs four and leaves odd exterior with at least two more excess; larger deficits cost at least six. There is also no missed cut or nonrotor. Repeat cuts have to touch the core by the unmarked-pair singleton bound. The actual-phase flank and A/B closure tests find no affordable repeat extension or mixed body. The T3 wings yield 58,387 physical matches. Only 23 root masks pass eligible ring/rotor union support, all without rotors, and all 23 fail exact completion.

## Two marked components

No third fits. The second has deficit at most nine by the [previous exclusions](u24-marked-d10.md). For an odd second, total core excess is at least eight and the exterior is even, leaving at most one unit. For an even second, total core excess is at least seven, but the exterior is odd and needs at least two more units. Thus the even-second case is tight and cannot use any mixed cycle cut, repeat, or rotor. The complete smaller-core bank through excess five has 881 spellings.

Only the odd-second case with both excess-four components can pay for a mixed closure or a B repeat. At both cores, test literal closure and every neutral A-chain B extension at the actual ends, without imposing the lone-core odd parity condition. There are 72 tests on the primary and 336 on the smaller bank, and no repeat extension or literal closure. All 672 direct B singleton tests between cores also fail. The extra-unit cases with a repeat or mixed cycle are therefore excluded.

For the remaining T3 bridges, retain odd A-chains as possible transit in the tight odd-exterior case. After every extension, subtract the spent loss and reserve two more units if the residual exterior deficit is odd. This preserves the parity-necessary budget without dropping an affordable odd transit. The grouped actual-phase scan makes 4,777,776 placement tests and gives 40,048 physical matches, or 52,334 distinct oriented bodies. Their wings give 1,620 physical matches and no mask with eligible union support.

Replay with `bash research/dot/verify-u24-marked-d9.sh THIN46 BANK9 WORKDIR` using the full banks in the [marked short replay](verify-u24-marked-short.sh). Every surviving special component at 5,904 plays and total deficit 24 now has deficit at most eight. Other families and the minimum remain open.
