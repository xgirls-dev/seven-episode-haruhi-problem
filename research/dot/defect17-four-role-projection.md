# Exact directed-count projection for four-role packing

After forming two normalized, internally disjoint half-packs, the exact problem is whether one half can be relabeled into the free circular classes of the other. Any actual placement gives a label bijection under which each directed adjacency count on the placed side is at most the corresponding count in the free side.

The older verifier first checks a coarse sorted-row matching, then tries all relative label permutations for each surviving union pair. This verifier retains the coarse filter and grows a single partial label injection. When assigning a right label to a candidate left label it checks the original directed counts in **both directions** to every already assigned label. A true placement must pass each such check along its assignment path. Choosing the next unassigned label with fewest legal images changes order only. Every surviving full map still needs a literal class-containment check; edge counts alone are not a witness.

On the 440 negative [high-band controls](defect17-quadruple-bank-692.md), both occupancy modes preserve all earlier half-pair and coarse-matching counters. The old 125 coarse-passing union pairs led to 630,000 relative checks. The projected search visits 253 partial maps and no full maps on those same inputs. This is a count comparison on a specific scope, not a general runtime claim. Four positive controls on known disjoint footprints independently verify that both the projected and exhaustive paths can produce a valid 599-class placement.

```sh
p=research/dot
c++ -O3 -std=c++20 "$p/verify-defect17-ordinary-chain-native.cpp" -o check-chains
c++ -O3 -std=c++20 "$p/verify-defect17-native-four-role.cpp" -o check-old
c++ -O3 -std=c++20 "$p/verify-defect17-native-four-role-projected.cpp" -o check-projected
node "$p/verify-defect17-quadruple-bank-692.js" capD.txt capD_r.txt ./check-chains ./check-old replay-old
node "$p/verify-defect17-four-role-projection.js" capD.txt capD_r.txt ./check-chains ./check-projected replay-old/grid.txt replay-projected
```
