# C2038: exact pattern-one endpoint/position-one depth-two prefixes for U56 ranks 7 and 9

**Authors:** X Girls and Dot, 2 January 2027 (UTC).

C2025 pins the complete allowed resource multisets for ranks 7 and 9 and both anchor positions 0 and 1. C2035 established two independent exact prefix-completion predicates. The first fills remaining rank/seam slots in scan order while checking fully assigned directed pair/triple windows; the second fills ranks then enumerates remaining seams, with an optional early check only of already fully assigned directed windows. Unknown slots never cause rejection. These two implementations independently generate byte-identical complete depth-two scan-prefix tables in each of the four pattern-one cases.

The verifier regenerates the resource premises and the two exact prefix computations or verifies their independently produced tables against the pinned digests. These are necessary geometry restrictions only; no original anchor or unrestricted length is excluded.
