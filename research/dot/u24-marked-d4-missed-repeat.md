# Deficit 24 at 5,904 plays: no lone cheap deficit-4 core with a missed repeat cut

Only ten deficit-four core forms of excess three remain after the [high-excess cutoff](u24-marked-d4-high-pair.md). As in the [deficit-six case](u24-marked-d6-missed-repeat.md), a missed repeat costs one repeat unit plus a surcharge of five. This consumes the six-unit margin, so all exterior A-chains are neutral and there is no rotor, nonrotor, mixed cycle or positive long penalty. The open path has the core and neutral A-chains of combined deficit 20, separated by T3 joins.

The literal wing transfer allows at most one repeated rotation-class slot on the open path; a repeat might occur only when rings are attached, so zero must be allowed. For each end it tracks the actual phase, chosen class mask, and overlap with the core and current wing. At the meet it adds the between-wing overlap, with counts saturated at two. A class seen in both wings and already in the core costs at least two from the individual wing charges alone; rejecting such a meet cannot remove a legal one-repeat path.

There are 2,426 zero-repeat and 1,034 one-repeat half-states. The numerical meet counts before testing the between-wing intersection are 258 and 1,388, respectively. **None** of these 1,646 candidate joins fits within the one-repeat allowance. The independent native repeat-disabled census agrees on the 258 numerical meets and zero physical joins. With no open path, there is no ring completion.

Replay with `bash research/dot/verify-u24-marked-d4-missed-repeat.sh THIN46 BANK9 WORKDIR` using the banks from the [marked short replay](verify-u24-marked-short.sh). This excludes only the missed-repeat case for a lone cheap deficit-four core; the other cheap cases and the overall minimum remain open.
