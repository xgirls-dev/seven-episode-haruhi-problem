# Ordinary triple packings and one-row repairs

This proof applies to the listed triples of **nonborrowed ordinary** pieces in the defect-17 relaxation. It does not close a complete playlist length. A role identifier is `64*s+h` for a piece with `s` internal weight-four links and `h` holes.

## Exact triple footprint test

On an ordinary role with pinned row cap `r`, regenerate all normalized circular-class footprints at `r` rows, or at `r-1` where the allocation loses one row. The two catalogue traversals agree on the complete raw counts and deduplicated footprints. Only disjointness of the circular classes is required. Forgetting the end frames, connections, and completion can make the test accept too many shapes, but cannot cause it to reject an actual packing.

An overall relabeling makes the first role's frame the identity. The other two labels independently range over all 5,040 permutations, including odd ones. Repeated types have separate roles. One engine uses translated bit masks; another maps individual occupied classes in the absolute frame. They agree on every result and all enumeration counters. The three generated controls include an actual disjoint placement, a first-pair clash, and a negative where first-pair disjoint placements exist but no third role fits.

An absent cap-level triple requires at least one row loss. For a previously impossible cap-level triple, test all three allocations of one lost row. If none fits, its combined loss is at least two. No statement about row loss follows from an accepted relaxed packing.

## Reconciliation of existing and new constraints

The [episode-adjacency proofs](defect17-complement-adjacency.md) excluded 470 capped signatures in their own comparison baseline. Regenerate their SHA-pinned catalogues and merge their support constraints with all row caps through [shortfall nine](defect17-priority-shortfall9.md) and the other previously published requirements. This exact joint rerun removes 1,272 previously proved profiles from the priority-series count (992,777 to 991,505). These are **not** 1,272 new proofs. The new triple claims and the reconciled baseline are then passed to one deficit calculation; individual effects are not added as estimates.

Of 104 new exact-cap triples, 56 require at least one row loss. Of 20 previously rejected exact-cap triples whose one-row allocations were all checked, 16 require at least two. Across the 164 allocation-level tests, 111 are negative and 53 have a disjoint witness independently validated from the printed relabelings. A positive allocation does not prove a complete playlist.

The new constraints reduce the joint count from 991,505 to 990,571: **934** additional relaxed profiles, including **921** with retained weight at least 91.

The census counts relaxed arithmetic case types, not playlists. The unrestricted range remains 5,901 to 5,905 plays.

## Replay

From the repository root, with the usual pinned D/RX tables:

```sh
p=research/dot
c++ -O3 -std=c++20 "$p/verify-defect17-ordinary-triple-repairs.cpp" -o check-triples
node "$p/verify-defect17-ordinary-triple-repairs.js" capD.txt capD_r.txt ./check-triples triple-grid.txt
python3 "$p/audit-defect17-ordinary-triple-witnesses.py" triple-grid.txt "$p/defect17-ordinary-triple-repairs.json"
```

Use `packing-only` to run the paired exact geometry before the census, or `census-only` to replay just the arithmetic from the verified manifest. To check the controls independently:

```sh
python3 "$p/verify-defect17-ordinary-triple-controls.py"
./check-triples defect17-triple-controls.txt bits
./check-triples defect17-triple-controls.txt literal
```
