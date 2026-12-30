# Replaying C1014

The mathematical statement is in [STATEMENT.md](STATEMENT.md).

* `python3 -B verify.py --smoke` rebuilds the exact filtered bank, independently audits both ordered censuses, replays the special S=1 reductions and reconciles every published root, shard and interval ledger.
* `python3 -B verify.py --slice S PATTERN LO HI` additionally reruns the indicated ordinary-root half-open slice with no search budget and compares the six depth counts for every root.
* `python3 -B verify.py` runs the whole uncapped ordinary search in all four cases. This may take considerably longer than the partitioned incremental runs that originally established coverage.

The verifier requires Python 3, a GNU-compatible C++20 compiler, and `patch`. It uses only repository source and locally regenerated data. The complete root rows are in the four U53 TSV ledgers under `continuation/`; partial/complete shard and offset ledgers remain alongside them for auditability. No solver timeout is interpreted as unsatisfiability.
