# Deficit 54 reconnaissance: 5,901 plays, weight eight, six long joins

This is a census only. It neither assumes nor extends a standalone deficit-53 certificate.

The same capacity equation gives `C + q + 7S = 0` at deficit 54. Thus there are no ordinary cycles, exceptional cycles, or q seams in this branch. The search has seven class-disjoint open-path blocks, excess 14, and either four T3/two T4 or five T3/one T5 joins.

To build a filtered bank and count normalized starts from the repository root:

```sh
c++ -O3 -std=c++20 -I research/dot continuation/corridor-blocks-filtered.cpp -o corridor-blocks-filtered
./corridor-blocks-filtered 14 bank14-q0.tsv 0 54
python3 continuation/audit-weight-eight-six-joins-roots.py 54 bank14-q0.tsv > u54-census.txt
```

The generator prunes when the seam count or deficit exceeds the allowed maximum, or a non-seam repeat occurs. Each quantity is nondecreasing from a block prefix to its descendants, so this is equivalent to filtering the original bank while keeping row order. As a control, `./corridor-blocks-filtered 13 bank13-q1.tsv 1 53` regenerated the established U53 bank byte for byte (SHA-256 `136d5e8bf0bb32a91e5dd2fab0470c3d39581bb344120eb0ab4eccb5298d7b16`).

The U54 bank has **20,671,735** rows, SHA-256 `4147ce84d38ff9e0745a7399bde1969117f195b3be1eeeb66a6f73ed8dbdf03e`. The streaming census reports **1,619,569** resource-admissible starts before reversal and **6,511** normalized starts for each join multiset. Its ordered transcript SHA-256 is `d273bb184cd9f536afcb7d375626c83ea96fad51acb1dea6b51a80c41386e2ae`. The unmodified C999 engine in `54 census-bad` mode independently reported the same 6,511 ordered starts and summary, compared byte for byte after moving its summary line after the start rows. The full C++ transcript SHA-256 is `7682b06a619e14f10629ce66f954660089e39a8d879a0a1b2b4fb2e2c7bf9189`.

## Exact replay checkpoint

The [per-root replay ledger](weight-eight-six-joins-u54-replayed-roots.tsv) records 3,060 completed searches, with no terminal path. The C999 engine ran in `54 <pattern>-bad` mode with two-second per-root budgets. The independent ordered census fixes root offsets, and only matched exact start/done pairs with zero terminals are credited. A per-root timeout or an unfinished root at the end of a run leaves that root open.

| Pattern | Prefix examined | Exact exclusions | Capped within prefix | Open overall |
| --- | --- | ---: | ---: | ---: |
| Four T3, two T4 | `[0,1881)` | 1,806 | 75 | 4,705 |
| Five T3, one T5 | `[0,1331)` | 1,254 | 77 | 5,257 |

The third pass used the optional bank-memory patch and added 555 exact two-T4 roots and 371 exact one-T5 roots, all with zero terminals. A six-second selected-root retry then finished ten of 18 previously capped roots (five per pattern), all with zero terminals. The open counts below the prefixes include the eight still capped. The next ordinal to examine beyond the recorded prefixes is 1881 or 1331 respectively. Earlier capped roots are the ordinals missing from the ledger within each examined prefix. The [shard trace audit](audit-weight-eight-six-joins-shard.py) validates the pinned census, matched start/done records, and zero survivors before granting credit; capped or interrupted roots are omitted. For a selected retry pass the same sorted `ROOT_ONLY` list to the audit with `--selection`. These counts do not change the unrestricted range of 5,901–5,905.

## Replay memory option

The [optional bank-memory patch](w8d6-bank-memory.patch) checks duplicates by borrowing strings already owned by the bank, then frees the duplicate table before building the ranks and masks. It does not change bank rows, ordering or traversal rules. The patched engine matched the exact two-T4 trace and the previously recorded one-T5 per-root vectors on `[0,16)` in both patterns. No new U54 exclusion is credited from those controls. Apply it to a local copy of the original C999 source if the unmodified engine is killed while loading the bank.
