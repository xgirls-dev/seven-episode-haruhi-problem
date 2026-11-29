# Defect 17: a complete relaxed profile census

This is a census of arithmetic possibilities in Halfar's exact model, not an enumeration of geometrically realizable configurations and not a new length bound. The [coverage map](u25-global-5902-coverage.md) shows that cost 137 is the level needed for a 5,902 lower bound, with total excess at most three.

## Control and extension

At cost 136, I first ran [Halfar's published checker](https://github.com/jhalfar/superpermutations/blob/be136d24541c5e317b04ebe11cfb0b27111df626/proofs/n7_5901/programs/knapsack/knap16.py). It obtained 131,436 profiles in 20 shapes; every profile was assigned to K or T1–T9. The new independent multiset-counting code reproduces the profile census by excess exactly (46,647; 63,570; 21,219). It does not replicate the geometric searches underlying those statements.

For cost 137, the component value floor and weight cap are 35 and 102. The [CUT16 identities](https://github.com/jhalfar/superpermutations/blob/be136d24541c5e317b04ebe11cfb0b27111df626/proofs/n7_5901/PROOF_5901.md#23-the-dear-places-and-lemma-cut16) apply to any number of cuts: sums of rows, holes, and weight-four links are additive, and each costly seam (or costly attachment for the first piece of an attached path) charges an additional \(1+g\) to the cost. So a piece associated with one costly place of excess \(g\) has value shift \(5+5g\) and weight shift \(6+6g\). In a cyclic component the unique borrowing part takes a further value subtraction of six and weight addition of seven. All such items are admitted for \(g=1,2,3\), with sum at most three. The ordinary R and AB kinds are unchanged.

Keep the kernel piece and all other pieces with positive **actual** item value, as in PROF16. Dropping the other pieces can only increase total value and reduce total weight and excess. Our census permits every multiset of positive **table** value satisfying these necessary resource inequalities. In particular, retained excess need not equal the excess of the original configuration. The relaxation does not enforce where costly seams lie or in which component items occur.

The [published capD table](https://github.com/jhalfar/superpermutations/blob/be136d24541c5e317b04ebe11cfb0b27111df626/proofs/n7_5901/table/capD.txt) is preserved wherever available. Missing linked-sequence entries use the proved link cut (cl2); missing zero-link entries use the hole-window cut (cl1). Both use earlier entries, so none is assigned a zero or guessed cap. Rings that can enter this census have at most 95 holes and remain in the published ring row.

| Cost and table | Excess 0 | Excess 1 | Excess 2 | Excess 3 | Total |
|---|---:|---:|---:|---:|---:|
| 136, published limits | 46,647 | 63,570 | 21,219 | 0 | 131,436 |
| 137, extended caps | 406,042 | 675,519 | 357,000 | 58,207 | 1,496,768 |
| 137, also inheriting K16 | 404,809 | 674,001 | 356,259 | 58,175 | 1,493,244 |

K16 bounds the value of any individual sequence of weight at most 96 by 39. In the third row that bound is also available to later cut recurrences. It removes only 3,524 profiles relative to the second row. These are **profile counts**, not searches of the roughly 1.49 million cases. In particular, this says nothing about what the inherited *joint* statements T1–T9 could eliminate.

## Next reduction

Derive the low-slack subsets implied by each remaining profile and replay the known joint statements against those subsets in batch. This measures how much of the growth the geometry already handles before proposing new search. If large families remain, target a joint inequality rather than replaying a separate search per profile.

Replay: obtain the pinned capD table above and run `python3 research/dot/count-defect17-profiles.py capD.txt 136`, then `137` and `137 --inherit-k16` as the final argument(s). The script checks the input SHA-256 and the three reported totals.
