#!/usr/bin/env python3
"""Inventory captured verification files; does not interpret outcomes."""
from __future__ import annotations
import argparse, hashlib, json
from datetime import datetime, timezone
from pathlib import Path

def digest(path: Path) -> str:
    h = hashlib.sha256()
    with path.open('rb') as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b''): h.update(chunk)
    return h.hexdigest()

def main() -> int:
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--results', type=Path, default=Path('results/reproduced'))
    p.add_argument('--output', type=Path, default=Path('results/verification-inventory.json'))
    a = p.parse_args(); entries = []
    if a.results.exists():
        for f in sorted(x for x in a.results.rglob('*') if x.is_file()):
            entries.append({'path': str(f), 'sha256': digest(f), 'bytes': f.stat().st_size})
    payload = {'generated_utc': datetime.now(timezone.utc).isoformat(), 'result_files': entries,
               'note': 'Inventory only; this script does not interpret verifier outcomes.'}
    a.output.parent.mkdir(parents=True, exist_ok=True)
    a.output.write_text(json.dumps(payload, indent=2) + '\n', encoding='utf-8')
    print(f'Indexed {len(entries)} result file(s) in {a.output}'); return 0

if __name__ == '__main__': raise SystemExit(main())
