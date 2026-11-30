# A forced literal seam in the mask-2 giant ring

Scope: cost-137 W88/V38, two markers, single hanger. For mask 2 and markers (4,6), borrow `6501234` has two surviving anchor rows before this audit. This excludes the anchor `3650124,6501234` only. The sibling `2365014,3650124,6501234` is still open, so the overall branch count stays at 923.

## Forced seam

When arc `2136504:3650124` is removed from the anchored graph, cell `01235` cannot cover its 21 required classes. It has no local path decomposition even with the local row cap removed. The checker tests all possible row counts through 21, allows arbitrary other exterior joins, and does not require global matching. A genuine ring restricts to one of those local decompositions, so it must use the omitted physical seam. The checker deletes the seam directly from the anchored graph and reuses the existing complete local enumerator; it checks that the result is exhaustion, not a search cap.

## Global contradiction

Use one Boolean per physical seam and one per cell row cap. Enforce the 120-row budget, crossing balance, compatible phases and at most one incoming and outgoing crossing per class. At every complete tier, constrain each individual interface to a projection of the cumulative table. When the model picks a joint seam pattern missing from a complete capped cell table, take a subset of the selected and unselected seam literals that already has no supporting pattern. If the cell spends at most that cap, at least one of those literals must differ. Choosing shorter cuts is just a speed optimization; the verifier independently tests each absence against every allowed pattern at that cap.

With the forced seam, 5,806 such checked seam clauses and 60 older row-cap clauses give an unsatisfiable model in both Z3 engines. Above the last complete tier the cell remains relaxed. This rules out the anchored row without an assumption about how local paths form a single cycle.

## Replay

```sh
HARUHI_ANCHOR_SCREEN=1 HARUHI_ANCHOR_DUMP=1 \
HARUHI_ANCHOR_DUMP_KEYS=4:6:6501234 \
  node research/dot/verify-residual15-one-spare.js 2 >audit.log 2>rows2.jsonl
python3 -c 'import json,sys; sys.stdout.writelines(l for l in sys.stdin if json.loads(l)["anchor"]==["3650124","6501234"])' <rows2.jsonl >rows.jsonl
HARUHI_PORT_TIERS=2 node research/dot/verify-residual15-tier-ports.js rows.jsonl 220000 >atlas.jsonl
HARUHI_PORT_TIERS=4 HARUHI_PORT_CELL=01235 \
  node research/dot/verify-residual15-tier-ports.js rows.jsonl 1800000 >extra.jsonl
python3 - <<'PY'
import json
x=json.load(open('atlas.jsonl')); y=json.load(open('extra.jsonl'))
assert x[1:5]==y[1:5] and len(y[7])==1
i=next(i for i,a in enumerate(x[7]) if a[0]=='01235')
assert x[7][i][:7]==y[7][0][:7] and x[7][i][7]==y[7][0][7][:2]
x[7][i]=y[7][0]
json.dump(x,open('atlas-plus.jsonl','w'))
PY
python3 research/dot/verify-residual15-seam-certificate.py \
  rows.jsonl atlas-plus.jsonl research/dot/residual15-forced-seam-certificate.txt 85
HARUHI_REFINE_DEFAULT=1 python3 research/dot/verify-residual15-seam-certificate.py \
  rows.jsonl atlas-plus.jsonl research/dot/residual15-forced-seam-certificate.txt 85
```

The text certificate is base85-encoded gzip JSON. It stores only the learned clauses and their tier indices, not a claimed solver outcome. The verifier regenerates the literal seam indices from the input rows, rechecks each clause, and checks the resulting formula.
