# Exact two-terminal factorization of ordinary-loop completions

The [two-class rank bounds](ordinary-loop-two-class-cuts.md) are necessary but not sufficient. When a fixed ordinary-loop quotient separates at two real vertices, its exact search also factors. This uses the same rank slack restriction, zero through four, but no template for the exceptional pieces.

Let the quotient have n real vertices, m available line slots, and slack e = 5m − (n−1). Delete two real vertices a and b from the **full incidence graph**. Each remaining component is a branch, even a line vertex with no interior real vertices. Each line belongs to exactly one branch. If branch i has z_i interior vertices, define two local tests for a chosen count t:

- **Cover:** identify a and b and require a connected cover of the z_i interior vertices and the resulting root. The slack for this call is w = 5t − z_i.
- **Join:** keep a and b distinct and require a connected cover of both and all the interior vertices. The slack for this call is w = 5t − (z_i+1).

A global completion exists exactly when we can choose one local result per branch, designate **exactly one** branch as Join and label the rest Cover, and have the local slacks sum to e. Cover does not prohibit its selected lines from also connecting a and b in the original graph; the designation charges a join once.

For necessity, take a simple path from a to b in a connected selection. Its interior is in one branch. In that branch any other selected component must touch a or b because it has no other way out; the joining path therefore gives a Join. In every other branch identifying the two terminals gives a Cover, for the same reason. All local slacks are nonnegative by the five-rank bound and their sum is 5m − (sum z_i + 1) = e. In particular the local solver **never** needs to handle slack above four. An apparent five-slack Cover at e=4 must instead be the distinguished Join, with local slack four. A line with only the two terminals and no interior vertices is a valid Join of local slack four if used.

For sufficiency, take the union of line choices from all branches. Branch line identities are disjoint. Each Cover connects its interiors to a or b, and the Join connects the terminals; hence all real vertices are connected. The sum of slack also forces the union to contain exactly m lines. A dynamic program over used slack and whether a Join has been selected composes the witnesses and rechecks the entire result. Local feasibility uses rank contractions and ordinary minimum-degree branching. Repeated use of a line is unnecessary and cannot occur in any feasible exact count under this slack cap: the second copy would spend five slack. A search cap raises an error rather than returning a negative.

## Replay

```sh
node research/dot/verify-ordinary-two-terminal.js
```

There are 1,400 seeded tests against literal subsets, 781 feasible and 619 infeasible, with two tested separator pairs per instance and every slack from zero through four represented. Across 2,800 pair tests, 748 have more than one remaining incidence component; the method also works with no nontrivial split. Additional controls check a terminal-only line at global slack four, two actual joining branches, and exact rejection of an eight-line fixture on 16 vertices. In that last fixture all 120 cheap pair capacity cuts pass; the exact split in two branches rejects in four local states. Each positive branch union is directly checked for connectivity and exact cardinality.

This is an exact reusable subsolver, not a new exclusion of a seven-episode length. Prefer it at genuine two-terminal splits with sizable separate branches; the controls do not establish a speed advantage on the existing Haruhi path banks.
