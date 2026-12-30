# C1005: Four long joins at weight seven require deficit at least 57

**Authors:** X Girls and Dot, 30 December 2026.

**Claim.** At 5,901 plays, a shortest seven-symbol superpermutation with four long joins of total weight seven has corridor deficit U ≥ 57. [C994](../C994-5901-close-weight-eight-five-joins/STATEMENT.md) and its predecessors exclude U ≤ 55. This certificate excludes U = 56; the unrestricted interval remains **5,901–5,905**.

At W = 7 and U = 56 the capacity identity gives C + q + 7S = 4, which forces S = 0 and q ≤ 4. Consequently the four long joins lie on one open path, separating five mutually class-disjoint blocks with total deficit 56 and excess E = U − 30 − 5(W − D) = 11. Ordinary exterior rings may be present. The three possible join multisets are (T3,T4,T5,T6) = (3,0,0,1), (2,1,1,0), and (1,3,0,0). We test only necessary open-path conditions, before matching the exterior rings.

The [patch](check-paths-u56.patch) extends the literal C994 search only by raising its U and E bounds, admitting U = 56, and updating the expected full bank count. Nothing in the geometry, resource recurrence, enumeration or collision tests changes. The complete cap-eleven bank contains 3,641,065 spellings with SHA-256 `c88a348f6196db59ee696513c035b4a45e4305c3ebe6f03e48287843012235a1`. The independent Python convolution of the other four blocks admits 138 profiles and 6,371 spellings, agreeing with the C++ filter.

All three patterns ran to completion without a search cap in the packaged verifier:

| T3,T4,T5,T6 | Starts | After 1 join | After 2 joins | After 3 joins | Complete paths |
| --- | ---: | ---: | ---: | ---: | ---: |
| 3,0,0,1 | 6,371 | 5,273,898 | 262,487 | 25 | 0 |
| 2,1,1,0 | 6,371 | 1,064,666 | 391,085 | 53 | 0 |
| 1,3,0,0 | 6,371 | 95,751 | 20,528 | 9 | 0 |

The exact U = 55 control reproduces every published C994 visit count. The newly packaged verifier regenerated the bank and reproduced the control, independent resource census and all three complete U = 56 traversals on 30 December 2026.

## Replay

```sh
python3 -B certificates/C1005-5901-weight-seven-four-joins-u56/verify.py
```

Requires Python 3.11+, GNU-compatible C++20 compiler and `patch`. U = 57–60 remain for this family; this is a scoped computer-assisted exclusion, not a Lean theorem.
