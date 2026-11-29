# Two simultaneous anchored splices

This excludes improvement within specified two-splice neighborhoods of the
85 length-5905 words in `directed-cuts-seeds.tsv`. It is not a global lower bound.

Scan all valid seven-symbol permutation windows of each input, recording start
positions. Fix four anchor occurrences A, B, C, D in increasing start order.
Replace A-to-B and C-to-D independently, keeping the original prefix through
A, middle B-to-C, and suffix from D. Literal windows B and C are allowed to
overlap: the whole unchanged middle still extends from the start of B to the
end of C. Anchors are occurrences, not necessarily different permutations.

Two scopes:
- Exhaust the choices with each gap at most 30 in the occurrence list, outer
  distance greater than 57 in that list, and at least one order with its two
  occurrences split strictly inside A-to-B and C-to-D. The outer condition
  avoids the already certified width-57 single-splice scope.
- For each seed, deterministically sample 96 distant pairs, each gap from 12
  through 30 occurrences and the starts of B and C at least 384 symbols apart.
  This family is sampled, not exhausted.

Let M contain each order for which every occurrence lies strictly inside one
of the two changed intervals. In particular, a repeated order can belong to
M without appearing in either single-splice missing set. Any improved word
needs at least one occurrence of each member of M, on one route or the other:
every original window start outside the open intervals is entirely within a
fixed literal section, and any new window not in a fixed section is a route
visit. Assign one visit per order to the route that covers it and discard
extra visits from the list. For adjacent visits, the maximum suffix/prefix
overlap gives a distance at most their actual start separation, even if other
windows intervene. Thus an improvement gives two anchored paths covering M
exactly once with combined cost at most the original combined start distance
minus one. Conversely, spelling two such paths by overlaps and keeping the
fixed sections constructs an improvement; the checker verifies it literally
before reporting it. This uses the full valid-window list of each seed.

The square cost matrix has rows A,C,M and columns B,D,M. Forbid each internal
self-loop. A perfect assignment lower-bounds the paths, since it also allows
closed internal cycles and swapped terminal anchors. The replay checks a
feasible integer dual equaling every assignment cost. For an assignment of
value v and target b, any valid candidate has total reduced cost at most b-v.
All reduced costs are nonnegative. A required internal vertex must lie on a
correctly anchored route within that slack; separate shortest distances from
the start and to the end give a lower bound even if the concatenated route
repeats vertices. Each internal cycle needs an exit, as does each path
assigned to the wrong end (its proper end is outside that component). Their
rows are disjoint, so sum the cheapest reduced-cost exits. If left unresolved
by these checks, choose an offending current component. Every legal path
pair omits at least one incumbent edge there. Partition by the first such
omission, forcing all earlier edges. Rows with no other affordable successor
must keep their edge, so are excluded from the branch list. A capped search
is unknown, never an exclusion.

Replay (Python 3 with NumPy and SciPy):
```sh
python research/dot/verify-paired-splices.py \
  research/dot/directed-cuts-seeds.tsv /path/to/verified-seeds --node-cap 256
```
Inputs use the same files and manifest as the single-splice replay. The
checker runs brute-force controls for small two-route instances and verifies
the split-repeat enumerator against explicit enumeration on small inputs.
The `assignment` column counts all pairs decided in one search node, including
the reduced-cost path and exit tests, not just the plain assignment relaxation.

## Result

All 32,330 split-repeat pairs outside the earlier width-57 test and all
8,160 sampled distant pairs were excluded. None reached the node cap. This
does not exclude every distant pair, edits with free endpoints, or shorter
words unrelated to these seeds. The best witness remains 5,905.
