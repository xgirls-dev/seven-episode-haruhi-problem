# C164: An unmarked eight-join exclusion, first three chains at deficit and loss 0, fourth deficit 0, fourth loss 2–4

Scope: deficit $U=24$, no marked connectors ($q=B=0$), no long penalty ($W=0$), no rotors ($K=0$), and no extra incidence slots. The open path has loss nine, nine A-chains and exactly eight length-three joins. Each of the first three chains has deficit and loss 0. The fourth deficit is 0 and fourth loss is 2 through 4, and the first corridor is 0 or 6, numbered from zero in the pinned enumerator. All other joins are unrestricted.

The complete census using first corridor 0 produces 82 distinct normalized masks, each with 480 classes. A completion needs 48 six-class ordinary rings. Native and independent integer-bitset checks show that no mask covers all 720 classes even after adding the union of all ordinary rings that meet it in at most one class.

The checked transposition of symbols 5 and 6 preserves the initial set of classes and the ordinary-ring catalogue and exchanges the first-corridor target permutations. It preserves all subsequent chain deficits and losses, so the result transfers to first corridor 6.

[C159](../C159-unmarked-eight-join-corridors-06-second-flat-third-0-loss-1/STATEMENT.md) and the preceding certificates cover the other first-three-chain possibilities in this family. [C160](../C160-unmarked-eight-join-corridors-06-three-flat-fourth-8-24/STATEMENT.md) covers fourth deficits 8–24. [C161](../C161-unmarked-eight-join-corridors-06-three-flat-fourth-4-7/STATEMENT.md) covers fourth deficits 4–7. [C162](../C162-unmarked-eight-join-corridors-06-three-flat-fourth-2-3/STATEMENT.md) covers fourth deficits 2 and 3. [C163](../C163-unmarked-eight-join-corridors-06-three-flat-fourth-1/STATEMENT.md) covers fourth deficit 1. Fourth deficit 0 and loss 0–1 with this prefix, and other join counts, remain outside scope. The unrestricted lower bound is unchanged.

The census uses one shard. The split guard can reject no recursion with one shard because the ticket modulo one is always zero, and shard zero accepts every eligible terminal state.

To replay from a full checkout, run `sha256sum -c SHA256SUMS && bash verify.sh` here. This requires Bash, Node.js, Python 3 and a C++20 compiler (override with `CXX`).
