# One-seam nine-T3 case

See [the exact claim and reversal argument](STATEMENT.md).

Requires Python 3, a GNU-compatible C++20 compiler, Bash, and sha256sum. Run `python3 verify.py --smoke` for a clean rebuild and representative searches, `python3 verify.py --audit` for the census and job coverage, or `python3 verify.py` for a full serial replay. The 146 MiB bank is generated locally, not committed. The full replay uses all eight bridges of each deferred root and does not rely on branch equivalences or the original checkpoints. Use `--only JOB` for a single job from the audit list. A selected job is not a proof of the entire case.

Run `python3 verify.py --bounded` to replay the original partition and its verified relabelings, or `--bounded-row N` to replay just one zero-based computation row from `bounded.tsv`. The log names in the manifest describe the source of each interval; the logs are not required for reproduction.
