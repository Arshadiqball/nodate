import unittest
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
import regretlog

class RegretLogTests(unittest.TestCase):
    def test_records_reversal(self):
        log = []
        row = regretlog.reverse_decision(log, "use cache", "skip cache", "tests showed stale reads")
        self.assertEqual(log[0], row)
        self.assertEqual(row["new"], "skip cache")

    def test_same_text_rejected(self):
        with self.assertRaises(ValueError):
            regretlog.reverse_decision([], "same", "same", "evidence here")

    def test_short_evidence_rejected(self):
        with self.assertRaises(ValueError):
            regretlog.reverse_decision([], "old decision", "new decision", "short")

    def test_blank_decision_rejected(self):
        with self.assertRaises(ValueError):
            regretlog.reverse_decision([], "  ", "new", "enough evidence")

if __name__ == "__main__":
    unittest.main()
