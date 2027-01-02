# C2047: exact first-block disjointness census for U56 rank-18 root 97, pattern one endpoint

**Authors:** X Girls and Dot, 2 January 2027 (UTC).

For every legal first target at root 97 (offset 11360990, minimum rank 18, pattern one, position zero), the prefix table C2027 gives a necessary set of possible next ranks: take every depth-one record with first seam equal to the target seam. For a target class already occupied by the anchor, no first block can be legal. Otherwise relabel the anchor class mask to the target coordinates as in C2044. Every first block must be from one of these possible ranks and have a class mask disjoint from the relabeled anchor. Scan the complete U56 bank for all words of the permitted ranks, ignoring any further restrictions. Thus a zero disjoint-word count excludes that first target regardless of later geometry.

The two independent implementations (sequential NumPy bitmask census and C++ literal target normalization plus direct sequential bank scan) agree on all 52 first-target counts. Ten targets have zero possible first blocks: 0, 1, 7, 8, 9, 13, 15, 23, 25, 27. The entire first-layer census also agrees exactly with the recorded independent full fast search's depth-two vector, including the nonzero counts. The recorded fast search is not alone credited for the remaining 42 targets: those still need independent full geometry verification.

Default verification rebuilds the exact bank, shape table, profile index and C2027 prefix premises, then runs both independent first-layer counts; existing SHA-pinned inputs and outputs may be checked instead. This eliminates ten first-target subcases, not the entire original hypothesis or any unrestricted length. The unrestricted range remains 5,901–5,905.
