# Two-class separator bounds for ordinary six-cycle completions

The [ordinary-loop rank test](ordinary-loop-rank-budget.md) can reject at a single articulation vertex or force an articulation line. That does not exhaust separator obstructions. The following cuts apply to a fixed quotient with any anchors, without assuming a particular shape or using a saved word. They do not prove a new playlist length lower bound.

Let the real vertices of the quotient be the required classes and contracted anchors, and let each line be an available ordinary six-cycle. The incidence graph includes one extra vertex per line. There are `m` line slots and `n` real vertices; as in the earlier checker, this application has rank slack `e = 5m - (n-1)` between zero and four.

## Collapse a separator

Delete any nonempty set `S` of real vertices from the full incidence graph. Let `z_i` be the number of surviving real vertices in remaining component `i`. Every available line belongs to exactly one component, including a line with no endpoint outside `S`. Consider any connected selection, identifying the vertices of `S` to a single root. Its lines assigned to component `i` must connect the `z_i` interior vertices to that root, since they have no other way out. Each line decreases the number of components by at most five. Consequently

`sum_i ceil(z_i / 5) <= m`.

This holds even when the original graph has no articulation vertex. For each first deletion, a low-link traversal counts the sizes cut off at every possible second deletion. Including the untouched connected components gives all two-class bounds in `O(n(n + I))` time, where `I` is incidence-graph size. A separate traversal that explicitly deletes both vertices verifies the reported branch sizes.

## Use actual ranks and charge a connection between the two anchors

A line on `q` distinct real vertices has rank at most `q-1`. If it touches both deleted vertices of a pair, its rank after identification is at most `q-2`. Replace each branch's ceiling by the fewest largest projected line ranks whose sum reaches `z_i`. We may use each available line at most once in this sum: a repeated selection has zero additional rank and would consume five units of slack. Bounds computed using largest ranks do not assume that all those ranks are simultaneously achievable.

At least one branch must join the two members of the pair before identification. To see this, take a simple path between them in the connected selection. Its entire interior lies in a single branch, or in an incidence vertex representing a line touching only the pair. In that branch, every selected connected component must meet one of the two anchors, and the chosen path joins the anchors; the required original rank is therefore `z_i+1`. For each possible joining branch take the larger of its projected slot bound and the number of largest **original** ranks needed to reach `z_i+1`. The smallest extra charge over all possible joining branches is a valid global addition. Requiring that all available lines in that branch collectively touch both vertices is safe, though not sufficient for connectivity.

## Checks

- A dense 16-vertex fixture has no single articulation among real vertices or lines. Deleting a pair yields interior branch sizes 6 and 8, demanding four lines when there are three slots.
- In a second 16-vertex fixture every singleton and every pair pass the rounded count bound. A five-vertex branch meets the outside only via two six-lines, both touching both removed vertices. Each offers projected rank at most four, so that branch needs two slots and the other branch needs two more. Literal subset enumeration confirms the three-slot instance is impossible.
- Of 960 seeded small instances, 406 are feasible by literal subset enumeration. The fast pair scan exactly matches literal separator deletion in all 960 cases. The rounded pair bound rejects 271, including 49 that pass every singleton bound. The capacity bound rejects 341, including 70 not caught by any rounded pair bound. Neither rejects any feasible instance.
- This is not an empirical speed improvement for the existing path banks: the first 100 old attachment cases included 87 rejected already by a singleton cut and no extra pair rejections. A one-first-vertex capacity pilot did not reject any additional cases among the 31 recent candidates or the first 35 old attachment cases. All eight positive-slack record controls passed these cuts. The new bounds are optional and should be tried on genuinely hard branches rather than added to every node of the existing degree-based search.

Replay the tests and the available input sample:

```sh
python3 research/dot/verify-two-class-rank-cut.py --limit 35 --capacity-first 1 \
  continuation/attachment-pairs.jsonl research/dot/rank-budget-positive-slack-controls.jsonl
```
