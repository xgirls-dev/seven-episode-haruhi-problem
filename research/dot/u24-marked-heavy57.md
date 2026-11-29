# Deficit 24 at 5,904 plays: heavy whole-deficit marked cores

Consider a shortest candidate of 5,904 plays with deficit 24 whose marked component consumes all 24 units of deficit. The repeat-cut ledger permits the component charge at most 57. This check treats the branch in which some A-chain of that component has intrinsic charge at least 47. It does not address components with only lighter chains.

## Exact candidate census

There can be exactly one such heavy A-chain: two would cost at least 94, and intrinsic charges, seam charges and exposed end charges are all nonnegative in the discounted ledger. Its deficit is at least 11 since intrinsic charge is at most 4 plus four times its deficit. The two outward tails together therefore cost at most ten and spend at most 13 deficit units. Each tail is made up of chains of intrinsic charge at most ten; the complete thin bank contains all 224 eligible chain spellings. The endpoint-dependent tail census yields 387 normalized tails, including empties.

The necessary combined deficit and charge filters give 312 heavy center gates. The six first-strand ranges give 3,028,463 center spellings. Test each affordable tail pair at the center's actual states, removing only the literal merge at each q seam. Exactly 12 of the 29,026,173 compatible pairs are globally class-disjoint. An independent path replay confirms both deficit 24 and excess nine for every one of the 12. The heavy chain is used as the normalization anchor in this replay.

## Completion

Excess nine spends the full ledger margin. Thus there are no additional repeat cuts, no mixed cycles, no rotors, no positive long penalty, and no other positive loss. Any loose A-chain outside the core has deficit zero; the only eligible zero-loss shape is the neutral five-strand shape. The no-T4 wing verifier can use all five zero-deficit shapes and the zero margin automatically excludes the four positive-loss shapes. It finds 36 physical meets and 24 distinct class masks. Eighteen pass the enlarged ring-union test; the uncapped incidence-tree completion test rejects all 18. Thus no heavy whole-deficit marked component completes at 5,904 plays.

Replay with `bash research/dot/verify-u24-marked-heavy57.sh THIN46 BANK9 WORKDIR` using the complete banks specified in the [marked short replay](verify-u24-marked-short.sh). The proof and replay cover the heavy branch only, not the full deficit-24 case or the minimum.
