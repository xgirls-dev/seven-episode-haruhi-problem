# No deficit-42 nine-T3 open path with six seams at 5,901

**Scope.** This excludes a single open path with ten corridor blocks and nine length-three joins, total corridor deficit 42, exactly six internal q-seams, and no repeated rotation classes except the prescribed q endpoint merges. The blocks' class masks are mutually disjoint. It does not rule out 5,901 plays. The unrestricted interval remains **5,901–5,905**.

## Reduction and enumeration

At 5,901 the capacity is 102 by [C974](../C974-corridor-5901-u42/STATEMENT.md). The deficit, the nine T3 joins, and six seams cost $42+9\cdot6+6=102$, leaving no room for exterior rings or extra incidence rank. In the scoped decomposition, the block totals are $(D,E,Q)=(42,12,6)$. The required class count is $30\cdot10+11\cdot42-6\cdot12+5\cdot6=720$.

Enumerate normalized blocks consisting of O-strands of length 0 to 5 separated by A, B, or q. A q step preserves the rotation class of the preceding endpoint; every other newly counted slot must introduce a fresh class. This checks necessary class conditions and need not enforce distinct literal permutations at shared q endpoints. With $k$ strands, the C974 corridor excess is $e=5+2d-k+q$. Its nonnegativity also bounds prefix pruning: drop the connecting step and regard any nonempty remaining suffix as a standalone block. The suffix contributes $e_{suffix}-5$, plus one if the dropped connector was q. Therefore a completed-strand prefix can never recover more than five excess units. Deficit and seam count are monotone.

The census has 11,004,353 spellings across 1,009 profiles. Nine successive additions in the profile table give the possible resources of the other nine blocks. Exact complements of the target leave 109 profiles and 2,183 spellings. The same necessary test applies at every block position, so filtering the entire bank does not remove any possible path. The forward search fixes the first label order to 0123456, then tries each compatible block after each valid T3 bridge. It checks every added class against the accumulated mask. All 2,183 first blocks were checked, with no complete target path.

## Replay

Run `bash certificates/C978-nine-t3-5901-q6/verify.sh` with GNU-compatible C++20 and Python 3. It rebuilds the profile census and bank, verifies the bank digest and target counts, and checks small positive controls: 87 seam-free paths and a seam-bearing two-block case whose trace multiset is reproduced by direct Python permutation operations. This computation does not address other seam totals, other corridor deficits, repeats outside the prescribed merges, or other component topologies.
