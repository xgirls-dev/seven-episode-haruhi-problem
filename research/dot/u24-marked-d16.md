# Deficit 24 at 5,904 plays: no deficit-16 marked component

The core can spend charge at most `2*16 + 9 = 41`, so no heavy chain can occur. The complete thin whole-mask replay gives 22,517 spellings or 22,513 distinct bodies. The distinct counts at excess five through nine are 45, 140, 613, 4,267 and 17,448.

The [deficit-18 argument](u24-marked-d18.md) applies with exterior deficit eight. If there is only one component, the remaining margin is at most four, so there is no missed cut or nonrotor. A positive O/q-only cycle could fit only at deficit one or two, both excluded by the [small-cycle replay](verify-u24-small-q-cycles.js). Every repeat cut must touch the core: an affordable cut between pure A-chains has combined loss at most three and cannot give a singleton overlap. Both-flank cut and cycle tests at the literal states give no affordable q/B repeat and no A/B closure.

If there are two components, an odd second would cost at least four and leave an odd exterior costing two more. An even second can use deficit two, four, six or eight and excess three or four, giving 168 bodies from the short catalogue. There is at most one spare unit. A mixed-cycle closure fails at either core. A B repeat fails all 138 small-core neutral-neighbor tests and all 1,305 direct tests between cores; the larger core's exterior repeat cases were already eliminated. T3 joining with affordable pure transit gives 5,568 physical matches from 595,352 attempts, yielding 7,466 distinct oriented bodies. Both orientations are included for exterior-wing matching.

The combined T3 wing scan gives 74,191 physical paths from 717,929 numerical matches. The eligible-ring/rotor union leaves 233 K=0 and 28 K=1 profiles. All 261 fail exact completion without an undecided result.

Replay with `bash research/dot/verify-u24-marked-d16.sh THIN46 BANK9 SMALL_CORES WORKDIR` using the complete banks and `small.tsv` from the [marked short wrapper](verify-u24-marked-short.sh). With the [previous exclusions](u24-marked-d17.md), every surviving marked component at 5,904 plays and total deficit 24 now uses at most 15 deficit units. The overall minimum and other families remain open.
