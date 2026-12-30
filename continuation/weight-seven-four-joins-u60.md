# Weight seven, four long joins, U=60 (5,901 plays)

At U60, C+q+7S=0 forces C=q=S=0. The five class-disjoint blocks have exact deficit 60 and excess 15; the three join patterns remain as in C1008.

The profile-only generator returns 52,824,123 spellings at cap 15 q=0 with no repeats, across 376 profiles. [Full profile census](profiles15-q0.tsv), SHA-256 7580ee436e613b7b6ac0127eb01c57f0165bd3f6b5190b882b82eb92ba4c12b7. The exact [eligible profile list](eligible60.txt) admits 180 profiles and 289,315 spellings; the emitted bank SHA-256 is ea6faf2d614dba7aadd057395d3d08a2587bc9c6cc43a5b8035f9b725d705422. The [eligible solver patch](w7d4-eligible-u60.patch) changes capacity bounds and bank counts only. The U59 ordered census and exact pattern0 roots [0,2) match C1008. The [independent U60 census](audit-w7d4-census60.py) matches all 2,392 normalized roots in exact order, SHA-256 847a03d141301b32e77758a43e15530c218a9f0ef812507319496e8e739cbc32.

First exact replays: [pattern0](weight-seven-four-joins-u60-pattern0-roots.tsv) 1,072 of 2,392, [pattern1](weight-seven-four-joins-u60-pattern1-roots.tsv) 734 of 2,392, [pattern2](weight-seven-four-joins-u60-pattern2-roots.tsv) 2,389 of 2,392. Only completed roots have credit; 4,195 of 7,176 pairs excluded. Overall range remains 5,901–5,905.
