# A second capped-support packing screen

Start with the [first nonborrowed capped-support screen](defect17-capped-support-packing.md). Among the remaining tight high-weight signatures, select 24 with retained weight below 102 and at most 5,000 combinations of normalized capped footprints. The [frozen manifest](defect17-capped-support-expanded.json) records the selection. As before, a tight profile requires all its listed pieces to attain their caps.

The two exact geometry modes find no disjoint packing for any of the 24 supports. There are 155 distinct proper submultisets of at least two pieces. Twenty-two were already tested in the previous certificate; the remaining 133 are replayed here. The mask and explicit-mark counts agree through all 157 new searches, with 241,479,366 attempted placements in each mode and no search cutoff.

Minimizing the combined forbidden multiset family adds 19 pairs and 18 triples. The previous 61 rules remain, so there are now 68 pairs and 30 triples. Each rule applies only to nonborrowed pieces attaining the tested raw caps. The search never assumes that a packing would suffice to form an actual retained configuration.

The mixed profile counts change from [304267,471969,212049,16119] to [304267,471841,211760,16025], removing 511. The counts at retained weight at least 91 change from [263617,417204,194601,16119] to [263617,417118,194375,16025], removing 406. This is a mixed relaxation only; the overall 5,901–5,905 range is unchanged.

```sh
c++ -O3 -std=c++20 research/dot/verify-defect17-capped-support-packing.cpp -o /tmp/haruhi-capped-support
node research/dot/verify-defect17-capped-support-expanded.js capD.txt capD_r.txt /tmp/haruhi-capped-support /tmp/haruhi-expanded-support
```

Append `rules-only` to check the expanded input and geometry without rerunning the previous rules and the census.
