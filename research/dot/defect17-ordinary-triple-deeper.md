# Tightening ordinary triple row-loss bounds

This extends the [exact ordinary-triple tests](defect17-ordinary-triple-repairs.md). All roles are ordinary and nonborrowed, at their previously pinned caps for a fixed number of holes and internal links. The unrestricted playlist interval is unchanged.

For a triple previously known to require at least one combined lost row, test the three allocations with exactly one loss. For a triple already known to require at least two, test the six allocations with exactly two: both losses on the same member, or one each on two different members. An absence in every allocation raises the bound by one. Equal roles still occupy separate positions, so no allocation is missed even if some searches are equivalent.

The verifier constructs every normalized class footprint at the indicated row counts, using both catalogue traversals. It ignores the connection constraints, so any actual triple would be a disjoint packing in this relaxation. Normalize the first frame and test the two other frames independently over all label permutations. The only native engine change is to allow the additional allocation labels; both exact occupancy modes are identical to the previous proof. Replayed positive witnesses are independently checked by the previous Python audit. Large input shapes not in the certificate are not claimed.

The checked scopes contain 56 prior one-loss and 10 prior two-loss triples. Of these, 47 now require two losses and 7 now require three. Both engines reproduce 212 negative allocations and 16 positive disjoint witnesses. The joint census falls from 990,571 to 989,941, **630 fewer** relaxed arithmetic profiles, including **618** at retained weight at least 91.

## Replay

```sh
p=research/dot
c++ -O3 -std=c++20 "$p/verify-defect17-ordinary-triple-deeper.cpp" -o check-deeper
node "$p/verify-defect17-ordinary-triple-deeper.js" capD.txt capD_r.txt ./check-deeper deeper-grid.txt
python3 "$p/audit-defect17-ordinary-triple-witnesses.py" deeper-grid.txt "$p/defect17-ordinary-triple-deeper.json"
```

Optionally append `packing-only` or `census-only` to the Node command. The combined arithmetic replay counts case profiles in a relaxation, not actual playlists.
