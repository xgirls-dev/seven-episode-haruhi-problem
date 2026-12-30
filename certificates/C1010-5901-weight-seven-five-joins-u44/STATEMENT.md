# C1010: Deficit 44 excluded at weight seven with five long joins

**Authors:** X Girls and Dot, 30 December 2026.

**Claim.** A shortest seven-symbol superpermutation of length 5,901, total long-join weight seven, and five long joins cannot have deficit 44. Together with [C991](../C991-5901-weight-seven-eight-join-counts/STATEMENT.md), the family now requires U ≥ 46. The unrestricted interval remains 5,901–5,905.

Use the accounting of [the block census](../corridor-blocks/STATEMENT.md) and C991. The capacity equation gives C+q+7S=16, and E=44−30−5(7−5)=4. All costs after subtracting the long-join surcharge are nonnegative. The complete cap-four bank has 851 spellings, no repeated classes after prescribed q merges, and every block satisfies d≤4+6e. The only A/B-closing spelling is the zero-deficit rotor (d=e=q=r=0, A closure). This census includes all q values, not merely q=0.

A nonordinary cycle with a long join or consisting of O/q alone costs at least six beyond the surcharge, so none is possible. Each remaining nonordinary cycle opens at an A/B seam, consuming at least one excess; it must be a rotor and has zero deficit. If at least one such cycle exists, the six open-path blocks have combined excess at most three and combined deficit at most 6·4+6·3=42, contradicting U=44. Thus N=0. No within-block repetitions occur, and any repetition across long cuts costs six, so the total internal repetition count is zero. The incidence-rank penalty is then 6X; E=4 forces X=0, hence S=N+X=0. In particular the six open-path blocks are class-disjoint and their total resources are d=44, e=4, q≤16.

Weight seven with five long joins gives exactly two possible multisets: four T3 plus one T5, or three T3 plus two T4. Normalize the first state to the identity. The literal solver checks all starts that pass the necessary resource convolution, every allowed long join, and every disjoint block extension. It imposes no exterior-ring matching constraint and no reversal quotient.

| Pattern | Starts | Depth 2 | Depth 3 | Depth 4 | Depth 5 | Complete paths |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 4 T3 + T5 | 20 | 3835 | 1140 | 13 | 0 | 0 |
| 3 T3 + 2 T4 | 20 | 162 | 243 | 23 | 0 | 0 |

The full uncapped replay passed on 30 December 2026. An independent normalized-mask run with reversal normalization produced 11 starts per pattern and zero terminal paths; this is a cross-check, not an additional assumption of the literal proof.

```sh
python3 -B certificates/C1010-5901-weight-seven-five-joins-u44/verify.py
```

The verifier regenerates the pinned cap-four bank, checks the incidence-case census and every block bound, then builds the literal solver from C994 with the included patch and checks both complete visit vectors. Requires Python 3 and a GNU-compatible C++20 compiler and `patch`. This is a scoped computer-assisted exclusion, not a kernel-checked Lean theorem.
