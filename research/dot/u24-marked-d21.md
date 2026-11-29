# Deficit 24 at 5,904 plays: no deficit-21 marked component

The repeat-cut ledger allows nine excess units. A surviving special component of deficit 21 leaves an odd exterior deficit of three, which costs at least two excess (odd A-chain loss, odd special excess, or the charge of an ordinary/q cycle; A-only cycles have even deficit). The core charge is therefore at most `2*21 + 9 - 2 = 49`.

The [prior heavy scan](verify-u23-complete.js) already tested the deficit-21 case through charge 50 and found no physical match with a chain of intrinsic charge at least 47. The remaining thin replay at charge 49 tests 69,782 extensions and gives exactly 38 physical spellings, all with excess seven. Each uses so much of the margin that the required odd exterior loss consumes the final two units. There is no second special component, repeat cut, mixed cycle, rotor, or nonrotor. No positive-deficit ordinary/q cycle fits either: deficit two would spend four excess, while deficit one cannot close after winding removal, as verified in the [deficit-23 argument](README.md#deficit-twenty-three-excluded).

The independent [small-cycle verifier](verify-u24-small-q-cycles.js) also enumerates all 3, 9, 27 and 81 non-tight O/q spellings at deficits one through four; none closes.

All remaining joins are T3, and the two wings together have deficit three and loss two. Their bank consists of 14 shapes. The actual phase scan makes 507 numerical matches, with 395 physical ones and 171 distinct class masks. Only one mask passes the enlarged union of eligible rings. Exact incidence-tree completion rejects it. Thus at length 5,904 and total deficit 24, any surviving special component has deficit at most 20, combining the earlier exclusions at deficits [22](u24-marked-d22.md), [23](u24-marked-d23.md), and [24](u24-marked-whole57.md).

Replay with `bash research/dot/verify-u24-marked-d21.sh THIN46 BANK9 WORKDIR`, using the complete banks in the [marked short replay](verify-u24-marked-short.sh). This excludes one family, not all deficit-24 playlists or all playlists shorter than 5,905.
