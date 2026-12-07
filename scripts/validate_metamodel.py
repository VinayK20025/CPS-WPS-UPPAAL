#!/usr/bin/env python3
"""Check basic assumption CSV scope and traceability-file hygiene."""
from __future__ import annotations
import csv
import sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]

def read_csv(path: Path):
    try:
        with path.open(newline='', encoding='utf-8') as handle:
            reader = csv.DictReader(handle)
            if not reader.fieldnames: return [], [f'{path}: missing header']
            return list(reader), []
    except OSError as exc: return [], [f'{path}: {exc}']

def main() -> int:
    rows, errors = read_csv(ROOT / 'case-study' / 'assumptions.csv')
    seen = set()
    for row in rows:
        aid, scope, target = (row.get(k, '').strip() for k in ('assumption_id','scope_kind','scope_target'))
        if not aid or aid in seen: errors.append(f'invalid or duplicate assumption_id: {aid!r}')
        seen.add(aid)
        if scope not in {'component','relationship'}: errors.append(f'{aid}: invalid scope_kind')
        if not target: errors.append(f'{aid}: empty scope_target')
        if row.get('formalized','').lower() not in {'true','false'}: errors.append(f'{aid}: formalized must be true or false')
    for rel in ('traceability/model-to-automata.csv','traceability/property-to-evidence.csv'):
        _, extra = read_csv(ROOT / rel); errors.extend(extra)
    if errors: print('\n'.join(errors), file=sys.stderr); return 1
    print(f'Metamodel data hygiene checks passed: {len(rows)} assumption row(s).')
    print('NOTE: this is not a formal metamodel validator or semantic consistency checker.')
    return 0

if __name__ == '__main__': raise SystemExit(main())
