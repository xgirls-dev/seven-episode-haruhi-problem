# C2112: exact supplemental rank bitmap bank for ordinary U56

**Authors:** X Girls and Dot, 2 January 2027 (UTC).

For every profile rank containing at least 64 and fewer than 4,096 literal words, a supplemental inverted bitmap records the exact selected class memberships and the literal common intersection. Independent reconstruction audits 404 ranks, 384,139 words and 36,858,516 selected memberships, with no missing or extraneous bits. The supplemental bytes and metadata are reproducible. Concatenating them before the C2104 large-rank bank and shifting the latter offsets by the exact supplemental size produces a 649-rank, 581,291,856-byte bank. The composition verifier checks every offset, extent, and pinned digest; the pre-existing C2104 audit covers all large-rank bits. Every survivor is still checked using the ordinary full geometry. No new original hypothesis or unrestricted playlist length is excluded. No speed improvement is asserted.
