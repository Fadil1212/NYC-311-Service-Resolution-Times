import sys
import unittest
from pathlib import Path
import pandas as pd
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from summarize_predictions import summarize

class SummaryTest(unittest.TestCase):
    def test_aggregate(self):
        df = pd.DataFrame({
            "agency": ["A"] * 7 + ["B"],
            "complaint": ["x", "x", "y", "z", "q", "r", "s", "x"],
            "priority": ["High"] * 7 + [None],
            "probability": [.5, .2, .4, .3, .2, .1, .1, .9],
            "predicted_closure_hours": [2, 4, 5, 6, 7, 8, 9, 1],
        })
        result = summarize(df)
        agency = result["agency_summary"].set_index("agency")
        self.assertAlmostEqual(agency.loc["A", "expected_prolonged_requests"], 1.8)
        self.assertAlmostEqual(agency.loc["A", "expected_prolonged_rate"], 1.8 / 7)
        self.assertEqual(len(result["top5_complaints"].query("agency == 'A'")), 5)
        self.assertEqual(result["top5_complaints"].iloc[0]["complaint"], "x")
        self.assertIn("Unknown", result["agency_priority"]["priority"].values)
        self.assertIn("mean_predicted_closure_hours", agency.columns)

    def test_invalid_probability(self):
        with self.assertRaises(ValueError):
            summarize(pd.DataFrame({"agency":["A"], "complaint":["x"], "priority":["High"], "probability":[1.1]}))

if __name__ == "__main__":
    unittest.main()
