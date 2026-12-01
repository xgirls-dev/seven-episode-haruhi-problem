#!/usr/bin/env python3
"""Rebuild and replay the pinned 5904 path/exceptional-cycle attachment bank."""
from pathlib import Path
import hashlib
import json
import os
import subprocess
import sys
import tempfile

base = Path(__file__).resolve().parent
root = Path(sys.argv[1]).resolve() if len(sys.argv) > 1 else base.parent.parent
manifest = json.loads((base / 'long-cycle-join-inputs.json').read_text())
names = ('record-paths', 'target-density-words', 'top-density-words',
         'varied-density-words', 'kernel-donors', 'trim-donors', 'words-extend91')
files = {}
for name, spec in manifest.items():
    f = root / spec['path']
    b = f.read_bytes()
    if (hashlib.sha256(b).hexdigest() != spec['sha256']
            or hashlib.sha1(b'blob ' + str(len(b)).encode() + b'\0' + b).hexdigest() != spec['sha']):
        raise ValueError(f'Input digest mismatch: {f}')
    files[name] = f

with tempfile.TemporaryDirectory() as work:
    d = Path(work)
    exe, shapes, candidates, log = (d / name for name in ('scan', 'shapes.txt', 'cases.jsonl', 'scan.log'))
    with shapes.open('w') as out:
        for group, kind, floor in ((0, 'short', 4), (1, 'long', 6)):
            for line in files[kind + '-cycles.jsonl'].read_text().splitlines():
                row = json.loads(line)
                for word, score in row['cycles'].items():
                    if score >= floor:
                        print(group, row['period'], score, word, file=out)
    subprocess.run(['g++', '-std=c++20', '-O3', base / 'scan-long-positive-cycle-joins.cpp', '-o', exe], check=True)
    env = os.environ.copy()
    env.pop('HARUHI_LONG_PAIR_CAP', None)
    with log.open('w') as out:
        subprocess.run([exe, '5904', '20000', shapes, *(files[n + '.txt'] for n in names)],
                       check=True, stdout=out, env=env)
    rows = log.read_text().splitlines()
    counts = [line for line in rows if not line.startswith('{')]
    cases = [line for line in rows if line.startswith('{')]
    candidates.write_text(''.join(line + '\n' for line in cases))
    result = subprocess.check_output([sys.executable, base / 'verify-loop-rank-budget.py', candidates], text=True)
    metrics = [json.loads(line) for line in result.splitlines()]
    forest = metrics[-1]['summary']
    actual = {'scan': counts, 'forest': forest, 'controls': metrics[0]['synthetic_controls'],
              'candidatesSha256': hashlib.sha256(candidates.read_bytes()).hexdigest()}
    expected = json.loads((base / 'long-cycle-join-certificate.json').read_text())
    if actual != expected:
        raise ValueError(json.dumps(actual, indent=2))
    counts_line = next(line for line in counts if line.startswith('COUNTS '))
    _, _, _, written, capped = counts_line.split()
    if (int(capped) or len(cases) != int(written)
            or any(int(line.split()[-1]) for line in counts if line.startswith('MODE '))
            or sum(int(line.split()[-2]) for line in counts if line.startswith('MODE ')) != len(cases)
            or forest.get('negative', 0) != len(cases)
            or any(forest.get(k, 0) for k in ('cap', 'outside_rank_slack', 'positive_connectivity'))):
        raise ValueError('Unclosed attachment cases')
    print(json.dumps(actual, indent=2))
