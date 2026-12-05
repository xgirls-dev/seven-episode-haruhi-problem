# Replayable conditioned sample for first-interior (4,42)

The [reachability pass](residual17-w102-315-interior-4-42.md) cannot settle every case in this fixed cost-137 slice. This sample certifies one additional original orbit, accounting for 128 placements within that slice. It does not close the pair or change the overall 5,901–5,905 interval.

For the selected orbit, the first two rows in reverse traversal are forced singletons. Each consumes its rotation class and changes the legal entry phases for the remaining chain. After both rows are removed, the residual has 400 classes, 72 rows, and two possible initial phases. The sample includes a compact single-row certificate for one phase and a compact paired-row certificate for the other. Both are required to exclude the original orbit.

For the paired certificate, any valid 72-row chain divides into 36 blocks of two consecutive rows. The internal join is an exact weight-three seam, and the two rows may not use the same rotation class. The checker enumerates such pairs by two methods and matches the exact set of signatures. A block with entry $q$ and exit $e$ must satisfy the scaled class-charge inequality $\sum_{c\;\mathrm{in\;block}}W_c+A_q+B_e\le P$. Internal seams between blocks require $B_e+A_{q'}\ge0$. Appropriate root and terminal potentials bound the two outside ends. Summing would force $\sum_c W_c+s+t\le36P$; the checked integer certificate has a strictly larger value.

## Replay without an optimizer

First generate `reach.json` using the two commands in the [reachability note](residual17-w102-315-interior-4-42.md#replay-the-reachability-exclusion), which also lists the expected input hashes. Then, from that scratch directory and with the same `root` variable set:

```sh
node "$root/residual17-w102-315-interior-4-42-verify-conditioned-sample.cjs" reach.json
```

The verifier obtains the original orbit from regenerated reach data, reconstructs both forced rows and all remaining roots, restores integer phase potentials from the checked-in weights, and then checks the exact inequalities. It rejects missing or extraneous root certificates. No optimizer or private archive is required for this sample. Deleting either required certificate makes the verifier fail.

## Progress checkpoint

The (4,42) case currently has 581,248 of its 736,000 normalized placements excluded by the combined checks. Of those, 547,968 are replayable with the prior reachability pass and another 128 with this sample; the other certified weights are not bundled here. The 154,752 remaining placements and every other scope outside this case are unaffected.
