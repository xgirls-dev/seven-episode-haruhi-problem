# Deficit 24 at 5,904 plays: no deficit-17 marked component

A deficit-17 marked component leaves odd exterior deficit seven, costing at least two excess. Its charge is therefore at most `2*17 + 9 - 2 = 41`, below the heavy-chain threshold. The thin whole-mask replay finds 540 physical spellings: 36 with excess six and 504 with excess seven. None has excess five, so the apparent two-core branch disappears: an odd second core needs at least four excess, and an even second needs at least three plus two for the remaining odd exterior.

The same cut reduction as at [deficit 19](u24-marked-d19.md) applies. A missed cut or nonrotor exceeds the margin, and the [small winding-free cycle check](verify-u24-small-q-cycles.js) excludes an ordinary/q-only cycle of deficit one. A larger such cycle costs at least four, again too much. Only an excess-six core can spare a unit beyond the required odd exterior loss. It can pay for one initial A/B mixed-cycle cut, one B singleton repeat touching the core, or a rotor. A q repeat cannot fit. The literal phase scan finds no affordable B singleton extension and no closure by A or B.

The T3 wing scan uses 97 shapes and finds 6,038 physical matches out of 46,919 numerical ones. The eligible union leaves just seven zero-rotor profiles, all rejected by exact incidence-tree completion. Together with the [previous exclusions](u24-marked-d18.md), this limits every surviving marked component at 5,904 plays and total deficit 24 to at most 16 deficit units. The remaining marked and unmarked cases still need to be addressed.

Replay with `bash research/dot/verify-u24-marked-d17.sh THIN46 BANK9 WORKDIR` using the complete banks specified in the [marked short replay](verify-u24-marked-short.sh).
