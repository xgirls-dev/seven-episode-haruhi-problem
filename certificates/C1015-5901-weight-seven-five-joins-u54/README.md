# C1015: U54 closed in the weight-seven/five-long-join family

See [the scoped statement](STATEMENT.md) and [verifier](verify.py). Run the latter with `--smoke` to rebuild the pinned bank/census and reconcile the complete ledgers. Use `--existing-bank PATH --smoke` to audit a previously built bank/census with matching SHA-256 digests; this does not claim a fresh rebuild.

The published raw interval ledger is split across immutable files in the continuation directory. The compact interval ledger preserves the same complete representative rows. Full ordinary replay is available without `--smoke`, but may be substantially slower than the bounded partitioned search. This certificate excludes one deficit in one family at 5,901 plays, not 5,901 globally.
