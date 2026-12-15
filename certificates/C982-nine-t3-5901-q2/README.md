See [STATEMENT.md](STATEMENT.md) for the exact claim and orientation argument.

Requires Python 3, GNU-compatible C++20, Bash, and sha256sum. Run `python3 verify.py --smoke` for a clean build and representative searches, `python3 verify.py --audit` to regenerate the bank and verify the census/partition, or `python3 verify.py` for full serial replay. The bank is generated locally and is not included. The independent full replay uses all bridges of the ten expensive singleton roots without relying on the runtime symmetry or checkpoint shortcuts of the original search.

Use `python3 verify.py --bounded` to replay the original subdivision, or `python3 verify.py --bounded-row N` for one row of `bounded.tsv`. The names in the manifest identify the original run records, which are not required for a replay. The generated vectors, not the presence of a log filename, are checked. The build also regenerates and compares both exact relabeling tables.
