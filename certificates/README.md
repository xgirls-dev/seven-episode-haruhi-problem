# Certificates

Each directory is one claim. `STATEMENT.md` states it. `SHA256SUMS` names the files the claim depends on. `verify.py` recomputes the claim and exits 0 only when it holds. A verifier that only rereads a results log is not used.

The six-cycle fill argument is written in [lemmas/six-cycle-fill.md](lemmas/six-cycle-fill.md). It is not machine-checked. Exact-cover certificates name it when they rely on it.

| ID | Claim | Scope | Kind | Verifier | Runtime |
| --- | --- | --- | --- | --- | --- |
| [C001](C001-record-deletions/STATEMENT.md) | No deletion of 1, 2, or 3 symbols, and no deletion between two equal six-symbol blocks, preserves all 5,040 permutations. | The 98 catalogue words of length 5,905. | Proof inside that family. No fill lemma. | `sha256sum -c SHA256SUMS && python3 verify.py` in `C001-record-deletions/` | 11.2s |
| [C002](C002-no-score6-cycles-110-124/STATEMENT.md) | No simple cycle of score 6 or more. | Periods 110 through 124, as enumerated by the hashed `check-cycles.js`. | Proof inside that program's search. No fill lemma. | `sha256sum -c SHA256SUMS && python3 verify.py` in `C002-no-score6-cycles-110-124/` | 3.2s |
| [C003](C003-score7-exact-cover/STATEMENT.md) | No ordinary six-cycle completion at slack 0–4. | The 18 saved path-plus-cycle instances in `pairs.jsonl` (periods 133, 139, 145, score 7). The list is not re-derived. | Proof for those instances. The fill note is the interpretation, not a checked lemma. | `sha256sum -c SHA256SUMS && python3 verify.py` in `C003-score7-exact-cover/` | 1.1s |
| [C004](C004-archived-paths-six-cycles/STATEMENT.md) | No ordinary six-cycle completion at slack 0. | All 17,589 archived paths. Slack-1 paths that fail the five-class test are excluded and counted. | Proof inside that bank and slack. Fill note not machine-checked. | `sha256sum -c SHA256SUMS && python3 verify.py` in `C004-archived-paths-six-cycles/` | 68.9s |
| [C005](C005-score6-exact-cover/STATEMENT.md) | No ordinary six-cycle completion at slack 0–4. | The 1,162 saved instances in `pairs.jsonl` (periods 138, 144, 150, score 6). The list is not re-derived. | Proof for those instances. Fill note not machine-checked. | `sha256sum -c SHA256SUMS && python3 verify.py` in `C005-score6-exact-cover/` | 13.2s |
| [C006](C006-record-bridges/STATEMENT.md) | Every catalogue word rebuilds to 5,905, and no width-1–3 deletion or de Bruijn bridge of length at most 6 preserves coverage. | The 98 catalogue words, one supplementary decomposition each. | Proof inside that neighborhood. No fill lemma. | `sha256sum -c SHA256SUMS && python3 verify.py` in `C006-record-bridges/` | 195.4s |
| [C007](C007-period35-bank/STATEMENT.md) | No archived path plus one period-35 cycle has an ordinary six-cycle completion. | Re-derived: 17,589 archived paths, score at least 5, 7,150 candidates. | Proof inside that family. Fill note not machine-checked. | `sha256sum -c SHA256SUMS && python3 verify.py` in `C007-period35-bank/` | 101.9s |
| [C008](C008-periods93-105-exact-cover/STATEMENT.md) | No ordinary six-cycle completion at slack 0–4. | The 519 saved instances in `pairs.jsonl` (periods 93 and 105, score 3). The list is not re-derived. | Proof for those instances. Fill note not machine-checked. | `sha256sum -c SHA256SUMS && python3 verify.py` in `C008-periods93-105-exact-cover/` | 6.0s |
| [C009](C009-mixed64-104-exact-cover/STATEMENT.md) | No ordinary six-cycle completion at slack 0–4. | The 4,226 saved pairs (4,074 of periods 64+104, 152 of 64+64). The list is not re-derived. | Proof for those instances. Fill note not machine-checked. | `sha256sum -c SHA256SUMS && python3 verify.py` in `C009-mixed64-104-exact-cover/` | 80.7s |

Runtimes are from one run on this machine, one core, and are not part of the claim.
