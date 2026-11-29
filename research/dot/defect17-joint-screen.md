# Defect 17: inherited joint screens

The [arithmetic census](defect17-profile-census.md) permits 1,493,244 relaxed profiles at cost 137 after the K16 cap. This replay asks which of those profiles already contradict [Halfar's proved joint statements](https://github.com/jhalfar/superpermutations/blob/be136d24541c5e317b04ebe11cfb0b27111df626/proofs/n7_5901/PROOF_5901.md#47-the-runs-which-rules-and-what-each-run-proves), possibly on only a subset of their pieces.

For a subset, add its raw piece weights and borrowing flags. Subtract the profile's maximum value slack from the sum of the subset's piece caps to get a necessary lower bound on its actual piece value. This follows by granting every omitted item its maximum value. Each shared class within the subset beyond its first occurrence must use one of the subset's borrowed slots. Apply a rule only when its arity, sorted link ceilings, value floor, weight ceiling and overlap ceiling are satisfied. The ring statements are used only for retained rings with at least eight holes and actual piece value at least seven: item positivity requires that value, and the published small-ring caps enforce the holes condition. The implementation uses the broader link ceilings proved by some of the runs in section 4.7, not extrapolated ceilings.

The cost-136 control again finds 131,436 profiles, all excluded. At cost 137:

| Retained excess | Before joint screen | Excluded | Survive |
|---|---:|---:|---:|
| 0 | 404,809 | 0 | 404,809 |
| 1 | 674,001 | 62,861 | 611,140 |
| 2 | 356,259 | 83,245 | 273,014 |
| 3 | 58,175 | 33,852 | 24,323 |
| **All** | **1,493,244** | **179,958** | **1,313,286** |

The remaining profiles induce 3,314 different joint obligations if each is represented only by its sorted link ceilings, ring count, minimum total piece value, maximum weight and maximum shared classes. Under dominance, a weaker tuple has the same number of sequences and rings, componentwise larger link ceilings, a lower value floor, and larger weight and overlap ceilings. The replay verifies that 67 maximal-in-scope tuples cover all 3,314 obligations. The generated [frontier](defect17-joint-frontier.tsv) records them, with `-1` denoting a ring. This compression is not an exclusion. Some of these necessary joint conditions may be satisfied even when the complete arrangement cannot exist.

Halfar's [subsequent defect-17 experiments](https://github.com/jhalfar/superpermutations/blob/be136d24541c5e317b04ebe11cfb0b27111df626/attempts/n7.md#1-lower-bound) report actual single sequences refuting a blanket weight-102/value-35 kernel prohibition. Their covering inequalities are therefore a useful next tool, not an existing proof of 5,902. In particular the singleton obligation in the TSV is not a legitimate theorem target by itself: it must be strengthened by requiring that the remaining classes admit a completion. Apply covering tests before any large new enumeration. Keep links, holes, and class masks as needed for geometry rather than treating this coarse obligation map as sufficient for realizability.

Replay with the same pinned capD table as the arithmetic census: `python3 research/dot/screen-defect17-joints.py capD.txt 136` and `python3 research/dot/screen-defect17-joints.py capD.txt 137 --inherit-k16 --frontier frontier.tsv`. The inherited proof trust level is unchanged. The 5,902 lower bound remains open.
