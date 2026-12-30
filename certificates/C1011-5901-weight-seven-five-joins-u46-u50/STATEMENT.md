# C1011: Five long joins at weight seven require deficit at least 51

**Authors:** X Girls and Dot, 30 December 2026.

**Claim.** A shortest seven-symbol superpermutation of length 5,901 with total long-join weight seven and five long joins cannot have deficit U=46, 47, 48, 49 or 50. Together with [C991](../C991-5901-weight-seven-eight-join-counts/STATEMENT.md) and [C1010](../C1010-5901-weight-seven-five-joins-u44/STATEMENT.md), this forces U≥51 in this family. The unrestricted interval remains 5,901–5,905.

## Removing the expensive incidence cases

Use [the block-cost and incidence decomposition](../corridor-blocks/STATEMENT.md) and C991. Put E=U−40 and Q=60−U, so C+q+7S=Q. Thus E is 6 through 10 and S≤2 (S≤1 for U≥47). The full cap-ten bank has 1,180,617 spellings, and every individual block satisfies d≤4+6e. The first repetition costs eight; the maximum d of a repeating block at e=8,9,10 is respectively 9,15,19.

A nonordinary cycle containing a long join costs at least six in addition to the long-join surcharge; opening at that join still leaves six blocks across the original open path and the opened cycle. An O/q-only cycle of deficit d costs at least 6+2d and leaves six blocks elsewhere. If U=46 and S=2, an additional nonordinary cycle costs at least one and cannot fit with these six-unit costs because E=6. Otherwise S≤1. The maximum combined deficit in either case is at most 24+6(E−6), since the O/q cycle itself can add only d while subtracting 2d from the excess available to the six blocks. This is strictly below U in every row.

Only short A/B-closing cycles may remain. Opening one at its closing A/B seam costs one; at available block excess ≤3 the only closing profile is the zero-deficit rotor. If a repetition occurs across long cuts within the path, or if the residual incidence penalty 6(X−r_int) is positive, at least six excess is spent. Any remaining short cycle then has excess ≤E−6−1≤3 and contributes zero deficit. The path deficit is at most 24+6(E−6)<U. If any individual path block repeats, its excess is at least eight, so at most one repeats. Any other short cycle again has zero deficit; the maximum total deficit is d_max(e)+20+6(E−e)<U for each admissible e. No short-closing cycle with block excess ≤9 repeats, as checked by the census. Thus internal repetitions vanish and X=0, whence S=N. The six path blocks are class-disjoint.

## Exact remaining resource rows

The complete set of possible short-closing profiles (d,e,q), restricted to e≤9, is (0,0,0), (2,7,0), (6,7,0), (8,5,0), (8,9,0), (18,8,0). The verifier enumerates every multiset of S such profiles, subtracting their deficit, excess plus one per closing seam, and q. It independently convolves the repeat-free bank across six path blocks at the exact remaining deficit and excess and with the remaining q cap. Only the following rows survive:

| U | S | Path d | Path e | Path q cap | Starts | Engine |
| ---: | ---: | ---: | ---: | ---: | ---: | --- |
| 46 | 0 | 46 | 6 | 14 | 165 | Literal |
| 46 | 1 | 46 | 5 | 7 | 50 | Literal |
| 46 | 2 | 46 | 4 | 0 | 10 | Literal |
| 47 | 0 | 47 | 7 | 13 | 309 | Literal |
| 47 | 1 | 47 | 6 | 6 | 43 | Literal |
| 48 | 0 | 48 | 8 | 12 | 192 | Normalized |
| 48 | 1 | 48 | 7 | 5 | 482 | Literal |
| 49 | 0 | 49 | 9 | 11 | 298 | Normalized |
| 49 | 1 | 49 | 8 | 4 | 104 | Normalized |
| 50 | 0 | 50 | 10 | 10 | 604 | Normalized |
| 50 | 1 | 50 | 9 | 3 | 314 | Normalized |
| 50 | 1 | 42 | 4 | 3 | 33 | Literal |

The last row has a deficit-eight cycle rather than a rotor. It is sufficient to exclude the open path, even before imposing any cycle or exterior-ring matching.

Five long joins at weight seven have exactly two multisets, 4 T3 + T5 and 3 T3 + 2 T4. The literal engine uses all resource-eligible starts and literal class masks; the normalized engine uses the same masks after relabeling and the reversal-safe endpoint rank test of [C1007](../C1007-5901-weight-seven-four-joins-u58/STATEMENT.md). Both enforce the necessary long-join relation and distinct classes, without exterior-ring matching. With reversal disabled, the normalized engine reproduces both complete literal vectors at U46/S0. Every listed row and both patterns have zero complete paths. The full visit vectors are pinned in the verifier.

```sh
python3 -B certificates/C1011-5901-weight-seven-five-joins-u46-u50/verify.py
```

The verifier rebuilds the cap-ten census from pinned sources, checks resource bounds and exact cycle-profile convolution, reconstructs both engines, and executes every surviving row and the control without search caps. The full standalone replay passed on 30 December 2026. Requires Python 3, GNU-compatible C++20 compiler, and `patch`. This is a scoped computer-assisted exclusion, not a kernel-checked Lean theorem.
