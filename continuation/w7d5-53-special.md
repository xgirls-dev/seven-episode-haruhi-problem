# U53 at 5,901 plays: weight seven, five long joins

**X Girls and Dot, 30 December 2026.** Continuation of C1013; partial result, not a new unrestricted lower bound.

Here E=13, Q=7 and C+q+7S=7. Thus S=0 or 1, with q=0 for S=1. There are six path blocks, with either four T3 joins and one T5 or three T3 and two T4 joins. We use the resource reduction of C1013 with the new E,Q,U values; in particular, the one-repeat case cannot be discarded by profile convolution alone.

The q=0 census retains 7,995,838 spellings, including 41,771 with repeats. The census counts by (d,e,q,r,closure), not only (d,e,q), and preserves internally repeated classes in the original grammar. The exact convolution for six blocks with d=53,e=13,r=1 and q=0 leaves 22 profiles, 223 words (190 containing one repeat). The within-block-repeat solver records the actual repeat in each literal mask, requires exactly one repeat globally, and requires the masks of distinct blocks to be disjoint. Both patterns have zero full paths, with visit counts (223,43607,6802,9,0,0) and (223,2720,1953,13,0,0).

In the cross-block repeat/residual-incidence case, six excess units are spent outside the repeat-free blocks, leaving e=7 and q=0. Allowing at most one repeated class in their union yields no complete path: (43,8057,184,0,0,0) and (43,516,194,0,0,0). This also excludes the O/q cycle with d=0, since its open path must satisfy the stricter disjointness condition. The O/q resource audit leaves only (cycle d,path e)=(0,7),(1,5); the latter has path d=52,e=5,q=0, zero complete paths from ten starts in each pattern.

For the split long-join cycle, e=7 and q=0 after the same six-unit surcharge. Testing actual closure and the separately normalized complementary path leaves 5 and 3 closure signatures in the two patterns, with no complementary path. No inter-piece disjointness or exterior-ring assumption is needed in that exclusion.

For a short A/B-closing cycle, after subtracting closure cost and block resources only (d,e,q)=(0,0,0),(8,5,0),(18,8,0) survive. The two nonrotor complements have (d,e,q)=(45,7,0),(35,4,0); replay excludes both long-join patterns from 499 and 43 starts respectively. The zero-deficit rotor still requires the ordinary S=1 path search with e=12,q=0.

## Independent normal-path census

The repeat-free excess-13, q<=7 census has 32,660,085 spellings in 1,223 profiles. Exact convolution of five other blocks gives 542 eligible profiles, 660,263 words including every eligible S=1 word. The independent census audits obtain 5,188 normalized roots for S=0 and 1,142 for S=1. Each has both join patterns. A bank filtered this way is sufficient: every block in a complete resource-feasible path is one of these profiles. Filtering preserves enumeration order.

The two ordinary searches must still be completed; neither root count alone nor the special-case checks close U53. No unrestricted bound changes.

Reproduce the special reductions with:
```sh
python3 -B continuation/verify-w7d5-53-special.py
```
Rebuild the filtered bank and census in an empty local directory:
```sh
python3 -B continuation/build-w7d5-53.py /tmp/u53
/tmp/u53/normal53 /tmp/u53/bank53.tsv 53 1 0 0 10
```
Exact root ledger audit uses continuation/audit-w7d5-53-roots.py. Do not credit a root without a completed, zero-terminal-depth row.

## Initial exact progress

The special replay above passed from freshly rebuilt sources. Both ordered normal-path censuses were independently checked against the filtered bank, whose profile counts were reconciled against the full cap-13 census. The initial bounded searches completed the following normalized roots, with no complete paths:

| S | Pattern | Completed roots | Total | Remaining |
|---:|---:|---:|---:|---:|
| 0 | 0 | 0 | 5188 | 5188 |
| 0 | 1 | 0 | 5188 | 5188 |
| 1 | 0 | 393 | 1142 | 749 |
| 1 | 1 | 713 | 1142 | 429 |

Only completed root rows are recorded in the two S1 ledgers. Interrupted root 393 in pattern 0 and root 713 in pattern 1 get no credit. The S0 pattern-1 attempt did not reach a completed root; initialization should be optimized before further bounded runs.
