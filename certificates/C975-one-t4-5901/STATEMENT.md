# No 5,901-play open path with one T4 and eight T3 joins

**Scope.** This certificate rules out the single-open-path case with ten class-disjoint blocks, one length-four join (T4), and eight length-three joins (T3). It does not rule out 5,901 plays. The unrestricted interval remains **5,901–5,905**.

At length 5,901 the [previous certificate](../C974-corridor-5901-u42/STATEMENT.md) gives corridor deficit $U\ge42$. Nine long joins, including one T4, cost $8\cdot6+12=60$ in the capacity identity. Thus $U=42$ and $C=q=S=0$. In the scoped open path, the excess is $U-30=12$, and T4 spends five, leaving exactly seven for the ten blocks. No q or repeated-class slot can be used. The class count is $10\cdot30+11\cdot42-6\cdot7=720$.

The checker uses the corridor block generator from C974 with cap seven (34,350 spellings), retains the original bank order, and searches normalized orientations with the same T4 and T3 geometry as C974. Ignore blocks with q or internal repeated classes. The block score is $4(d-e)-13$, where $e$ excludes the T4 surcharge. Its total is $4(42-7)-13\cdot10=10$. The last minimum of cumulative score therefore selects a block from which every right prefix is positive; left extensions cannot exceed the turn score. The terminal test requires exactly nine joins, exactly one T4, deficit 42, excess 12 including the surcharge, and all 720 distinct classes.

The census checked all 34,350 bank entries in 180 contiguous ranges. No complete path survived. A separate direct-overlap check found 44 legal T4 targets from the identity and reproduced their relabellings at 50 source states.

## Replay

Run `python -B certificates/C975-one-t4-5901/verify.py` from an LF checkout with GNU-compatible C++20 and Python 3. Use `--smoke` for source and ledger checks, regeneration, and first/last shard controls. Full replay checks every shard against its recorded prefix counts and requires empty survivors.
