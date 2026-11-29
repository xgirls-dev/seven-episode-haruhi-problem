# Deficit 24 at 5,904 plays: no lone cheap deficit-2 core with a missed repeat cut

The [deficit-three cutoff](u24-marked-d3-pair.md) leaves marked components of deficit at most two. This replay treats a sole deficit-two component of excess three, of which the thin census gives four forms. As in the [deficit-four case](u24-marked-d4-missed-repeat.md), a missed repeat uses the full six-unit margin: one repeat unit plus five surcharge. No other exterior loss is possible. The open path contains the core and neutral A-chains of combined deficit 22, joined by T3 seams.

The search permits **at most one** repeated rotation-class slot on the path, since the repeat might occur only when assigning rings. It tracks the actual wing phases and masks, charges overlap with the core and prior wing, and checks the between-wing intersection at the meet. A class seen in both wings and the core already costs two from the individual wing charges, so saturating the test at two never excludes a legal one-repeat path.

There are 2,790 zero-repeat and 1,610 one-repeat wing states. There are no zero-repeat budget-compatible meets before the between-wing check. All 22,072 one-repeat candidate joins have a further overlap and fail. The independent repeat-disabled native transfer also finds no budget-compatible meet. With no open path, there is no ring completion.

Replay with `bash research/dot/verify-u24-marked-d2-missed-repeat.sh THIN46 BANK9 WORKDIR`, using the banks from the [marked short replay](verify-u24-marked-short.sh). This only excludes the lone cheap deficit-two case with a missed repeat cut. Other deficit-two forms and cases, smaller or unmarked cases, higher total deficits, and the minimum remain open.
