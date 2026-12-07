# C206: An unmarked nine-join exclusion, two zero chains and third deficit 4–7

Scope: deficit $U=24$, no marked connectors ($q=B=0$), no long penalty ($W=0$), no rotors ($K=0$), and no extra incidence slots. The open path has loss nine, ten A-chains and exactly nine length-three joins. As in [the zero-rotor analysis](../../research/dot/README.md#deficit-24-initial-slices-of-the-zero-rotor-branch), reversal permits the canonical orientation where the first chain's deficit is at most the last's. This certificate covers canonical first and second chains with deficit and loss both zero, normalized first corridors 0 and 6, and third-chain deficit from 4 through 7.

Enumerating corridor 0 gives 16,016 distinct normalized masks of 510 classes. A completion requires 42 ordinary rings. Native and independent integer-bitset checks agree that rings meeting each path in at most one class cannot cover all required classes.

As in [C147](../C147-unmarked-eight-join-first-0-loss-0-corridors-06-second-8-24/STATEMENT.md), the verifier checks the label swap 5 ↔ 6 in zero-based labels. This preserves the first chain’s class set, exchanges the two ordered corridor targets, and maps the ordinary-ring catalogue to itself. Applying the swap to every subsequent permutation preserves overlaps, join count, deficits and losses, and disjointness from the first chain’s class set. Thus it transfers the exclusion to corridor 6 without transferring any eight-join census to this nine-join case.

[C204](../C204-unmarked-nine-join-first-0-loss-0-corridors-06-second-0-loss-1/STATEMENT.md) closes second loss 1 and links the preceding exclusions. [C205](../C205-unmarked-nine-join-corridors-06-two-flat-third-8-24/STATEMENT.md) covers third deficits 8–24. After two zero chains, third-chain deficits 0–3 remain open. Other join counts are outside this certificate's scope. The unrestricted lower bound is unchanged.

From a full checkout run `sha256sum -c SHA256SUMS && bash verify.sh` here. The verifier regenerates the bank, cycle catalogue and complete scoped mask set. It requires Bash, Node.js, Python 3 and a C++20 compiler (override with `CXX`).
