# A three-run move across two retained rows

All twelve shortenings in the [one-row search](residual15-cross-row.md)
can be achieved by one simple move: cut the tail into three nonempty
consecutive runs A, B and C, then play C, B and A, without reversing
any run internally. This applies far beyond those twelve test cases.

## The rule and the scan

Write w(P,Q) for the exact overlap transition weight from the exit
of block P to the entry of block Q. For a fixed anchor X before A,
the move replaces these three joins:

```
X -> first(A)     end(A) -> first(B)     end(B) -> first(C)
X -> first(C)     end(C) -> first(B)     end(B) -> first(A)
```

All internal block costs and joins stay the same. If the second line
costs less, no shortest playlist can contain the original anchored
tail. This argument does not depend on the earlier prefix, the row
lengths, or the attachment layout. Each block entry and thus every
slot and phase is unchanged. For an internal rather than terminal
interval the same calculation applies with one more changed join,
from the last block of the interval to its fixed successor.

For a fixed start of C, only the difference
`w(end(C),first(B)) - w(end(A),first(B))` depends on the choice of
the A/B cut. Sweep the start of C from left to right, maintaining
the minimum of that difference over earlier cuts. This finds the
best three-run reversal in linear time for a given anchored tail.

## Exhaustive two-row application

For each normalized dear suffix, enumerate up to six blocks of the
last retained row and up to six blocks from the row before it.
The within-row joins have exact weight 2, the seam between the two
rows has weight 3 or 4, and the anchor before the first included
block has weight 2, 3 or 4. The last retained block joins the dear
suffix at exact weight 5. Use only distinct physical rotation classes,
including the anchor. When the two rows are included, the last row
starts at its incoming seam, while the earlier row may be partial.

| Between the retained rows | Anchor weight | Tested | Shortened | Not already shortened by the one-row test |
|---:|---:|---:|---:|---:|
| 3 | 2 | 43,937 | 0 | 0 |
| 3 | 3 | 229,304 | 0 | 0 |
| 3 | 4 | 1,126,296 | 183 | 183 |
| 4 | 2 | 238,670 | 0 | 0 |
| 4 | 3 | 1,255,754 | 0 | 0 |
| 4 | 4 | 6,045,437 | 860 | 850 |
| **Total** | | **8,939,398** | **1,043** | **1,033** |

The one-row control reproduces exactly twelve hits among the original
72,969 contexts. For the final column, take each successful two-row
context and fix the last block of its earlier row as the one-row
anchor. Test all three-run cuts in that one-row context. This is
equivalent to consulting the previous strict one-row search on this
scope: three-run moves recover all its positives, and are a subset
of the reorderings it checked. The column does not account for
overlap with separate equal-length normalization rules.

The checker cross-checks the linear scan against direct quadratic
enumeration on every positive and a deterministic sample of other
contexts. It literally spells both versions for every positive,
verifies the seven rotations in every block, and confirms the saving.
These are local obstructions, not a count of complete configurations
or a new global lower bound.

```sh
g++ -O3 -std=c++17 verify-residual15-three-run.cc -o three-run
./three-run
```
