#!/usr/bin/env python3
import json
import unittest
from pathlib import Path

MOD_OUT = Path(__file__).resolve().parents[1] / "outputs"


class TestCampaignBriefUtmQa(unittest.TestCase):
    def test_qa_summary_and_compliance(self):
        data = json.loads((MOD_OUT / "campaign_brief_utm_qa_summary.json").read_text())
        self.assertEqual(data["utm_taxonomy_compliance_pct"], 100.0)
        self.assertEqual(data["launch_readiness_pass_rate_pct"], 100.0)
        self.assertTrue(data["zero_defect_launch_gate"])
        self.assertGreaterEqual(data["root_channels_benchmarked"], 4)

    def test_matrix_csv_present(self):
        self.assertTrue((MOD_OUT / "campaign_brief_utm_qa_matrix.csv").is_file())


if __name__ == "__main__":
    unittest.main(verbosity=2)
