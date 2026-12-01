# Rank budget and separator cuts for ordinary six-cycle completions

This is an exact alternative to the existing assigned-class cover search for **fixed** supplementary paths and exceptional cycles. It does not enumerate new paths or exceptional cycles. It does not establish a new length bound.

An ordinary period-six cycle rotates a six-symbol circular order. Its six mandatory circular classes are the six insertions of the seventh letter into that order; their set is one [ordinary insertion line](ordinary-row-hole-lattice.md). Start with the path and the exceptional cycles. Join two of these anchors if they share a circular class or the same repeated-letter state, and take transitive closure. Contract every resulting connected anchor to one vertex. Keep one separate vertex for each uncovered circular class. The remaining problem is to select the given number (m) of ordinary insertion lines so that the quotient hypergraph is connected. Connectivity on this quotient is enough: reincluding the mandatory permutation cycles connects the full directed multigraph, which remains balanced except for the given path's endpoints, so its Euler trail supplies the word. Positive controls rebuild the actual trail and verify every permutation.

## Contractions and residue cuts

For (n) current vertices and (m) cycle slots, the remaining rank budget is (e=5m-(n-1)). The checker covers (0\le e\le4). A projected line on (b) distinct current vertices reduces their number by (b-1) and spends exactly (6-b) units of (e). Thus any unused line with too few distinct vertices can be removed. For (e=0), every chosen line must connect six distinct components; the selected incidence graph is a spanning tree. For positive (e), the excess counts the ranks lost to repeated contacts after contraction. A repeated selection of the same labelled line would spend five units with no rank gain, so it cannot be useful in the stated budget.

The search may choose any current vertex and branch over its incident lines; some incident line must appear in a connected completion. A line that is an articulation vertex in the incidence graph is forced: deleting it would disconnect real vertices even using all other lines. Degree-one real vertices also force their only incident line. Two cheap cuts use the rank residues:

- At a real articulation vertex, delete it and let (z_i) be the number of real vertices in each remaining branch. No ordinary line connects two different branches except through the articulation vertex. Connecting the branch to that vertex needs rank (z_i), so its rank waste is at least the least nonnegative residue of (-z_i\pmod5). Sum these over the branches.
- For a forced line on (b) projected endpoints, delete its incidence node. In a remaining component with (z_i) real vertices and (t_i) of the line endpoints, first contract the forced line. The component then needs rank (z_i-t_i) to join the collapsed endpoint. The total waste is at least (6-b) plus the least nonnegative residues of (-(z_i-t_i)\pmod5) for all components. Reject if this exceeds (e).

These are lower bounds on waste, not assumptions that the branch contains no cycles. The checker reports its truncation separately; a node cap is not a negative answer.

## Checked scopes

- All **940** archived path/single-cycle cases in `continuation/attachment-pairs.jsonl` were independently rejected in 1,445 search states. Four cases were rejected by the forced-line residue cut.
- All **7** archived period-104 cases were rejected in 11 states. Neither bank hit the node cap.
- Twelve actual saved record paths and eight positive-slack variants (append one or two rotations) yielded connected completions. The checker expanded every positive completion and directly verified all 5,040 permutations.
- 720 small synthetic graphs were compared with literal enumeration of all line subsets of the required size: 515 positive and 205 negative. Both with and without the residue cuts, the decisions match the literal check. There is also a specific impossible separator-residue fixture.

These repeat two previously closed attachment banks. They validate the contraction and modular cuts; they do not exclude any additional unrestricted playlist length.

## Replay

```sh
p=research/dot
head -n12 continuation/record-open-paths.txt >/tmp/record-path-first12.txt
python3 "$p/verify-loop-rank-budget.py" continuation/attachment-pairs.jsonl \
  continuation/attachment-104-pairs.jsonl /tmp/record-path-first12.txt \
  "$p/rank-budget-positive-slack-controls.jsonl"
```

The main candidate bank has SHA-256 `1819e46af1eaaf3db89ad94c8aecd71c4aa25d7cb009e127caa5a8f098a62e07`. The core implementation uses only Python's standard library.
