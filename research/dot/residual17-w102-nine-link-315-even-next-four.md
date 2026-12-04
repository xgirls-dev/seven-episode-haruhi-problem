# Four endpoint pairs excluded in the W102 nine-link 3+15 slice

The verifier closes the following four supported pairs of hole counts in the fixed cost-137, W102/V35, H48/R128, one-open-nonborrowed, nine-link branch with even shortfalls 3+15 and eight saturated chains. It applies only when the heavy chain is at an endpoint, normalized to the first end by reversal.

| Hole pair | Legal exteriors | Raw masks | Orbit masks | Unreachable | Boundary dual | Phase-flow dual |
|---|---:|---:|---:|---:|---:|---:|
| (6,36) | 4,864 | 203 | 122 | 31 | 85 | 6 |
| (2,36) | 6,240 | 543 | 366 | 33 | 310 | 23 |
| (4,40) | 7,168 | 210 | 112 | 38 | 34 | 40 |
| (0,36) | 7,584 | 579 | 394 | 32 | 293 | 69 |

Together with earlier certificates, 31 of 38 supported endpoint pairs in this slice are excluded. Seven endpoint pairs remain. This does not address the heavy-interior positions and does not change the overall 5,901–5,905 interval.

The replay independently checks literal and bitmask geometry and requires identical mask multiplicities. It recomputes the 24-symbol relabeling orbits. The phase-flow payload stores exact class weights, row-budget scale, and endpoint bounds, but no phase potentials. The verifier reconstructs the potentials as integer difference constraints, then separately checks the allowed rows, seams, and endpoints and verifies that the sum strictly exceeds the scaled row budget. A reconstruction cap is a hard error, not an exclusion. The replay includes a deliberately invalid terminal bound as a rejection check. No floating-point solver is required.

From the repository root, run:

```sh
node research/dot/verify-residual17-w102-nine-link-315-even-next-four.js /path/to/capD.txt
```

The external Halfar cap table and repository inputs are pinned by Git blob hash. The certificate archive is checksum-verified before parsing.

