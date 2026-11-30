# Two maximum-link kernel cases at cost 137

Two concrete sequence strata are excluded before any complement test:

| Retained weight | Retained value | Weight-four links | Holes | Required rows |
|---:|---:|---:|---:|---:|
| 96 | 35 | 11 | 30 | 120 |
| 102 | 35 | 12 | 30 | 125 |

Here the standard-configuration sequence accounting is weight = holes + six times the number of links, and value = rows minus holes minus five times the number of links. In the single-retained-kernel part of the [cost-137 profile census](defect17-complement-screen.md), these are the tight maximum-link cases at the indicated weights. The sequence obstruction does not rely on the rest of a configuration. Other link counts and weights remain open, and the unrestricted length bound is unchanged.

## Tight link-free chains

Cut at every weight-four link. All other row joins in a sequence have exact weight three; inside a row, blocks advance by the weight-two orbit. A candidate breaks into respectively 12 or 13 link-free chains, and the holes and rows add.

Use the zero-link cap row of [Halfar's checked table](https://raw.githubusercontent.com/jhalfar/superpermutations/be136d24541c5e317b04ebe11cfb0b27111df626/proofs/n7_5901/table/capD.txt). The maximum possible sum of chain caps at 30 holes is exactly 120 or 125. The maximizing split has 43,252 or 171,106 ordered possibilities. In either case each chain must attain its individual cap, and a hole count can occur in a maximizing split only if it is 0, 2 or 4. These give 5, 9 and 13 rows, respectively, with 30, 52 and 74 distinct physical classes.

Generate all three chain catalogues by fixing the first block to `0123456`, trying row lengths one through six and every exact weight-three seam, and refusing repeated physical classes. The previous zero-link cap also bounds a remaining suffix of the same chain. There is exactly one normalized chain of each of these three types.

## Exact links and global class coverage

After normalizing a current chain, its last block exit gives 24 literal weight-four successors. For every ordered pair of chain types, only two choices avoid a class already in the current chain. Build all full sequences from the three normalized chain types and reject any repeated class, even when the earlier occurrence was not the adjacent chain.

The two independent enumeration procedures agree on 17,043 normalized prefixes obtained without a hole budget. One precomputes the two relative successors and uses bit masks. The other tries all 24 literal links and tracks actual class occurrences explicitly. There is no prefix of thirteen chains. The 400 prefixes of twelve chains have the following holes:

| Total holes | 8 | 12 | 14 | 16 |
|---|---:|---:|---:|---:|
| Count | 256 | 64 | 64 | 16 |

In particular none has thirty holes. This closes both stated strata, without treating arithmetic profiles as realized geometry.

```sh
node research/dot/verify-residual17-max-link-kernels.js capD.txt
```

Use the linked pinned table. The replay checks its Git blob digest and does not use a search timeout as evidence.
