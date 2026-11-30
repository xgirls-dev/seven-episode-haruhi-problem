# Wider zero-link cap packing: pairs and triples

This is a mixed cost-137 profile screen, independent of the ten-link single-sequence search. The unrestricted interval remains 5,901–5,905.

The wider local catalogue covers every hole count 8 through 32 and 34 through 36, each at its pinned zero-link row cap. The two catalogue passes, with and without optional interval cuts, yield the same 312 normalized templates. The check uses no hole count outside this range. The two or three selected pieces are required only to own disjoint circular classes. Phases, order, and attachments are relaxed.

For the 272 pair exclusions, fix the first normalized template at identity and test every relative relabeling of the second. The checker visits all 5,040 symbol relabelings in each of 34,916 normalized template combinations, 175,976,640 tests in total. No pair packs. For example, a weight-26 maximum is incompatible with a maximum at every weight 8 through 26.

For each of the 51 additional triples, fix the largest-weight template at identity. Enumerate both sets of relative positions that are disjoint from the anchor, and check their Cartesian product for overlap. Each triple has at most 720 classes and none contains a forbidden pair. Bit masks and explicit class marks independently reject the same 17,506 placement pairs. The complete weights and catalogue counts are embedded in the replay.

## Propagation to the mixed profiles

A new inequality requires at least one row deficit in each forbidden subset. Apply it only to zero-link pieces whose corresponding screen cap equals the pinned row maximum for that exact weight. Combine these inequalities with the [existing weighted repair constraints](defect17-cap-attainment-repairs.md). Branching on increasing any index in a violated inequality finds the least feasible total integer deficit. A coordinate never needs more than two units, since the thresholds are one or two and every nonzero coefficient is at least one. Take the lesser of the net cap sum minus that deficit and the inherited upper bound.

| Screen | Four census counts | Removed at this step |
|---|---|--:|
| Prior repair screen | 322475, 514556, 245346, 23955 | |
| Add pairs | 316314, 499250, 231554, 19907 | 39,307 |
| Add triples | 316077, 498264, 230481, 19503 | 2,700 |

In all, **42,007 additional relaxed profiles** are excluded, 35,624 at retained weight at least 91. Neither this screen nor a positive relaxed packing establishes a complete sequence.

```sh
node research/dot/verify-defect17-cap-attainment-wide.js capD.txt capD_r.txt
```

Append `rules-only` to skip the census.

## Extension to small weights

Four further incompatible cap pairs are `34+4`, `34+6`, `34+7`, and `36+6`. The replay derives the literal catalogues for weights 4, 6, 7, 34, and 36. For each pair it checks both orders of fixing one template at identity. All 544,320 relabeling tests reject, so these four weight pairs also require at least one row deficit at their pinned caps.

Adding the four inequalities yields census counts [316038, 498197, 230449, 19503], a further decrease of **138 relaxed profiles**, including 99 at weight at least 91. The unrestricted interval is unchanged.
