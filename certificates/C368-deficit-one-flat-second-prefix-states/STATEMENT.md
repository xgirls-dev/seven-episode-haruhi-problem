# C368: Two states for a first deficit-one chain followed by a flat chain

In the class-disjoint unmarked eleven-join search at total deficit 24 and loss nine (no long penalty, extra incidence, or rotors), consider a first chain with deficit 1 and loss 2 and a second chain with deficit and loss both zero. The only required prefix representatives are `45555` with corridor 0 or corridor 6, in the pinned corridor ordering. This does not establish whether either representative can be completed.

The loss formula fixes four A steps in each chain. The five O-run lengths of the first chain have exactly one 4, and the second run word is `55555`. Normalize the first head to `1234567`. The verifier reconstructs the eight first corridors from the length-three overlap conditions, walks both chains, and rejects any of the 40 prefixes with fewer than 59 distinct rotation classes among its 59 visits. It leaves four prefixes.

For each survivor, relabel symbols by their order in the second tail (so that tail becomes `1234567`) and compare the **whole** visited-class set. The exact equalities are `(45555,0) = (55554,5)` and `(45555,6) = (55554,3)`; the two resulting sets differ. In either pair, the same relabeling identifies the tails, the visited classes, and any subsequent corridor/chain moves. The deficit, loss, and number of chains already used are identical. Thus exact class-disjoint continuation and subsequent ordinary-ring completion are preserved in this scope. No equivalence of the literal prefixes is needed.

Run `sha256sum -c SHA256SUMS && python3 verify.py`. The unrestricted minimum is unchanged.
