import csv
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
MAPPER = ROOT / "src" / "mapper.py"
REDUCER = ROOT / "src" / "reducer.py"
REPORT = ROOT / "src" / "report.py"


def run_script(script, input_text=""):
    return subprocess.run(
        [sys.executable, str(script)],
        input=input_text,
        text=True,
        capture_output=True,
        check=True,
    )


class PipelineTest(unittest.TestCase):
    def test_mapper_skips_header_and_maps_rows(self):
        result = run_script(
            MAPPER,
            "order_date,product,category,quantity,unit_price\n"
            '2026-01-01,Pen,"Office, supplies",2,1.25\n'
            "2026-01-02,Book,Books,-1,10\n",
        )

        self.assertEqual(result.stdout, "Office, supplies\t2.50\t2\n")
        self.assertIn("non-negative", result.stderr)

    def test_reducer_sums_sorted_categories(self):
        result = run_script(
            REDUCER,
            "Books\t10.50\t1\n"
            "Books\t20.00\t2\n"
            "Office\t3.25\t1\n",
        )

        self.assertEqual(
            result.stdout, "Books\t30.50\t3\nOffice\t3.25\t1\n"
        )

    def test_report_summarizes_reducer_output(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            reducer_output = Path(temp_dir) / "reducer.tsv"
            report_path = Path(temp_dir) / "report.csv"
            reducer_output.write_text(
                "Books\t30.50\t3\nOffice\t3.25\t1\n", encoding="utf-8"
            )

            subprocess.run(
                [sys.executable, str(REPORT), str(reducer_output), str(report_path)],
                check=True,
            )

            with report_path.open(encoding="utf-8", newline="") as report_file:
                rows = list(csv.DictReader(report_file))
            self.assertEqual(rows[0]["category"], "Books")
            self.assertEqual(float(rows[0]["total_quantity"]), 3)
            self.assertEqual(float(rows[0]["total_revenue"]), 30.5)
            self.assertAlmostEqual(float(rows[0]["revenue_share_pct"]), 30.5 / 33.75 * 100)

    def test_report_handles_empty_and_zero_revenue_results(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            reducer_output = Path(temp_dir) / "reducer.tsv"
            report_path = Path(temp_dir) / "report.csv"

            for output, expected_rows in (("", []), ("Free\t0\t2\n", ["Free"])):
                with self.subTest(output=output):
                    reducer_output.write_text(output, encoding="utf-8")
                    subprocess.run(
                        [
                            sys.executable,
                            str(REPORT),
                            str(reducer_output),
                            str(report_path),
                        ],
                        check=True,
                    )

                    with report_path.open(encoding="utf-8", newline="") as report_file:
                        rows = list(csv.DictReader(report_file))
                    self.assertEqual([row["category"] for row in rows], expected_rows)
                    if rows:
                        self.assertEqual(float(rows[0]["revenue_share_pct"]), 0)


if __name__ == "__main__":
    unittest.main()
