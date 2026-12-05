# A direct 37-block certificate at first-interior (4,42)

This verifies one joint occupied-mask and left-boundary orbit of 128 normalized placements in the [fixed first-interior case](residual17-w102-315-interior-4-42.md). It is disjoint from the [conditioned sample](residual17-w102-315-interior-4-42-conditioned-sample.md) and from the reachability exclusions. It does not exclude the entire case or change the overall 5,901–5,905 interval.

Any valid full continuation here has 74 rows. Group consecutive rows into 37 disjoint pairs. The block catalogue includes each possible two-row choice with its exact weight-three join; the checker reconstructs that catalogue by literal walking and compares it against the indexed catalogue. It verifies an integer upper inequality for every block, nonnegative contributions at every admissible between-block seam, and inequalities for all allowed starts and ends. Summing along a putative continuation bounds the required class weights plus the start and end constants above by 37 times the scale: each required class occurs once, and the seam contributions are nonnegative. The audited integer sum is 37,328,584, strictly greater than the threshold 37,000,111. No forced opening or root split is assumed. The checker uses no optimizer.

From the repository root, run the geometry and reachability commands in the [first-interior note](residual17-w102-315-interior-4-42.md#replay-the-reachability-exclusion). In that same temporary directory, run:

```sh
node "$root/residual17-w102-315-interior-4-42-verify-direct-pair-sample.cjs" reach.json
```

Expected: 128 normalized placements, 103,770 block rows, 9,942 seams, integer value 37,328,584 and threshold 37,000,111. The existing conditioned replay still accepts its original sample.
