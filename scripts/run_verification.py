#!/usr/bin/env python3
"""Run UPPAAL when a verifier executable is explicitly supplied."""
from __future__ import annotations
import argparse
import shutil
import subprocess
import sys
from pathlib import Path

def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--verifier', help='Path/name of UPPAAL verifier executable')
    parser.add_argument('--model', type=Path, required=True)
    parser.add_argument('--query', type=Path, required=True)
    parser.add_argument('--output', type=Path, required=True)
    args = parser.parse_args()
    verifier = args.verifier or shutil.which('verifyta')
    if not verifier: parser.error('UPPAAL verifier not found; supply --verifier or configure PATH')
    for path in (args.model, args.query):
        if not path.is_file(): parser.error(f'input file does not exist: {path}')
    args.output.parent.mkdir(parents=True, exist_ok=True)
    try:
        with args.output.open('w', encoding='utf-8') as out:
            completed = subprocess.run([str(verifier), str(args.model), str(args.query)], stdout=out, stderr=subprocess.STDOUT, text=True, check=False)
    except OSError as exc:
        print(f'could not execute verifier: {exc}', file=sys.stderr); return 2
    print(f'Verifier exit status: {completed.returncode}')
    print(f'Output: {args.output}')
    return completed.returncode

if __name__ == '__main__': raise SystemExit(main())
