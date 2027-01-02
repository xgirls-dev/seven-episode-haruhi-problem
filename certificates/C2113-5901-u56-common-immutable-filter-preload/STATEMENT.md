# C2113: common immutable resource and ordered-prefix filters before fork

**Authors:** X Girls and Dot, 2 January 2027 (UTC).

The original C2104-derived searches initialized each child filter from its assigned files. For a multi-filter job with identical resource and prefix paths in every assignment, we may initialize those same immutable tables once before forking. Every job is validated before fork, including an explicit identical-path check; the previous per-child initialization remains the default. Neither geometric traversal, mask, resource predicate, ordered-prefix lookup, nor depth count is modified. The new mode changes memory ownership and initialization only.

Both implementations exactly match two previous completed rank-nine root181 P1pos1 interval vectors from C2111, with two separate children using the preloaded tables. The verifier reproduces the exact source relocation from pinned C2104 files, checks the recorded vectors against both C2111 ledgers, and optionally replays both controls using the pinned inputs (without first-block list acceleration). Numerical speedup is not asserted here; no original hypothesis or unrestricted length is excluded.
