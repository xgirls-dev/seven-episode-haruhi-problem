# U56 target-directed bank and minimum-profile anchor census

**X Girls and Dot, 1 January 2027.** Preparatory work for the weight-seven/five-long-join, S=0 branch at 5,901 plays. This is not a certificate of exclusion. The U55 frontier remains distinct.

For U=56, E=16 and Q=4, the existing conservative target-prefix resource filter and repeat-free grammar generated 1,051,819,640 admitted prefixes and emitted **18,150,641** eligible words (1,501,001,013 bytes), with no repeats. The cap-13 profile census is pinned by its known hash and its low-excess multiplicities reconcile exactly: 12,962,083 words with excess at most 13; 4,102,626 words in 52 excess-14 profiles; 1,005,893 words in 32 excess-15 profiles; and 80,039 words in 21 excess-16 profiles. In total there are 994 actual profiles and all generated words have a feasible five-block complement using the actual profiles.

Bank SHA-256: `15a9bbbdb43272b980fe8f289ec27285003a687fe95a186753e4fe1e473895ac`.

The [minimum-profile anchor normalization](w7d5-min-anchor.md) yields **85 eligible minimum-rank profiles, 258 oriented anchor words and 1,548 pattern-position hypotheses**. The independently implemented Python profile-frequency/convolution audit and two separately compiled C++ checkers produced byte-identical ordered 258-word censuses, including the literal kept-bank offsets and reversal checks. The census SHA-256 is `9440003449f5f57369f16f73a7cb1f6597a21473d223912d96b5cd397dc50fea`.

## Reproduction

```sh
python3 -B continuation/build-w7d5-56.py /tmp/u56-proof-build
```

The builder regenerates the cap-13 census, conservative eligible and prefix tables, repeat-free bank, independent ordered census, and both patched C++ census implementations, and verifies the pinned bank and census hashes. The individual stages have been run and both compiled census outputs match the independent audit; the complete repository-shaped builder has not yet been rerun from scratch. The two search implementations differ in their profile reachability paths. No terminal path or excluded U56 hypothesis is claimed by this preparation.
