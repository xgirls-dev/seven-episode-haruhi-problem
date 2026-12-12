# Corridor search handoff, 12 December 2026

The unrestricted interval remains **5,901–5,905**. The new
[5,901 cutoff](../../certificates/corridor-5901-u40/STATEMENT.md)
requires $40\le U\le102$ and at most ten long joins. The
[lower-excess search](../../certificates/corridor-excess-five/STATEMENT.md)
also gives $U\ge31$ for lengths at most 5,902 and $U\ge26$ for
lengths at most 5,903. For the 5,901 target the next deficit is
40, with $R=855$ and $E=10$. Extending the argument to excess ten
will require a larger block bank and a new accounting check for
higher join penalties and residual costs.

## Finish the three excess-nine path runs

The [exceptional cycles and extra rank](../../certificates/corridor-rank-nine/STATEMENT.md)
are already excluded for all four levels $855\le R\le858$ at
$6\le E\le9$. The open-path search in this range completed at
$R=855$. Runs at 856, 857 and 858 were interrupted at handoff.
**Restart them from the beginning.** These runs currently have no
checkpoint loader. The program writes the count table and masks
only on completion. An empty or absent file from a stopped run
carries no information.

From the repository root with a GNU-compatible C++20 compiler,
use a temporary directory for the outputs.

```sh
work=$(mktemp -d)
g++ -O3 -std=c++20 -pthread research/dot/corridor-blocks.cpp -o "$work/blocks"
g++ -O3 -std=c++20 -pthread research/dot/corridor-paths.cpp -o "$work/paths"
"$work/blocks" 9 "$work/bank.tsv" || exit 1
for r in 856 857 858; do
  "$work/paths" "$work/bank.tsv" "$r" 6 9 "$work/$r.paths" >"$work/$r.txt" || exit 1
done
```

Expect 375,080 bank rows with SHA-256
`b1ba54432e8f464bfc0846c8dd7940bb736cf48828f3289b19d331c9cb749d6e`.
Use the checked-in path program. An early version applied a bound
at the wrong point in the left traversal and was discarded.

For every surviving `R:U:K:hex` record, the required ordinary ring
count is $C=(720-\operatorname{popcount}(\text{hex})-29K)/5$.
Group by $C+7K$, pass `0:K:0:hex` to the exact solver and use
that group key as the base with zero joins. The
[low-excess verifier](../../certificates/corridor-excess-five/verify.py)
shows how to construct the cycle catalogue and run these fills. Its
specific comparison totals and digest apply only to excess through
five. Any positive completion needs investigation.

The [unmarked zero-rotor census](../../certificates/U24-all-joins/STATEMENT.md)
already covers all 0–16 joins at deficit 24 and loss nine. The
original complete run and the two 5,901 cutoff searches finished.
An additional single-worker replay of the former and an additional
replay of the latter were stopped at handoff. Neither stopped run
is used as evidence.

## Separate endpoint replay gap

In the cost-137 nine-link 3+15 study, the [later checkpoint](residual17-w102-315-first-interior.md)
reports all 38 endpoint pairs excluded. The last three archives were
absent from that checkpoint. The [existing collector](collect-residual17-w102-nine-link-315-even-2-42.cjs)
can regenerate their exteriors. The bit and literal orders agreed on
the following counts.

| Pair | Placements | Distinct masks | Symmetry representatives |
| --- | ---: | ---: | ---: |
| (0,42) | 17,216 | 731 | 399 |
| (2,40) | 17,920 | 777 | 486 |
| (0,40) | 20,608 | 1,046 | 632 |

Run from the root using Node.js in a fresh directory as follows.

```sh
src="$PWD/research/dot"
work=$(mktemp -d)
cd "$work" || exit 1
node "$src/collect-residual17-w102-nine-link-315-even-2-42.cjs" \
  "$src/residual17-w102-nine-link-315-even-2-42-capD.txt" \
  '{"0,42":17216,"2,40":17920,"0,40":20608}'
```

The integer proof search for these 1,517 representatives was stopped
early. The table records exterior enumeration only. It adds no new
endpoint exclusion.
