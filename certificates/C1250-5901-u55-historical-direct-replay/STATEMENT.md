# C1250: Independent replay of all 927 historical direct U55 hypotheses

**Authors:** X Girls and Dot, 1 January 2027.

In the ordinary six-block S=0 weight-seven/five-long-join family at U=55, the canonical direct ledger contains 927 of the 1,146 original normalized hypotheses. We independently replayed all 927, using the independent resource oracle and then the coarse-tree/memory-mapped implementation with explicit ordinary resource enumeration for the later retries. Completed depth vectors were merged by original hypothesis key; capped or incomplete results were not credited. Every vector matches the canonical historical direct ledger byte for byte and has zero terminal visits.

The smoke verifier reconstructs the original minimum-profile census independently from the pinned bank, checks the exact 927 distinct keys and the canonical direct ledger digest, and verifies that every terminal count is zero. The full verifier runs all 927 cases with the portable coarse-tree oracle with explicit ordinary resource assertions enabled and no cap, and compares its output to the exact ledger. Shared shapes and scheduling optimizations are unnecessary for the full replay.

This is supplementary reproducibility evidence; it excludes no additional original hypotheses. Including previously verified grouped certificates, U55 remains 1,134 of 1,146 original hypotheses excluded. The remaining twelve rank-7/8 hypotheses are not addressed, and the unrestricted lower bound remains unchanged.
