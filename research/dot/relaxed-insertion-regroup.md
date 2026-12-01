# Let all outside split visits change phases during insertion-line regrouping

This strengthens the [flexible regrouping scan](flexible-insertion-line-construction-search.md) on the same pinned 98 words. As before, remove all visits of two to six consecutive classes on an insertion line and reinsert those classes as one contiguous group. Inside the new group every order and phase assignment is allowed. The visits outside the new group retain their order. Complete and fragment modes have the same scope restrictions as before.

The earlier search held each proper outside fragment fixed. Here we also allow every proper outside fragment to change **both phase and length**, simultaneously. We deliberately drop the requirement that two visits to the same outside class cover complementary intervals, so the scan finds a lower bound on every real phase assignment. Every actual complete covering assignment has within-visit contribution (5,040-r) if there are (r) visits after regrouping. The relaxation keeps this constant even for independent phase choices that would not collectively cover all 5,040 permutations.

An outside visit of length seven has ending phase (s-1) after start phase (s) (modulo seven). A proper fragment can use any ending phase except (s-1). This yields independent seven-state forward and backward phase prices. The previously verified exact endpoint route table still computes the internal minimum for the contiguous group. Joining these three prices gives the relaxed optimum at each allowed placement; the early lower screens only drop endpoint constraints.

## Result and checks

All ten combinations of mode and width were run against all 98 catalogue words. Out of **1,473,745,363** eligible seam positions, 753,709 reached detailed phase pricing and 30,338 internal endpoint pairs were compatible with the budget under the separate minima. **No placement reached a relaxed score of 5,904.** Thus none can yield a covering word that short, even with all the retained proper fragments rephased and split lengths reassigned.

For controls, use a higher cap and price eight explicit reordered routes in each of ten scopes. A separate literal Python scan rebuilds the insertion line and the complete edited visit order, holds the specified internal route fixed, and prices all outside starts and ends directly. Its scores match all 80 controls. The census records the checks at the 5,904 cap. This is a finite neighborhood result, not a general minimum.

## Replay

```sh
p=research/dot
c++ -O3 -std=c++20 "$p/scan-flexible-split-relaxation.cpp" -o /tmp/check-relaxed-regroup
python3 "$p/replay-relaxed-insertion-regroup.py" research/sol/delivery/catalogue.txt \
  /tmp/check-relaxed-regroup "$p/relaxed-insertion-regroup-census.json"
```

Append, for example, `fragment 2` to replay one width and mode. The wrapper verifies the pinned catalogue, the exact internal routing tables against literal enumeration, the eight independently priced positive controls per scope, and the aggregate census.
