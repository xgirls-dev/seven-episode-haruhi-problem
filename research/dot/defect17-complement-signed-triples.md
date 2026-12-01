# A stronger signed complement screen using three consecutive labels

This is a necessary condition for disjoint circular-class footprints. It is independent of how those footprints were generated. It is not an exclusion of a new Haruhi arithmetic profile by itself.

Fix a directed consecutive triple (a,b,c) of distinct labels. Glue the directed triple into one object. There are 5 objects left on the circle, so precisely (5-1)! = 24 of the 720 circular classes contain that triple. Swap any two of the four labels outside it. This pairs the even and odd classes, leaving 12 of each. Parity is well-defined because rotating seven labels has even sign.

For a fixed footprint, count even and odd hits at each of the 210 ordered triples. If two footprints can be relabeled to be disjoint, the first vector must fit coordinatewise within the complement of the second, with limit 12 in each sign channel. Odd relabeling swaps the two channels simultaneously everywhere. At full load, the fit must be equality.

Group by ordered (a,b), giving 42 rows of five paired counts each. A necessary relaxation compares two rows by a bipartite injection of their five cells, preserving both coordinates in each pair. Then all 42 rows must themselves admit a bijection with that row predicate for one common global sign choice. Check parity population as well. A genuine label permutation gives all required bijections. Their existence can still give a false positive, since this test forgets a common consistent relabeling of ordered pairs and remaining labels.

The synthetic controls construct two distinct three-class footprints with **identical absolute signed adjacency counts**. Put one against the complement of the other: the signed adjacency condition passes, but the signed triple condition fails at total loads 720 and 719. The direct orbit check also rejects. Exact positive and odd-relabeled controls pass at both loads. Neither synthetic result is a claim about an actual defect-17 profile.

```sh
python3 research/dot/audit-defect17-signed-triple-controls.py
```
