import csv
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
ARGS = ['examples/data/ad-library-2026-11-02.csv', 'examples/data/ad-library-2026-11-30.csv']


class QuickstartTest(unittest.TestCase):
    def run_fixture(self, args):
        return subprocess.run(
            [sys.executable, "-B", "examples/quickstart.py", *args],
            cwd=ROOT, capture_output=True, text=True,
        )

    def test_synthetic_fixture(self):
        result = self.run_fixture(ARGS)
        self.assertEqual(result.returncode, 0, result.stderr)
        for expected in ['Ireland | 2026-11-02 to 2026-11-30 | 28 days', '9 new | 18 still observed | 2 no longer observed', '1 explicitly moved from active to inactive']:
            self.assertIn(expected, result.stdout)

    def test_missing_header(self):
        with tempfile.TemporaryDirectory(dir=ROOT) as folder:
            missing = Path(folder) / "missing.csv"
            missing.write_text("unrelated\n1\n", encoding="utf-8")
            result = self.run_fixture([str(missing), *ARGS[1:]])
        self.assertEqual(result.returncode, 2)
        self.assertIn("missing columns", result.stderr)
        self.assertEqual(result.stdout, "")

    def test_partial_status_and_conflicting_repeated_id(self):
        with tempfile.TemporaryDirectory(dir=ROOT) as folder:
            original = ROOT / ARGS[1]
            modified = Path(folder) / original.name
            with original.open(encoding="utf-8", newline="") as stream:
                reader = csv.DictReader(stream)
                rows = list(reader)
                fields = reader.fieldnames
            ad_id = rows[0]["library_id"]
            for row in rows:
                if row["library_id"] == ad_id:
                    row["status"] = ""
            with modified.open("w", encoding="utf-8", newline="") as stream:
                writer = csv.DictWriter(stream, fieldnames=fields)
                writer.writeheader()
                writer.writerows(rows)
            result = self.run_fixture([ARGS[0], str(modified)])
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertIn("Unknown status in second capture: 1 observed IDs", result.stdout)
            self.assertIn("9 new | 18 still observed | 2 no longer observed", result.stdout)
            with modified.open("a", encoding="utf-8", newline="") as stream:
                csv.DictWriter(stream, fieldnames=fields).writerow({**rows[0], "status": "active"})
            result = self.run_fixture([ARGS[0], str(modified)])
            self.assertEqual(result.returncode, 2)
            self.assertIn("conflicting status or Page", result.stderr)


if __name__ == "__main__":
    unittest.main()
