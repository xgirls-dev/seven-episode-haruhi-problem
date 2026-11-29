# Deficit 24 at 5,904 plays: the normal-cost deficit-8 cores are excluded

At total deficit 24 the margin is nine. A deficit-eight core can spend charge at most 25, so all its chains are thin. The exact census gives 12,400 spellings. Exactly three have excess three and are **not excluded by this replay**. The other 12,397 bodies have excess four through nine in counts 60, 149, 543, 1,498, 3,310 and 6,837.

## One marked component

For excess at least four, the [deficit-10 analysis](u24-marked-d10.md) gives at most five exterior excess. An ordinary/q-only cycle could only fit at positive deficit one or two, both impossible in the [small-cycle replay](verify-u24-small-q-cycles.js). No missed cut or nonrotor fits. Repeat cuts must touch the core by the unmarked-pair singleton lower bound. The literal flank and A/B closure scan finds no mixed closure. Six singleton-repeat bodies do survive locally, but they have spent the whole margin and the wings find no compatible meet for them.

The other bodies give 175,006 physical matches in 179,159,236 numerical T3 wing matches. Only 83 zero-rotor and six one-rotor profiles pass eligible union support. Exact completion rejects all 89 without an undecided result.

## Two marked components

With a primary deficit-eight core of excess at least four, an odd second would spend at least four and leave odd exterior loss at least two. The second must therefore be even with deficit at most eight and excess three through five; that exact bank contains 459 spellings, including the excess-three small cores. A third cannot fit. Combined margin is at most two. A direct test on the 752 eligible primary ends, conservatively granting each two spare units, gives no repeat extension or mixed closure. The smaller also gives none in 2,040 exterior tests. All 16,141 direct q/B singleton checks fail, so no repeat or mixed cycle fits a pair.

Exterior deficit is even; an odd A-chain would need another odd A-chain, costing at least four loss together. The actual-phase T3 scan groups the smaller cores by deficit and excess, retains their full masks, and tests 50,268,672 physical placement conditions. There are 353,751 physical placements and 494,280 distinct oriented bodies. The wings give 12,280 physical matches and no eligible-union support.

Replay with `bash research/dot/verify-u24-marked-d8-high.sh THIN46 BANK9 WORKDIR` using the banks in the [marked short replay](verify-u24-marked-short.sh). In particular, this is a complete exclusion of any surviving deficit-eight marked component of excess at least four, regardless of whether it pairs with another core. The three excess-three forms and other remaining families are still open.
