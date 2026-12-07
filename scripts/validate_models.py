#!/usr/bin/env python3
"""Lightweight UPPAAL XML/query artifact hygiene checks; not a UPPAAL parser."""
from __future__ import annotations
import argparse
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--root', type=Path, default=Path(__file__).resolve().parents[1])
    root = parser.parse_args().root.resolve()
    model_dir = root / 'models'
    models = sorted(model_dir.rglob('*.xml')) if model_dir.exists() else []
    errors = []
    for path in models:
        try: ET.parse(path)
        except (ET.ParseError, OSError) as exc: errors.append(f'{path}: {exc}')
    for path in (root / 'queries').rglob('*.q'):
        try: path.read_text(encoding='utf-8')
        except OSError as exc: errors.append(f'{path}: {exc}')
    if errors:
        print('\n'.join(errors), file=sys.stderr); return 1
    if not models: print('INFO: no UPPAAL XML models found; scaffold-only state.')
    print(f'Artifact hygiene checks passed: {len(models)} XML model(s).')
    print('NOTE: XML parsing and text readability do not validate UPPAAL semantics.')
    return 0

if __name__ == '__main__': raise SystemExit(main())
