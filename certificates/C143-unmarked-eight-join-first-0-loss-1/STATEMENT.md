# C143: An unmarked eight-join exclusion, first deficit 0, first loss 1

Scope: deficit $U=24$, no marked connectors ($q=B=0$), no long penalty ($W=0$), no rotors ($K=0$), and no extra incidence slots. The open path has loss nine, nine A-chains and exactly eight length-three joins. In canonical reversal orientation the first deficit is 0, and this certificate covers first loss 1, with no additional restrictions on joins. The pinned bank has first losses 0 through 4 at deficit 0.

The complete scoped census produces 50,745 distinct normalized path masks, each with 480 classes. A completion needs 48 six-class ordinary rings. The native and independent integer-bitset checks agree that the union of the path and every ordinary ring intersecting it in at most one class is incomplete for all masks.

[C140](../C140-unmarked-eight-join-first-1-loss-2/STATEMENT.md) and the preceding certificates exclude positive canonical first deficit in this family. [C141](../C141-unmarked-eight-join-first-0-loss-3-4/STATEMENT.md) handles first losses 3 and 4. [C142](../C142-unmarked-eight-join-first-0-loss-2/STATEMENT.md) handles first loss 2. First deficit 0 with first loss 0 and other join counts remain outside scope. The unrestricted lower bound is unchanged.

From a full checkout run `sha256sum -c SHA256SUMS && bash verify.sh` here. This requires Bash, Node.js, Python 3 and a C++20 compiler (override with `CXX`).
