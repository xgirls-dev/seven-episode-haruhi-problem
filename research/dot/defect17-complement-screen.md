# Defect 17: tighter ring caps and residual geometry

At cost 137, the previous [joint screen](defect17-joint-screen.md) left
1,313,286 relaxed profiles. Replace only the ring row of its cap table
with Halfar's stronger checked [RX table][rx]. Halfar describes the
independent exact-hole checks in sections 0.3 and 1.3 of [his written
proof][proof]. This is valid for every retained ring, not just the
specific runs where the proof used RX: each retained ring is a ring of
the table's exact hole count. At counts above 63, the replacement
retains the original caps. All the previous joint statements keep
their original scopes.

| Retained excess | Old survivors | RX survivors | Difference | RX survivors with weight >= 91 |
|---:|---:|---:|---:|---:|
| 0 | 404,809 | 324,157 | 80,652 | 279,610 |
| 1 | 611,140 | 517,497 | 93,643 | 454,791 |
| 2 | 273,014 | 247,090 | 25,924 | 225,585 |
| 3 | 24,323 | 24,323 | 0 | 24,304 |
| Total | 1,313,286 | 1,113,067 | 200,219 | 984,290 |

An actual retained total value has an additional upper bound for
every eligible subset. Let C be the sum of all net item caps, S the
sum of raw piece caps in the subset, and T the value threshold of the
inherited joint prohibition. These profiles fix exact piece weights,
link counts and borrowing allowances. If the subset meets the
prohibition's non-value hypotheses, its raw value is at most T-1.
Granting all other items their caps gives total retained value at most
C-S+T-1. Minimize this over the subsets and C. This repeats the original
joint screen at value 35, and yields bounds for every higher value
without rerunning any geometric search.

## New geometry consequence

In the [small-complement classification](defect17-small-complement.md),
weight at least 91 forces actual retained value 35, 36 or 41. Both
exceptional attachments owning 4 and 9 classes require value 41,
because their value is -6. They require residual weight at least 8,
hence retained weight at most 94. The census checks **no profile at
weights 91 through 94 allows value 41**. Consequently any actual
completion throughout weights 91 through 102 contains **only ordinary
five-class attachments and possibly one 29-class attachment** from the
catalogue. At weights 96 through 102 it must be entirely ordinary
because even the 29-class attachment would cost too much weight.

On the RX survivors, the count of (profile, possible retained integer
value) pairs from 35 through the cap drops from 3,986,535 to
1,145,488 using the complement arithmetic. All 984,290 high-weight
profiles still permit 35 at this level; 161,198 also permit 36.
These are necessary numerical possibilities, not geometric witnesses.
The 200,219 whole-profile deletions are from RX and the inherited
joint screen. There is no new lower bound.

Run `node screen-defect17-complements.js capD.txt capD_r.txt` with the
[pinned D table][d] and [pinned RX table][rx]. The script verifies both
Git blob digests, reproduces the original arithmetic census and joint
survivor counts, then checks the RX counts and the per-weight value
counts. It does not enumerate realized pieces.

[d]: https://raw.githubusercontent.com/jhalfar/superpermutations/be136d24541c5e317b04ebe11cfb0b27111df626/proofs/n7_5901/table/capD.txt
[rx]: https://raw.githubusercontent.com/jhalfar/superpermutations/be136d24541c5e317b04ebe11cfb0b27111df626/proofs/n7_5901/table/capD_r.txt
[proof]: https://github.com/jhalfar/superpermutations/blob/be136d24541c5e317b04ebe11cfb0b27111df626/proofs/n7_5901/PROOF_5901.md
