# Four endpoint exclusions in the W102 even 3 + 15 profile

This is the fixed nonborrowed, open kernel with nine weight-four links, ten chains, 48 holes, and 128 rows. Two even-hole chains have shortfalls 3 and 15, where shortfall is 5+2h minus the chain's rows. The other eight are saturated. The shortfall-15 chain is at an endpoint; orient it to the beginning by sequence reversal. This note covers only these four pairs of (shortfall-3 holes, shortfall-15 holes):

| Holes | Normalized exteriors | Distinct masks | Certified row bounds | Unreachable class |
|---|---:|---:|---:|---:|
| 0, 30 | 16 | 2 | 2 | 0 |
| 4, 30 | 32 | 4 | 4 | 0 |
| 6, 28 | 40 | 8 | 8 | 0 |
| 10, 28 | 160 | 9 | 8 | 1 |

## Exterior enumeration

Remove the shortfall-15 chain temporarily and normalize the first block of the remaining nine-chain exterior to 0123456. Construct all its saturated and shortfall-3 templates from exact weight-three links between rows and weight-two steps within rows. There are 3 saturated and 81 shortfall-3 templates. Test every legal weight-four seam between chosen templates and reject any repeated class. The shape totals and [existing interval caps](defect17-sequence-cap-overlay.md), including the [checked budget-six caps](defect17-shortfall-budget6.md), are necessary conditions. At the leaf apply the same cap to each interval beginning at the hypothetical shortfall-15 chain. Two scans agree on every resulting mask and its multiplicity.

## Certificate for an exterior mask

The removed chain would have to cover precisely the unused classes. Start at its last block and trace backwards. The fixed exterior entry gives 24 possible starting phases: the last block exit must have exact weight four into that entry. Traverse predecessors of weight-two row steps and of exact weight-three links, restricting to unused classes. If an unused class cannot be reached in any phase, the complement is impossible.

Otherwise consider every possible backwards row beginning at an allowed initial phase or after a reachable weight-three predecessor. Each is a prefix of a distinct-class reachable weight-two run of length at most six. The checker constructs nonnegative integer weights on the unused classes. It checks every possible row's weight is at most 60, then checks the sum over the complement is greater than 60 times the required number of rows. An actual chain's rows partition those classes, which would contradict the checked inequality. This proves an exclusion even though the row catalogue permits incompatible phases and ignores the ordering of rows. The verifier checks every inequality after generating weights; it does not rely on the greedy weights being optimal.

```sh
node research/dot/verify-residual17-w102-nine-link-315-endpoint-cells.js capD.txt
```

Use [Halfar's pinned capD.txt](https://github.com/jhalfar/superpermutations/blob/f6716b9c35e868cc971fa0cac030f60aab942837/proofs/n7_5901/table/capD.txt). The verifier checks this blob, the pinned overlay, and the budget-six file. Other endpoint hole pairs and all interior positions remain open in this profile. The unrestricted range is still 5,901–5,905.
