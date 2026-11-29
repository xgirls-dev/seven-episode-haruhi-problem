# Deficit 24 at 5,904 plays: no lone cheap deficit-2 core with a nonrotor

A lone deficit-two marked core of excess three leaves six units. As in the [deficit-four replay](u24-marked-d4-nonrotor.md), an A-only nonrotor costs one cycle unit and at least five loss. It must be unique, have loss five, and use the entire remainder. There is no repeat loss, rotor, mixed cycle, or positive long penalty. All remaining exterior A-chains are neutral and the other cycles are ordinary rings.

The [nonrotor census](verify-u24-nonrotor.js) gives four loss-five A-only cycle spellings, all with deficit eight. Outside the core and cycle, the neutral open-path wings therefore have combined deficit 14. Literal T3 growth yields eight budget-compatible joins, all with disjoint wings and distinct masks. The count agrees with the [independent missed-cycle replay](u24-marked-d2-missed-cycle.md) at that open-path deficit.

The four spellings under all 5,040 alphabet relabelings give 1,260 distinct cycle masks. Each of the 10,080 path/cycle pairs shares at least two required rotation classes. The fixed pieces may share at most one in the incidence tree, so no pair reaches ordinary-ring assignment.

Replay with `bash research/dot/verify-u24-marked-d2-nonrotor.sh THIN46 BANK9 WORKDIR` using the complete banks from the [marked short replay](verify-u24-marked-short.sh). This excludes only the nonrotor case for a lone cheap deficit-two core. The ordinary lone case, paired cases, and overall minimum remain open.
