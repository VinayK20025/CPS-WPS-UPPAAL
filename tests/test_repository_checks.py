import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

class RepositoryScaffoldTests(unittest.TestCase):
    def test_assumptions_csv_has_scope_partition(self):
        import csv
        with (ROOT / 'case-study' / 'assumptions.csv').open(newline='', encoding='utf-8') as f:
            rows = list(csv.DictReader(f))
        self.assertTrue(rows)
        self.assertTrue(all(r['scope_kind'] in {'component', 'relationship'} for r in rows))
        self.assertTrue(all(r['scope_target'] for r in rows))

    def test_model_directories_exist(self):
        self.assertTrue((ROOT / 'models' / 'derived').is_dir())
        self.assertTrue((ROOT / 'models' / 'reference').is_dir())

if __name__ == '__main__': unittest.main()
