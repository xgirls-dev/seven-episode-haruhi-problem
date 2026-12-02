# Ordinary complements as five-class exact covers with forced parents

At cost 137 and retained weight 96 through 102, the [small-complement theorem](defect17-small-complement.md) permits only ordinary one-row attachments. This gives an equivalent form of the existing promoted-root completion test for a fixed set of physically known retained block entries. It is not a proof that all masks in a weight lane fail.

## The only possible supports

Let the attachment slot be the ordered permutation `(x,a,b,c,d,e,f)`. Its unique weight-two start is `(b,c,d,e,f,a,x)`. The five ordinary entries follow by rotating the first six positions, with x held last. The sixth entry, `(a,b,c,d,e,f,x)`, belongs to the slot class and is not owned by the attachment.

Consequently every ordinary support is obtained by choosing x, fixing a cyclic order on the other six symbols, and taking five of the six ways to insert x. The omitted class is the slot class; its rotation beginning with x is the exact slot. There are 840 six-class fibers and 5,040 distinct ordinary supports. Two different fibers have at most two classes in common. If they have the same distinguished symbol they are disjoint. Otherwise deleting both distinguished symbols fixes the common circular order of the other five. Each deleted symbol has a prescribed gap in this order. Distinct gaps fix one combined order; the same gap gives at most two relative orders. Therefore a five-class support determines the fiber, the exact slot and all five physical entries uniquely.

## The parent test

Partition the missing classes into disjoint ordinary supports. For a chosen support, its slot class is either known initially or owned by exactly one other chosen support. Its parent is then determined. Discard partitions for which any slot's phase equals the forbidden rotation of the slot, or whose parent pointers contain a cycle. Conversely an acyclic partition with legal phases can be added in parent-first order. The same exact slot cannot be used twice because it uniquely determines the support. This proves equivalence to the promoted-root search, not to the full standard configuration with already reserved slots.

A useful strict control is the union of two six-class fibers that meet in two classes. Its ten classes split into two ordinary supports, by taking one shared class out of each fiber. Yet all twelve possible supports wholly inside this missing set have slot class inside it as well: any other fiber meets each of the two in at most two classes. No attachment can start even with all other 710 classes available as roots. Set coverage alone would miss this obstruction.

## Replay

```sh
python3 -S research/dot/verify-defect17-ordinary-forest.py
```

The replay reconstructs every support and physical entry and checks them against the earlier catalogue, audits the intersection census, and compares both completion algorithms on 72 constructed positive and 144 negative fixtures at budgets from one to six. It also checks an explicit phase obstruction and the two-fiber obstruction. It does not measure the prevalence of these failures in real retained kernels. The unrestricted range remains 5,901 to 5,905 plays.
