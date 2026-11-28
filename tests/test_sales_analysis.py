import unittest
from pathlib import Path
import tempfile

from sales_analysis import load_sales_data, summarize_sales, save_report

ROOT = Path(__file__).resolve().parents[1]


class SalesAnalysisTests(unittest.TestCase):
    def setUp(self):
        self.data = load_sales_data(ROOT / "data" / "sample_sales.csv")

    def test_sample_dataset_loads_and_has_expected_rows(self):
        self.assertEqual(len(self.data), 8)
        self.assertIn("Sales", self.data.columns)

    def test_kpis_are_calculated(self):
        result = summarize_sales(self.data)
        self.assertEqual(result["total_orders"], 8)
        self.assertEqual(result["total_customers"], 6)
        self.assertEqual(result["total_revenue"], 1095.0)
        self.assertAlmostEqual(result["average_order_value"], 136.88, places=2)
        self.assertEqual(result["top_region"], "West")

    def test_report_files_are_created(self):
        with tempfile.TemporaryDirectory() as tmp:
            save_report(self.data, tmp)
            output = Path(tmp)
            self.assertTrue((output / "summary.json").is_file())
            self.assertTrue((output / "monthly_revenue.png").is_file())
            self.assertTrue((output / "revenue_by_region.png").is_file())


if __name__ == "__main__":
    unittest.main()
