# Deficit 24 at 5,904 plays: no lone cheap deficit-4 core with every cut accounted

This treats the ten excess-three forms with a single marked core, all repeat and mixed-cycle cuts accounted, and no nonrotor. The [deficit-six accounted proof](u24-marked-d6-low-accounted.md) applies at exterior deficit 20: the six-unit margin cannot pay for a positive-deficit ordinary/q-only cycle, by the [closure check through deficit three](verify-u24-small-q-cycles.js). An affordable repeat cut must touch the marked core, and an accounted mixed cycle must contain it without a T3 seam.

The literal end scan finds no affordable mixed closure. It retains six single-repeat bodies: four with no remaining margin and two with one. These give 10,317 numerical exterior meets and **none** is physical. No affordable two-repeat body occurs.

The zero-repeat T3 transfer uses the complete 4,072-shape bank and checks 593,054,037 numerical meets, of which 19,557 are physical. It permits five or six rotors but neither count occurs. Deduplicating by rotor count and mask across eight shards gives 25 union-supported masks, all at zero rotors. Exact ordinary-ring completion rejects every one.

Replay with `bash research/dot/verify-u24-marked-d4-low-accounted.sh THIN46 BANK9 WORKDIR` using the full banks from the [marked short replay](verify-u24-marked-short.sh). Together with the [missed-repeat](u24-marked-d4-missed-repeat.md), [missed-cycle](u24-marked-d4-missed-cycle.md), and [nonrotor](u24-marked-d4-nonrotor.md) replays, this excludes every lone cheap deficit-four core at this boundary. The paired case remains open; the overall minimum is not proved.
