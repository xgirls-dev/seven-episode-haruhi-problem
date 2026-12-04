# Endpoint (2,42): exact exclusion

This result covers the fixed cost-137 W102/V35, H48/R128, one-open-nonborrowed nine-link case with even marked shortfalls 3+15 and eight saturated chains. The heavier chain is assumed to lie at an endpoint, oriented to the first end by reversal. The prior [34 endpoint exclusions](residual17-w102-nine-link-315-even-38.md) describe that same scope.

| Hole pair | Legal exterior placements | Distinct masks | Symmetry representatives | Row limit |
|---|---:|---:|---:|---:|
| (2,42) | 12,416 | 362 | 194 | 74 |

Both literal and bit-based exterior enumerations give the same multiplicities. Of 194 base masks, 90 are excluded by reachability, 64 by an exact boundary dual, and 30 by an exact phase-flow dual. The other ten close after conditioning on up to four initial reverse rows.

At a conditioning step, enumerate every legal first row in the residual graph, remove the new classes it uses, replace the allowed roots by legal reverse seams from its last phase, and decrease the budget by one. A phase certificate puts signed weights on each remaining class and potentials on the start and end phase of each legal row. Row inequalities charge at most the scale per row, and seams contribute nonnegative sums of potentials. Summing the row inequalities along an exact cover gives an upper bound on the total class weight plus the start and terminal allowances. A strictly larger certified total than the scale times the budget is impossible. Integer potentials are reconstructed from difference constraints before rechecking all inequalities. Three aliases reuse certificates only after checking the full blocked mask, roots, and budget are identical.

The recursive replay visits 154 conditioned records, and uses 108 reachability checks, 64 boundary duals, 152 phase duals, 21 splits (including base masks), and three aliases. Removing a required branch or corrupting a terminal allowance causes replay to fail.

## Replay

From the repository root with Node.js:

```sh
cd research/dot
node collect-residual17-w102-nine-link-315-even-2-42.cjs residual17-w102-nine-link-315-even-2-42-capD.txt '{"2,42":12416}'
node verify-residual17-w102-nine-link-315-even-2-42.cjs input.json residual17-w102-nine-link-315-even-2-42.json.gz
```

The collector writes `input.json` and checks the exact Git blob IDs of the included cap table and the two existing overlay and budget tables. The gzip certificate SHA-256 is `117bd66ce3a744c2aabcf4655dcb436d3318024c5e012b66d91b9104a03736a2`. Replay needs no numerical solver or network access.

This excludes 35 of 38 supported endpoint pairs in the stated slice. Pairs (0,42), (2,40), and (0,40) remain unclosed here. Interior placements of the heavier chain are not covered. The overall 5,901–5,905 interval is unchanged.
