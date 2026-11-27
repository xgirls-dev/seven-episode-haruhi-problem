"""Verify a proposed seven-episode superpermutation using only the standard library."""
import argparse
from itertools import permutations
from pathlib import Path

def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('file',type=Path)
    parser.add_argument('--limit',type=int,default=5904)
    args=parser.parse_args()
    word=''.join(args.file.read_text().split())
    symbols=sorted(set(word))
    if len(symbols)!=7:
        raise SystemExit(f'Expected seven distinct episode symbols, found {len(symbols)}.')
    required={''.join(p) for p in permutations(symbols)}
    observed={word[i:i+7] for i in range(len(word)-6)}
    missing=sorted(required-observed)
    print(f'Length {len(word)}. Covered {5040-len(missing)} of 5040. Limit {args.limit}.')
    if missing:print('First missing ordering:',missing[0])
    raise SystemExit(0 if not missing and len(word)<=args.limit else 1)
if __name__=='__main__':
    main()
