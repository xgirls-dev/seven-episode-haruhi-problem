# Eight joins at weight nine require deficit at least 44 at 5,901 plays

**Scope.** A shortest 5,901-play candidate with seven T3 joins and one T4 join must have corridor deficit U ≥ 44. This is the eight-join family at long-join weight nine. It does not exclude U = 43 for nine T3 joins, or rule out the length 5,901. The unrestricted interval remains **5,901–5,905**.

The [C987 accounting](../C987-5901-weight-nine-eight-joins/STATEMENT.md) already excludes U ≤ 42 in this family. At U = 43 the nine disjoint blocks have total excess 8 and at most five q seams. No repeated rotation-class slots are allowed except their prescribed q endpoint mergers. Ordinary exterior rings may be needed; the test rejects the open path before any ring constraints.

Generate the complete block bank through excess eight. It contains 115,727 spellings; the repeat and resource filters retain 115,683. Exact resource accounting admits 51,564 possible first spellings. Normalizing by reversal leaves 851 first spellings. The independent pair-of-endpoints census verifies every admitted root. The search is exactly the C987 normalized mask search: checked relabelings, one length-four join, all legal resource budgets including B and q, and every admitted join endpoint with bad intermediate windows. Rejecting candidate groups only uses intersections shared by every member.

Every admitted root was exhausted. The recorded computation reused the finished prefixes of capped jobs; unfinished roots were restarted, not counted. The manifest records disjoint root ranges and their actual per-root log digests. The verifier reruns those ranges without caps, and compares the digests and terminal counts. None gives a full nine-block path.

Run `python3 certificates/C988-5901-weight-nine-eight-joins-u43/verify.py` with Python 3 and a GNU-compatible C++20 compiler. Use `--smoke` to regenerate the bank, check both root censuses, replay the prior literal control, and audit the range coverage without replaying the whole target.
