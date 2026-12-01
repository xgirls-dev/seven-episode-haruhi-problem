# Exact terminal partitions for ordinary-loop completions

The [two-terminal factorization](ordinary-loop-two-terminal-factorization.md) extends to a separator of any size, with a different state: the exact partition of its terminals induced by each local selection. The proof is independent of the shape of the exceptional pieces. The runnable checker below supports two through five terminals and zero through four units of global rank slack.

Let the quotient have n real vertices and m ordinary line slots, and let e = 5m − (n−1). Delete the k real vertices of a terminal set S from the full incidence graph. Each remaining component is a branch, including line vertices with zero interior real vertices. All lines belong to exactly one branch. Put z_i for its interior vertex count. In a connected selection, every component in a branch, before any further contractions, must touch a terminal. Thus the selected lines in branch i induce a terminal partition P_i: each component contains one block of P_i and no other terminals. Unused terminals are singleton blocks. If P_i has b_i blocks, the local rank requirement is z_i + k − b_i and its waste for t_i selected lines is

`w_i = 5t_i − (z_i + k − b_i) ≥ 0`.

The cumulative terminal partition Q is obtained by joining the partitions already chosen. On adding P_i, charge the local waste w_i plus the redundant terminal rank

`(k − b_i) − (blocks(Q) − blocks(Q join P_i)) ≥ 0`.

The subtraction counts how many of the locally achieved terminal merges are new after the earlier branches. If the terminal partition is connected in the end, the rank increments telescope to k−1, and the total charge is exactly `5*sum(t_i) − (n−1)`. Thus:

1. A global completion restricts to local profiles that glue to the one-block terminal partition with charge e. Every local waste is within [0,e].
2. Conversely, a compatible profile selection reaching that state gives an actual connected union. Every branch component is incident with a terminal, every terminal is connected to the others, and the exact charge forces sum(t_i)=m.

At e≤4, each local partition admits at most one slot count worth considering: another ordinary line adds five units of waste. Repeated use of a line is impossible in any accepted completion because it would spend five units and gain no rank.

## Local profile verification

For a prescribed partition, give each terminal its block color. A contraction cannot merge different terminal colors. A contraction of a line on q current vertices has rank q−1, so lines with q<6−w cannot be used. A component without a terminal, or a component containing only part of its terminal block, must participate in some later selected line. Choose such a component of minimum degree and branch over its possible lines. The exact local goal has one component per color and no unanchored component, with exactly the planned slot count. This enforces the whole partition, rather than assuming that a connected test after an artificial identification distinguishes two possible terminal joins. A cut that exceeds the node limit raises an error, not a rejection.

## Replay

```sh
node research/dot/verify-ordinary-terminal-partitions.js
```

The checker matches literal subset enumeration on 2,000 seeded cases, 500 for each supported terminal count. Of these, 1,103 are feasible and 897 are not; 839 split into multiple incidence components. It checks reconstructed positive selections for connectivity and exact count.

One control has three branches joining the three pairs of a terminal triangle: every local waste is zero, but the total waste is one because the third join is redundant. The strict negative control has 16 real vertices and three terminals. No real pair disconnects its incidence graph, and every pair capacity test passes. Its two branches are individually feasible, but each can only join the same two terminals. The partition composition therefore rejects, agreeing with literal enumeration. This is a stronger exact tool for fixed quotients, not a new bound on the seven-episode minimum.
