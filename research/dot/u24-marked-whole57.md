# Deficit 24 at 5,904 plays: no whole-deficit marked component

This closes the case in which one surviving special component uses all 24 deficit units. It completes the lighter branch alongside the [heavy replay](verify-u24-marked-heavy57.sh). The long-jump branch was already excluded; here all remaining wing joins are T3. This is a conditional exclusion, not an optimality proof.

## Complete component census

The repeat-cut ledger gives charge at most 57. If all A-chain intrinsic charges are at most 46, the complete thin bank through deficit 23 suffices. At chain deficit 24 an intrinsic charge at most 46 would require loss at most eight. The full loss-nine bank has 109 such low-loss spellings, none with intrinsic charge at most 46.

The charge of any physical special subcomponent is at least twice its deficit by the earlier ledger results, and an A-only component satisfies the same inequality by nonnegative loss. Cutting out an individual chain restores at most two rebates of at most five each, so any chain in a feasible whole-deficit component has loss at most 19. Similarly, a prefix of deficit u and open-end charge v can occur only if
`v + W(last) + 2*(24-u) - 5 <= 57`,
where `W(last)` restores the prefix's exposed endpoint charge. Appending the normalized suffix can recover at most one five-unit rebate. Reversal gives the same necessity on the suffix states. These filters preserve all prefixes and suffixes of every feasible physical component; the resulting relaxed transfer is only used at the full target deficit.

The adjacent-mask transfer groups destinations by deficit and both endpoint weights. The bound gives a charge cap for each group, so the scan can stop at its first larger charge. At deficit 24 the subsequent exact whole-mask scan retains 604 thin spellings: 12 of excess seven, 70 of excess eight, and 522 of excess nine. The independently replayed heavy catalogue adds 12 more of excess nine. All 616 have distinct normalized bodies in this replay.

## Cuts and completion

The component spends at least seven of the nine excess units. No missed cycle or repeat cut can fit, and no nonrotor cycle fits. Hence at most two units remain for initial mixed-cycle cuts, repeat cuts, wing loss, and rotors. Any repeat cut must touch the component: if both sides were unmarked A-chains, the earlier low-loss pair exclusion rules out their required singleton repeat. A mixed cycle must also contain this sole component. After its accounted initial A/B cut, a cycle without the component would need a forbidden repeat cut between A-chains or a single B on a cycle of O/A moves, which cannot return the omitted symbol. There is therefore at most one mixed cycle. It has no T3 seam, since the normalization cuts such a cycle at a long seam rather than taking the accounted A/B cut.

Test each cut that fits the budget at the raw end states against all five deficit-zero A-chain spellings. A B repeat costs one unit, and a q repeat costs two, with the trivial q merge not counted as the singleton repeat. Two cuts, if present, are B and on opposite flanks; intersections between both extensions outside the original core would overrun the repeat budget. Test literal A or B closure for every prospective mixed body. No repeat extension or mixed closure occurs.

The 616 open bodies give 3,616 budget-compatible T3-wing joins, of which 3,200 are physical. The eligible-ring/rotor union leaves 324 profiles at zero rotors, 76 at one, and eight at two. The exact incidence-tree completion test rejects all 408 with no ordinary search limit. Thus a single surviving special component at 5,904 plays and deficit 24 must spend fewer than 24 deficit units. Other marked budgets and the unmarked zero-rotor case remain open.

## Replay

First produce `hits.tsv` with the [heavy wrapper](verify-u24-marked-heavy57.sh). Then run `bash research/dot/verify-u24-marked-whole57.sh THIN46 BANK9 HEAVY_HITS WORKDIR` with the same full thin and loss-nine banks. The wrapper checks the spelling and support hashes, the cut counts, and all exact statuses.
