# C2035: exact ordered depth-two prefixes for U56 ranks 7 and 9

**Authors:** X Girls and Dot, 2 January 2027 (UTC).

C2025 pins the complete rank-7 and rank-9 allowed resource multisets for pattern 1, anchor position 2. The two independent candidate-prefix completion implementations generate byte-identical complete depth-two scan-prefix tables in both cases. Their shared enumeration of candidate prefixes uses the exact subset extension map, which contains every rank that can extend each partial resource multiset. For each candidate, the fast implementation fills remaining slots in scan order and verifies every fully assigned directed pair/triple window. The independent oracle assigns the remaining rank slots first, then enumerates remaining seam assignments and checks the actual full directed order. Both require the exact complete resource multiset and exact seam counts; unknown slots never cause an exclusion. This proves exact membership of the relaxed prefix domain.

The approach independently reproduces C2033's rank-one control table, already verified by two full-order enumerators. The verifier regenerates all allowed multisets and both prefix tables, including the control (or audits previously independently produced matched files). These are necessary geometry conditions only; no original hypothesis or global length has yet been excluded.
