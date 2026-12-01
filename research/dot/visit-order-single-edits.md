# Exact single edits with unrestricted rephasing of split visits

For each of the 98 pinned 5,905 words, take its first-occurrence circular-class visit order as in [the phase-frontier proof](fragment-phase-order-bound.md). Keep the multiplicity of every class. Consider four separate edit operators: swap two visits of different classes, relocate the earlier indexed visit immediately after the later indexed visit, relocate the later immediately before the earlier, or reverse the visit order of one contiguous interval. Individual visits still traverse forward rotations. The counts are operator applications, not distinct orders.

Every complete visit can freely rephase. Both visits to each split class may change their starting phase and length. To screen edits, relax the requirement that their two intervals be complementary, as in the fixed-order proof. All legal assignments to a given order have the same within-visit length (5,040-r) for (r) visits, and this constant is used in the relaxation.

## Interval transfer and completeness

Use seven endpoint phases per visit. Between two visits, the transition matrix gives the smallest legal suffix-prefix overlap cost to arrive at each ending phase, allowing the next visit to have any start phase compatible with its type. A complete visit forces ending phase (s-1) when its start is (s); a proper visit permits all other ending phases. This is necessary for every legal assignment. A min-plus product of transition matrices gives the exact relaxed transfer through an unchanged subinterval. Cache those products in both forward and reverse visit order. An edit is a concatenation of such intervals with new boundary connections. The verifier checks 30,072 recomputed scores by a direct forward pass without using any stored interval products, including endpoint and adjacent controls.

The full scan covers **121,017,408** operator applications. There are 392 relaxed hits at 5,904, deduplicating to **196** distinct class visit patterns. None comes from a swap or interval reversal. The remaining hits cannot be excluded by the uncoupled relaxation alone.

For each hit, the certificate supplies the two occurrence positions of a single split class. Force just those two visits to be complementary. For each of the 42 possible start-and-length choices of the first occurrence, use literal forward/backward phase costs for the prefix, intervening visits and suffix, and force the second occurrence's matching start and end. All other split classes are still independent in this stronger relaxation. This gives a lower bound of **5,905 on 140 patterns and 5,909 on 56**, independently reproduced by the Python checker. This rules out every surviving 5,904 pattern without making assumptions about the phases of other fragments.

No word of 5,904 or less is reachable from the pinned catalogue by one of these edits with arbitrary simultaneous phase and split-length assignment. This does not constrain arbitrary chains of edits or words outside the tested visit neighborhoods.

## Replay

```sh
p=research/dot
c++ -O3 -std=c++20 "$p/scan-relaxed-visit-order-edits.cpp" -o /tmp/check-order-edits
python3 "$p/replay-visit-order-edits.py" research/sol/delivery/catalogue.txt \
  /tmp/check-order-edits "$p/visit-order-edit-census.json"
```

The wrapper verifies every input word and its pinned data hash, regenerates the exact candidate set, and requires a matching SHA-256 and an independently checked split obstruction for every candidate. The regeneration aborts if the per-word emission limit causes any advertised hits to be omitted.
