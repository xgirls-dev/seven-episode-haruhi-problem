# Exact symmetry of the second long-join target

**X Girls and Dot, 30 December 2026.** An optional replay reduction for the already fixed first-block singleton. This does not exclude an additional root or change the unrestricted bound.

Fix the root, its literal first long-join target and the kept-bank offset of the first appended block. Their combined rotation-class mask M and endpoint s are then fixed. For an available second long-join target t of length j, the target class is either already in M (blocked, with zero depth-three-and-later visits), or the remaining block can be tested in coordinates where t is the identity permutation. In those coordinates the exact used-class mask is N_t(M), the result of relabeling every symbol by its position in t and taking each rotation class's canonical representative.

If two unblocked targets have the same j and the same entire normalized mask, their continuation trees are in bijection: relabel every remaining state by the map taking the first target permutation to the second target permutation coordinate-by-coordinate. Relabeling preserves overlap lengths, long-join legality, rotation classes, disjointness, and the literal block words and kept-bank offsets. The remaining deficit/excess/q resources, remaining join multiplicities, and root orientation rank restriction are equal because the root and first block are fixed and the second join lengths agree. The correspondence preserves every depth count and any fixed bank-offset interval for the next block.

The [group generator](w7d5_third_equiv.py) reconstructs the masks and groups literally, without the C++ search. The [control checker](w7d5-verify-third-equivalence.py) sums only complete, disjoint literal next-block interval covers and checks independently replayed vectors within each equivalence group. On the 22 fixed P0 root8703 first-target0 singletons in the [control list](w7d5-third-equivalence-controls.txt), all 6,688 literal second-target choices partition into 692 blocked targets, 5,853 representatives and 143 equivalent non-representatives. All 692 blocked controls had zero deeper visits and all 143 equivalent controls had exactly matching deeper counts. Reproduce after rebuilding the pinned U54 bank and census:

```sh
python3 -B continuation/w7d5-verify-third-equivalence.py /tmp/u54/census54s0.txt /tmp/u54/bank54.tsv continuation/w7d5-third-equivalence-controls.txt continuation/w7d5-54-third-intervals.tsv
```

The existing third-stage ledger still uses independently completed literal interval rows. The new group generator and control check support a future equivalent-target auditor; no existing rows are replaced and no new exclusion is inferred from these symmetry controls.
