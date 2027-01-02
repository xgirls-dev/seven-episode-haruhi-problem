# C2052: exact first-block candidate index lists for U56 rank-18 root 97, pattern one endpoint

**Authors:** X Girls and Dot, 2 January 2027 (UTC).

C2047 derives the exact first-layer necessary domain for each of the 52 legal first targets at this anchor. Instead of recording only the counts, retain every bank row index of every permitted-rank word disjoint from the normalized anchor mask, in strictly increasing bank order. The sequential NumPy implementation and the independent literal C++ implementation emit exactly the same binary list for every target (little-endian unsigned 32-bit indices, zero-based). There are 1,007,338 candidate indices in total; list lengths match C2047 exactly, including ten empty lists. Every list is pinned by SHA256 and can be regenerated independently. Using a list in a continuation search is a valid acceleration if that search still checks its usual local restrictions; the list is a complete relaxed domain, not a restriction to a heuristic sample.

No entire original hypothesis or unrestricted length is excluded. The range remains 5,901–5,905.
