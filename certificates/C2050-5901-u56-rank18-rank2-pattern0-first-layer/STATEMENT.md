# C2050: exact pattern-zero first-layer census for three ordinary U56 anchors

**Authors:** X Girls and Dot, 2 January 2027 (UTC).

The C2047 first-block disjointness condition is applied to roots 71 and 97 at endpoint position zero, and root 61 at interior position two. Each uses the exact C2023/C2030 ordered-prefix table corresponding to its rank, pattern and position.

For the interior anchor, the initial scan goes left: reverse the first six slots of the initial state and reverse each occupied rotation class. This is the same involution used by the geometric verifier; relabeling then uses the first target as in the endpoint case. Independently enumerate all legal first targets from this reversed state. The next word must have a permitted depth-one rank and a mask disjoint from the relabeled occupied anchor. Ignoring subsequent constraints is a relaxation, so a zero count is sufficient for exclusion.

The independent sequential NumPy and C++ literal-normalization bank scans agree on all 912 target counts. Roots 71 and 97 at position zero have respectively 18 and 48 zero first-block domains; root 61 at position two has 47. The 113 zero targets are listed explicitly. Positive counts imply no existence of a completed path. No entire original hypothesis or unrestricted length is excluded; the unrestricted range remains 5,901–5,905.
