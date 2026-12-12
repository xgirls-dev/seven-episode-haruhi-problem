# Coverage map for the next global bound: 5,902

**Target.** Exclude every seven-symbol superpermutation of length at most 5,901. This is not the assertion that a 5,904 witness is impossible in a selected corridor family. The published [5,901 lower bound](https://github.com/jhalfar/superpermutations/tree/main/proofs/n7_5901) is computer-assisted, with a Lean-checked reduction and compiled search results not all evaluated in Lean. The [5,905 construction](https://groups.google.com/g/superpermutators/c/D5sKkV2jBuc) is the upper bound. No new numerical lower bound is claimed below.

## Corridor accounting: scope of existing exclusions

Write \(R=L-5046\), and use \(U,C,S,q,T_j\) from [exact corridor accounting](README.md#november-28-2026-exact-corridor-accounting). Any shortest counterexample has \(R\le855\). The [verified cutoff](https://github.com/xgirls-dev/seven-episode-haruhi-problem/commit/70fd617d586f5e936df5b7cc7ec3faf39c85a39f) already excludes \(U\le24\) for lengths at most 5,903. This applies whether or not a candidate has marked components.

A useful global budget follows by adding two existing identities. Put \(T=\sum_{j=2}^6 T_j\) and \(J_{\rm long}=\sum_{j=3}^6(j-2) T_j\). From \(S=1+O+T-C-720\) and the length formula,
\[
R-719=C+S+q+T+J_{\rm long}.
\]
The score identity gives \(4314-5R=5+T-6J_{\rm long}-U-6S\). Substitution yields the exact equation
\[
 U+C+q+7S+6T_3+12T_4+18T_5+24T_6=6R-5028\le102.
\]
The [unrestricted-deficit block census](../../certificates/corridor-blocks/STATEMENT.md) gives \(U+5R-4305\ge2(U\bmod 2)\). The [assembly check through excess nine](../../certificates/corridor-5901-u40/STATEMENT.md) strengthens this to **\(40\le U\le102\)** for \(R\le855\). At most ten corridors have length at least three. With ten they are all length three, \(S=0\) and \(C+q\le2\). These are necessary resource bounds.

## Independent complete model: Halfar defect 17

In the [exact standard-configuration model](https://github.com/jhalfar/superpermutations/blob/main/proofs/lean/n7_5900/PROOF_5900.md#0-the-theorem-and-what-it-rests-on), length at most 5,901 is equivalent to allowing cost at most **137**, or defect at most **17**. Halfar's published 5,901 lower bound excludes cost at most 136. The only new level in this model is therefore cost **137**. Its defect is not corridor \(U\).

Repeat the accounting in [sections 2.1–2.2](https://github.com/jhalfar/superpermutations/blob/main/proofs/n7_5901/PROOF_5901.md#2-the-accounting-at-defect-16). If a configuration has \(r\) rows, \(h\) holes and total additional cost \(s\), the cost is \(c=r+s\), and \(6r-h\ge720\). Its component value and weight sums satisfy
\[
 V=r-h-5s\ge720-5c\ge35,\qquad W=h+6s\le6c-720\le102.
\]
Let \(\varepsilon\) be Halfar's nonnegative family excess, the sum of the excesses of the costly seams and attachments as defined in his model. His family lemma gives
\[
 \sum e\ge30+5\varepsilon,\qquad
 \sum(\mathrm{holes}+6)\le108-6\varepsilon.
\]
If \(\varepsilon\ge4\), this would require \(\sum e\ge50\) at weight at most 84, contradicting the existing family cap of 49. Therefore **\(\varepsilon\le3\)** at cost 137.

| Excess | Excess partitions at costly places | Family weight cap | Family value floor |
|---:|:---|---:|---:|
| 0 | none | 108 | 30 |
| 1 | 1 | 102 | 35 |
| 2 | 2; 1+1 | 96 | 40 |
| 3 | 3; 2+1; 1+1+1 | 90 | 45 |
| at least 4 | excluded by the family cap | at most 84 | at least 50 |

This partitions the new cost level by excess only. It does not exclude any of the four retained rows or catalogue their geometric placements. In particular, the cost-136 cut proof, profile classification and per-piece tables are not automatically valid at cost 137. Nor are the two appearances of 102 in the two accounting systems a proof that their variables coincide.

## Next test

Build a profile generator covering all four excess rows. Reproduce the published cost-136 profiles as a control before using it at 137. A missing table value must be replaced by a proved upper bound or an explicit unresolved cell, never by zero. Track how many shapes and which table cells survive, then target an inequality or compatibility rule that prunes several rows before testing literal placements. Retain the existing corridor replay as an independent check where the correspondence is proved, not as a claimed exhaustive search of defect 17.
