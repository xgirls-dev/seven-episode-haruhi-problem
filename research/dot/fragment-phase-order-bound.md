# Reallocate all phases at a fixed circular-class visit order

For each of the 98 [catalogued 5,905 words](../sol/delivery/catalogue.txt), take the first occurrence of each permutation and divide their order into maximal runs of seven-symbol rotations. The resulting list of circular-class visits is fixed in this search. Each class has either one complete visit or exactly two proper visits. We allow both phases and both lengths of every split class to change simultaneously. We also allow all seven phases of every complete visit independently. This scope does not permit inserting, deleting, or reordering visits.

For a split class, the first visit can start at any of its seven phases and have length 1 through 6. The second visit must then cover the complementary cyclic interval in the same direction. At an intermediate cut, store the first visit's choice for each open split class and the most recent endpoint phase. The next occurrence either opens a new choice, consumes its fixed complement, or traverses one complete visit. At each state retain only the minimum cost: future choices depend on the open intervals and the most recent endpoint, not on any earlier phases. The total within-visit contribution is always (5,040-#\text{visits}).

There is a cheaper lower bound. Permit the two visits of each split class to choose their proper cyclic intervals independently, without asking whether these intervals cover that class. Still use the fixed within-visit contribution of every legal word. Given a prefix endpoint phase, minimize over every possible next start and end phase. The relaxation includes every legal assignment, so it cannot raise the minimum; equivalently, its suffix prices can prune the exact interval-state search.

**The relaxation is already sharp on all 98 visit orders.** It returns 5,905 even without complementary-interval consistency. The exact packed-frontier scan also completes all 98 orders at 5,905, reconstructs a legal optimal word for every input, and verifies all 5,040 permutations. A separate Python implementation uses forward phase prices and literal character overlaps, rather than the packed scan's suffix prices and integer encodings. It checks every relaxed bound independently, and can also check the reconstructed words.

This excludes a decrease based solely on changing how any number of visits phase or split at these fixed orders. It is not an unrestricted length bound.

## Replay

```sh
p=research/dot
w=$(mktemp -d)
c++ -O3 -std=c++20 "$p/scan-fragment-phase-frontier.cpp" -o "$w/frontier"
split -a 3 -d -l 1 research/sol/delivery/catalogue.txt "$w/seed-"
HARUHI_FRONTIER_MATERIALIZE=1 "$w/frontier" 1000 5905 240000 22000000 "$w/out" "$w"/seed-*
python3 "$p/verify-fragment-phase-order-bound.py" research/sol/delivery/catalogue.txt "$w/out"
```

The native fields after the input path are span cutoff, visit count, unlocked splits, maximum number of open splits, peak frontier states, transition attempts, exact length, limit-hit index, and relaxed lower bound. An exact-length value of `-1` is an incomplete computation, not an exclusion. A limit-hit index of `-1` indicates completion.
