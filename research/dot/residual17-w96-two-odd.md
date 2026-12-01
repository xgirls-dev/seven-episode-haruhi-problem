# All two-odd quotas in the W96 ten-link, value-35 lane

This is a geometric exclusion in the [cost-137 standard-configuration search](u25-global-5902-coverage.md). The concrete target is a nonborrowed open sequence with retained weight 96, retained value 35, ten weight-four joins, eleven link-free chains, 36 holes and 121 rows. The target would own 690 distinct circular classes. The proof does not assume how the complement is filled.

A link-free chain has shortfall `d=5+2h-r` for h holes and r rows. The target's total shortfall is six. The pinned zero-link cap makes all shortfalls nonnegative, with at least two for an odd-hole chain. With total holes even, there can only be zero or two odd-hole chains. Write `o2` for an odd-hole chain of shortfall two, and similarly `e1` for even-hole shortfall one. The possible positive shortfall multisets with two odd chains are exactly the five below; all unlisted chains are even and saturated.

## Exact replay

For each type, generate every possible chain, normalized by its first entry. Advance inside a row by the literal weight-two orbit and between rows by every exact weight-three seam, never reusing a circular class. The two catalogue generations, with and without interval pruning, agree.

At a weight-four seam the first three symbols of the following chain are fixed, leaving exactly 24 labels for its other four symbols. For each quota, the bit replay uses pair-compatible relative menus and exact masks. The literal replay tries every exact seam without the relative menu, marks actual class IDs, and rebuilds surviving projected footprints from the literal spellings. Both carry the exact multiplicity of each remaining typed mark. A mixed-radix state encodes those counts and the number of saturated chains; its exact subset-sum bitset answers whether remaining holes can be supplied by any local shapes. An independent literal-set convolution verifies every resource-table cell. The lookahead does not constrain the geometry of any ungenerated suffix.

| Typed positive shortfalls | Normalized chains | Visited states per mode | Deepest prefix after all marks |
| --- | ---: | ---: | ---: |
| o3 + o3 | 55 | 447,254 | 8 |
| o2 + o4 | 243 | 675,439 | 8 |
| o2 + o3 + e1 | 79 | 2,160,661 | 9 |
| o2 + o2 + e2 | 50 | 612,010 | 9 |
| o2 + o2 + e1 + e1 | 27 | 1,321,403 | 9 |

The two modes agree on the full depth vectors, including depth after all required marks. Together they exclude all five typed quotas, with 5,216,767 visited states per replay mode and no complete sequence or cap.

## Consequences by virtual padding

No quota reaches ten chains after all its marks have appeared. A real ten-chain sequence with one of these quotas and an even hole total H of 32, 34 or 36 could have been followed *arithmetically* by one saturated chain of `36-H` holes. Thus it too would have appeared as a prefix. This rules out the entire two-odd branch of the nine-link, weight-90, value-35 target at H=36.

For `o3+o3` and `o2+o4`, even depth nine after all marks is empty. These two exclusions also transfer to nine real chains with any even H from 28 through 36; at H=36 this is the eight-link, weight-84, value-35 target. No seam to a virtual suffix is assumed. Other shortfall profiles and the unrestricted numerical lower bound remain open.

```sh
node research/dot/verify-residual17-w96-two-odd.js capD.txt
```

The replay validates the pinned capD digest and every per-quota certificate field, in both modes.
