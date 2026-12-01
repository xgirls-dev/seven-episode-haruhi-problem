# Endpoint row trimming constrains exact cost-137 kernels

This is a geometric necessary condition on an open, nonborrowed retained sequence, independent of the missing-class completion. It uses the pinned capD table and [already verified sequence-value caps](defect17-sequence-cap-overlay.md), not a new numerical bound.

Let a real sequence have s weight-four links, H holes, R rows and retained value 35, where value is `R−H−5s`. Suppose its first or last chain has more than one row. Delete the entire outermost row of that chain, and let x be that row's holes (its length is `6−x`). The affected chain survives; all inter-chain joins remain exactly where they were. On a left deletion renormalize the new first entry. The shorter sequence is still a valid open sequence with no repeated circular classes. Its parameters are

- the same link count s,
- holes H−x,
- rows R−1,
- value `34+x`.

Therefore x is impossible if the known cap at (s,H−x) is less than `34+x`. The same argument applies at either physical end. It must not be used to remove a whole single-row endpoint chain while holding s fixed.

| Links | Original holes | Weight | Impossible outer holes for an endpoint chain with at least two rows |
| ---: | ---: | ---: | --- |
| 8 | 36 | 84 | 3, 4, 5 |
| 8 | 37 | 85 | 4, 5 |
| 9 | 36 | 90 | 3, 4, 5 |
| 9 | 37 | 91 | 4, 5 |
| 10 | 36 | 96 | 1, 2, 3, 4, 5 |
| 10 | 37 | 97 | 2, 3, 4, 5 |

In particular a W96 ten-link, value-35 kernel must start and end at complete **six-block rows** whenever its endpoint chains are not single-row. A single-row chain has shortfall `4+2h`, so it cannot occur at either end in the [three remaining W96 quotas](residual17-w96-even-four-mixed.md), whose marks have shortfall at most two. Thus the complete-row condition is unconditional for their endpoint pairs. At W90, nine links and 36 holes, the corresponding bound for these quotas is at least **four** blocks at each end. Do not use the stronger W96 condition to prune a W90 prefix that has only the weaker requirement.

For W97, ten links and 37 holes, every multirow endpoint chain starts or ends with at least five blocks. If it has exactly five at the relevant end, deleting that row gives a W96 sequence of the same value. Its affected chain changes from (h,d) to (h−1,d−1), flipping its hole parity; the other typed shortfalls stay fixed. A proof for the corresponding trimmed W96 quota therefore also excludes this specific W97 boundary. Without such a proof, the five-block case is not excluded by this argument.

## Replay

```sh
node research/dot/verify-residual17-terminal-row-trim.js capD.txt
```

The verifier checks both pinned blobs, all 36 numeric comparisons above, and 20,674 left/right trimmings of literal multirow chains from 10,339 normalized templates. On each, it reconstructs row boundaries via the exact weight-two orbit, audits the shortfall identity and compares distinct class counts. This checks the boundary calculation, not all the unresolved geometries.
