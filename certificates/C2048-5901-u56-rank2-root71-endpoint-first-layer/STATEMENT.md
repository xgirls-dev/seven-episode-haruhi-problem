# C2048: exact first-block disjointness census for U56 rank-2 root 71, pattern one endpoint

**Authors:** X Girls and Dot, 2 January 2027 (UTC).

Apply the first-layer necessary condition of C2047, using the C2027 rank-two endpoint prefix table and the complete C2044 endpoint target census. Scan every bank word of every possible depth-one next rank directly for disjointness with the normalized anchor class mask. A zero count means no continuation can start from that target, independently of later geometry.

The independently implemented sequential NumPy and C++ literal-normalization bank scans agree on all 52 target counts. Twelve first-target subcases have zero possible first blocks: 0, 1, 5, 7, 35, 37, 38, 39, 43, 45, 49, 51. The 32 recorded complete fast geometric first-layer vectors also match the direct count. The other 40 first targets require full independent continuation checks.

No entire original hypothesis or unrestricted length is excluded. The unrestricted range remains 5,901–5,905.
