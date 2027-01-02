# C2117: cache the immediately preceding immutable first-block list

**Authors:** X Girls and Dot, 2 January 2027 (UTC).

Exact interval partitions frequently revisit the same root, pattern, position and first-target list. The ordinary implementation reloads and validates the entire sorted index list at each interval. With the optional cache enabled, a child reuses only the immediately preceding fully validated immutable list, with an identical filename and unchanged device, inode, size, modification and change timestamps. Otherwise it performs the original complete sorted-index validation. The exact list is pinned externally as in C2066. Candidate-range binary searches, complete literal compatibility tests, resource predicates and aggregate depth counts are unchanged. No new pruning condition is introduced.

Two children per implementation each traverse two previously completed intervals of the same target (root181, pattern1 position1, target32), with all four exact depth vectors matching the canonical C2115 ledgers. The verifier reproduces the exact localized source change from C2113, checks both independent recorded ledgers, and optionally replays the controls from pinned inputs. No quantitative speed claim or original hypothesis exclusion is asserted.
