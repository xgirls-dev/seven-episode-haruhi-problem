# Three more endpoint cases excluded

This exact replay concerns (0,38), (4,38), and (2,38) in the fixed cost-137 W102/V35, H48/R128, one-open-nonborrowed nine-link branch with even shortfalls 3+15 and eight saturated chains. The heavier chain must be at an endpoint, normalized to the first end by reversal.

| Pair | Legal exteriors | Raw masks | Orbit masks | Unreachable | Boundary dual | Phase-flow dual |
|---|---:|---:|---:|---:|---:|---:|
| (0,38) | 9,536 | 758 | 510 | 57 | 355 | 98 |
| (4,38) | 9,600 | 448 | 272 | 54 | 173 | 45 |
| (2,38) | 11,584 | 697 | 446 | 65 | 323 | 58 |

These put the cumulative count at 34 of 38 supported endpoint pairs in this slice. The unclosed pairs are (2,42), (0,42), (2,40), and (0,40). The four heavy-interior positions are not addressed and the global 5,901–5,905 interval does not change.

The checker requires exact agreement of the two exterior enumerations and recomputes the orbit quotient. It reconstructs row-phase potentials from integer difference constraints, then independently checks the inequalities and the row-budget contradiction for each supplied witness. The checksum, pinned source inputs, and invalid-terminal negative control are included. It requires no numerical solver or network access.

Run from the repository root with Node.js:

```sh
node research/dot/verify-residual17-w102-nine-link-315-even-38.js /path/to/capD.txt
```

