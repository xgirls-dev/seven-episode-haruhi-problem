# Deficit 24 at 5,904 plays: no deficit-11 marked component

Deficit 11 leaves odd exterior deficit 13, costing at least two excess. The core charge is at most `2*11 + 9 - 2 = 29`, below the heavy-chain threshold. The exact thin replay finds 2,594 normalized bodies, at excess five, six and seven in counts 92, 558 and 1,944.

The [deficit-13 analysis](u24-marked-d13.md) gives the same split. A lone core leaves at most four excess and the odd exterior spends at least two. No missed cut, nonrotor, or positive-deficit O/q-only cycle fits. Repeat cuts between pure A-chains cannot create an affordable singleton repeat. The literal flank enumeration and A/B closure checks give no repeat extension or mixed cycle.

An even second core would spend at least three and leave another two units of necessary odd loss. An odd second core can fit only with excess four and a first core of excess five, exhausting the budget. Its deficit cannot exceed 11 by the previous exclusions. The complete smaller odd bank has 56 spellings. The 808,512 actual T3 attempts with neutral transit give 7,085 physical matches, or 4,990 distinct joined bodies.

The combined wing scan uses 485 shapes, giving 41,481 physical paths from 5,729,846 numerical matches. Only 25 profiles pass the eligible union, all without rotors. Exact completion rejects all 25 without an undecided result.

Replay with `bash research/dot/verify-u24-marked-d11.sh THIN46 BANK9 WORKDIR` from the complete banks in the [marked short replay](verify-u24-marked-short.sh). With the [previous exclusions](u24-marked-d12.md), every surviving special component at 5,904 plays and total deficit 24 now has deficit at most ten. This is not an optimality proof.
