# Separate ordinary attachment regions before branching

Scope: all still-unplaced components are ordinary one-row attachments. For a mixed complement, first fix the exceptional placements and their physical entries, or use a model that includes their actual host/ownership relations. The test concerns completion given retained entries, not the existence of those retained pieces.

## Necessary count on each reachable region

Start with the [ordinary host reachability test](residual17-ordinary-fibers.md). Let `A` be the classes that may still be omitted, and `M` the subset that must be omitted. Allow each ordinary tile with all five owned classes in `A`, excluding blocked slots and any incompatible known retained phase. From potential retained roots, follow such tiles from host to owned classes.

Join a reachable tile's host and owned classes in an undirected graph. Every actual remaining ordinary attachment lies wholly in one connected region of this graph. If region `i` has `m_i` required omissions and `a_i` reachable allowed omissions, its number of ordinary attachments is at least `ceil(m_i/5)` and at most `floor(a_i/5)`. The sum of those intervals must contain the total remaining number. In particular, for a fixed complete missing mask every region's missing count must be divisible by five. Global divisibility alone misses this restriction.

For the exact fixed-mask case, the regions also give independent [rooted-forest](residual17-ordinary-forest.md) subproblems. The replay restricts each forest search to its reachable fibers, so a candidate cannot use a host from another region. If each regional forest exists, they can be combined: their classes and slots are disjoint across regions and each attaches to its own retained roots. In a partial state, the intervals are only a necessary check.

## Replay on a recorded playlist and separated negatives

The checker independently parses [Teodorescu's 5,905-play word](../../witness/teodorescu-5905.txt), verifies all 5,040 orders appear, and finds 37 literal occurrences of the ordinary detour with 185 distinct owned circular classes. It verifies all seven actual phases and positions of every owned class, the two parent-slot endpoints, and the retained entry phase that permits each detour. The 37 parents are distinct and none is owned by one of these detours.

It compares the factored solver with the original exact solver on 222 fixed-mask combinations of one to six of these real detours, all feasible. Another 222 partial states keep those known completions available and are all retained by the new check. The same replay constructs 120 negative controls whose missing classes all pass support and root reachability. In each, the 25 missing classes split into regions of 8, 8 and 9; the regional count rejects before exact search, and the original exact solver independently rejects each.

This validates a search reduction and an exact factorization. It does not imply that any unresolved cost-137 retained geometry realizes those controls or improve the playlist-length bound.

```sh
node research/dot/verify-residual17-ordinary-islands.js
```
