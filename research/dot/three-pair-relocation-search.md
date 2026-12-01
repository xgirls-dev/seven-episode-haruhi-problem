# Insert the three pairs of a line trade independently

This is a finite construction search on the 98 pinned 5,905-play words. It is not a lower bound for other circular-class visit orders.

Starting from a catalogue word, extract its first-occurrence rotation runs (as in the [one-group scan](flexible-insertion-line-construction-search.md)). For any one insertion line, remove every run of its six circular classes. Use either of the two adjacent-pair perfect matchings from the [twelve-hole trade](ordinary-row-twelve-hole-trades.md). Each pair gets two whole-class blocks connected by a weight-two seam. Check all 98 ordered phase possibilities for each adjacent pair (two orders and seven phases for each member); exactly two have weight two. Unlike regrouping the entire line, the three pairs can be inserted at separate seams and in any order, including multiple pairs at the same seam. All other classes stay in their given order; complete outside classes can rephase independently, proper outside fragments cannot.

In fragment mode, at least one of the removed classes must have multiple original runs. In complete mode all removed classes must already be whole runs and the removed runs cannot have been consecutive as a block. In both modes all eligible lines, both matchings, all allowed tight pair phases, and every interleaving of three pairs and the fixed outside sequence are tested. Pairs themselves are not split.

The dynamic program records the consumed outside prefix, the subset of already used pairs, and the most recent event and phase. At a state, append the next outside block at any allowed phase or a previously unused pair at either of its two phases. The cost only depends on that state and the next event; a more expensive path to the same state cannot help. Each pair contributes its internal two-letter connection in addition to the external connection. For independent controls, on three small real contexts per mode, literally enumerate the three pair orders, their weakly ordered insertion gaps and all block phases, without using the used-subset recursion. The resulting minima match.

## Results

| Mode | Line-matchings tested | Best result over each of 98 source words |
| --- | ---: | --- |
| Fragment | 55,258 | 5,906 on 80, 5,907 on 18 |
| Complete | 99,134 | 5,905 on all 98 |

No word shorter than 5,905 appears in this neighborhood. There are 147 tied line-matchings in complete mode (not a count of distinct words). The emitted minimizing representative is checked against the existing catalogue and for all 5,040 permutations.

## Replay

```sh
p=research/dot
c++ -O3 -std=c++20 "$p/scan-three-pair-trade-relocation.cpp" -o /tmp/check-three-pairs
python3 "$p/replay-three-pair-trades.py" research/sol/delivery/catalogue.txt \
  /tmp/check-three-pairs "$p/three-pair-trade-census.json"
```

Append `fragment` or `complete` to replay one mode. The wrapper verifies the catalogue SHA-256, independent literal controls, pinned result census and any output witness.
