# C140: An unmarked eight-join exclusion, first deficit 1, first loss 2

Scope: deficit $U=24$, no marked connectors ($q=B=0$), no long penalty ($W=0$), no rotors ($K=0$), and no extra incidence slots. The open path has loss nine, nine A-chains and exactly eight length-three joins. Reversal allows the canonical orientation where first-chain deficit is at most last-chain deficit. Here the first deficit is 1 and the first-chain loss is 2, with no restriction on either the first corridor or subsequent joins other than the stated scope. The pinned bank has first-loss values 2 through 6 at deficit 1.

The verifier regenerates all 22,978 distinct normalized path masks, each with 480 classes. A completion would require 48 six-class ordinary rings, each meeting the path in at most one class. Both the native and independent integer-bitset checks show that the union of the path and all eligible ordinary rings omits at least one required class for every mask.

[C137](../C137-unmarked-eight-join-first-2-loss-0-corridor-0-second-0-3/STATEMENT.md) and its preceding certificates exclude canonical first deficits of at least 2 in this family. [C138](../C138-unmarked-eight-join-first-1-loss-5-6/STATEMENT.md) covers first losses 5 and 6. [C139](../C139-unmarked-eight-join-first-1-loss-3-4/STATEMENT.md) covers first losses 3 and 4. Together these checks exhaust first deficit 1, since the bank has no other first-loss values at that deficit. First deficit 0 and other join counts remain outside scope. The unrestricted lower bound is unchanged.

From a full checkout run `sha256sum -c SHA256SUMS && bash verify.sh` here. This requires Bash, Node.js, Python 3 and a C++20 compiler (override with `CXX`).
