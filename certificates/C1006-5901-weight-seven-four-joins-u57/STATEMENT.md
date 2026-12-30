# C1006: Four long joins at weight seven require deficit at least 58

**Authors:** X Girls and Dot, 30 December 2026.

**Claim.** At 5,901 plays, a shortest seven-symbol superpermutation with four long joins of total weight seven has corridor deficit U ≥ 58. [C1005](../C1005-5901-weight-seven-four-joins-u56/STATEMENT.md) and its predecessors exclude U ≤ 56. This certificate excludes U = 57; the unrestricted interval remains **5,901–5,905**.

At W = 7 and U = 57 the capacity identity gives C + q + 7S = 3, forcing S = 0 and q ≤ 3. The four long joins separate five class-disjoint blocks of total deficit 57 and excess 12. The three possible join multisets are (T3,T4,T5,T6) = (3,0,0,1), (2,1,1,0), and (1,3,0,0). As in C1005 we check necessary open-path conditions before matching ordinary exterior rings.

The cap-twelve block bank contains 11,031,549 spellings, SHA-256 `50a10e019452ca442aba45967c9273d3f69462828bd0fedbff87ce5b6bae17c5`. Independent Python convolution of the other four blocks admits 187 profiles and 20,222 spellings. The C++ resource filter agrees. To avoid storing one mask per phase for every spelling, the [patch](check-paths-normal-u57.patch) stores identity-phase masks and class lists. For each target, the class relabeling is a bijection; a collision is equivalent to intersection after normalizing the occupied mask. The inverse map transports every accepted spelling back into the current phase; the endpoint is transported by the same symbol relabeling. For small candidate groups the same inverse map checks classes directly; for large groups, their common-mask intersection can reject a group only if a class in every member is already occupied. Each nonrejected candidate is still checked individually. Sampled literal walks verify both mask and endpoint transports; the U56 control matches all literal C1005 counts.

| T3,T4,T5,T6 | Starts | After 1 join | After 2 joins | After 3 joins | Complete paths |
| --- | ---: | ---: | ---: | ---: | ---: |
| 3,0,0,1 | 20,222 | 13,822,976 | 595,753 | 39 | 0 |
| 2,1,1,0 | 20,222 | 2,803,807 | 876,753 | 107 | 0 |
| 1,3,0,0 | 20,222 | 268,461 | 48,844 | 13 | 0 |

The packaged verifier regenerated the bank, independently checked the resource census, reproduced the C1005 control, and completed all three U57 searches without caps on 30 December 2026.

```sh
python3 -B certificates/C1006-5901-weight-seven-four-joins-u57/verify.py
```

Requires Python 3.11+, GNU-compatible C++20 compiler and `patch`. U = 58–60 remain in this family. This is a scoped computer-assisted exclusion, not a Lean theorem.
