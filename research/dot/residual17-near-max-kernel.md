# Near-maximum-link kernels at retained weights 98 and 99

Neither of these standard-configuration sequence strata can exist:

| Retained weight | Retained value | Weight-four links | Holes | Required rows |
|---:|---:|---:|---:|---:|
| 98 | 35 | 11 | 32 | 122 |
| 99 | 35 | 11 | 33 | 123 |

This excludes the corresponding single-retained-kernel cases of the cost-137 search for a 5,902 lower bound. The sequence obstruction does not depend on other pieces or any complement test. The unrestricted bound is unchanged.

The [exact saturation argument](residual17-max-link-kernels.md) does not suffice: after cutting the 11 weight-four links, the maximum cap sum for the 12 link-free chains is 124 in both cases. The permitted slack is two rows at weight 98 and one row at weight 99.

## Complete local lists

Use the zero-link cap row of [Halfar's checked table](https://raw.githubusercontent.com/jhalfar/superpermutations/be136d24541c5e317b04ebe11cfb0b27111df626/proofs/n7_5901/table/capD.txt). For a chain with a given number of holes, its row count cannot exceed that cap and must be at least the target minus the largest cap sum of the other eleven chains at the remaining holes. A small integer dynamic program computes that other-chain cap. It leaves 17 shapes for weight 98 (holes 0 through 14, all even) and 18 for weight 99 (holes 0 through 11).

Normalize each first block to `0123456`. Try every row length one through six around the weight-two orbit and every exact weight-three seam, checking distinct physical classes. This gives 56 and 79 normalized chains respectively. Repeating the catalogue search without the optional internal-subinterval cap check gives identical literal lists.

## Assemble at weight-four links

The second dynamic program admits exactly the target number of chains, holes and rows. At each join, one enumeration precomputes the pair-compatible relative relabellings and uses a class bit mask. The other tries all 24 exact literal successors, using direct class marks. Both check for repeats against every earlier chain. The factored relabelling map converts each normalized circular class to its literal class and does not impose any additional restriction. The replay has no search cap.

| Retained weight | Prefixes in each replay | Deepest prefix | Prefixes at that depth | Required depth |
|---:|---:|---:|---:|---:|
| 98 | 201,042 | 10 | 960 | 12 |
| 99 | 355,385 | 9 | 2,416 | 12 |

No full sequence reaches either target.

```sh
node research/dot/verify-residual17-near-max-kernel.js capD.txt 98
node research/dot/verify-residual17-near-max-kernel.js capD.txt 99
```

The replay verifies the linked table's Git blob digest.
