# Deficit 24 at 5,904 plays: no lone cheap deficit-4 core with a nonrotor

A sole deficit-four marked core of excess three leaves six units of margin. A nonrotor A-only cycle costs at least five in loss plus one in cycle count, so it must be unique, have loss five, and use all six units. There is no repeat, rotor, mixed cycle, or positive long penalty. The other exterior A-chains are neutral, and all other cycles are ordinary rings.

The [nonrotor census](verify-u24-nonrotor.js) gives four loss-five spellings, all of deficit eight. The open path must therefore use neutral exterior chains with total deficit 12. Enumerating literal T3 wings gives 16,495 budget-compatible meets; 64 have disjoint wings, leaving 46 distinct open path masks. This matches the independent open path count at exterior deficit 12 in the [missed-cycle replay](u24-marked-d4-missed-cycle.md).

The four cycle spellings and 5,040 relative relabelings give 1,260 distinct masks. Of all open-path/nonrotor pairs, 40 meet in at most one rotation class. In the incidence tree, a ring can meet each disjoint fixed piece at most once, or their merged mask at most once if they touch. In all 40 cases at least one class is missing even from the enlarged union of all individually eligible rings. None can be completed.

Replay with `bash research/dot/verify-u24-marked-d4-nonrotor.sh THIN46 BANK9 WORKDIR`, using the full banks from the [marked short replay](verify-u24-marked-short.sh). This rules out only the nonrotor case for a lone cheap deficit-four core. Fully accounted cases and pairings remain open, as does the overall minimum.
