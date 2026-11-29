# Deficit 24 at 5,904 plays: no lone deficit-5 marked component

As in the [deficit-seven case](u24-marked-d7.md), a lone odd-deficit core leaves an odd exterior deficit, here 19, requiring at least two exterior excess. Thus the core excess is at most seven. The normalized thin census first covers all charge through `2*5+9=19`; filtering to excess at most seven leaves 510 forms: 16 at excess four, 76 at five, 152 at six and 266 at seven.

The lone core leaves at most five units of margin. The [deficit-nine cases](u24-marked-d9.md) give the same reduction: no missed cut or nonrotor fits; a one-deficit ordinary/q-only cycle cannot close in the winding-free representative; a two-deficit cycle would leave odd exterior and require at least six in total; any larger one already costs six. Any accounted repeat cut must touch the core. Literal q/B flank tests and A/B return tests find no affordable repeat extension or mixed-cycle closure.

The physical T3 wing test gives 15,910 paths from 194,620,038 numerical meets. Only two zero-rotor masks pass the union-of-eligible-rings test. Both fail exact completion. No rotor-bearing mask passes even union support.

Replay with `bash research/dot/verify-u24-marked-d5-lone.sh THIN46 BANK9 WORKDIR`, using the banks from the [marked short replay](verify-u24-marked-short.sh). This closes only the lone deficit-five case; a deficit-five component paired with another marked component is still open. It does not establish the overall minimum.
