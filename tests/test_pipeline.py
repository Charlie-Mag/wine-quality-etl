import unittest
from pathlib import Path
from tempfile import TemporaryDirectory

from pipeline import extract, load, transform


class PipelineTests(unittest.TestCase):
    def test_extract_reads_one_wine(self):
        with TemporaryDirectory() as folder:
            csv_path = Path(folder) / "sample.csv"
            csv_path.write_text("alcohol;quality\n9.4;5\n", encoding="utf-8")

            rows = extract(csv_path)

            self.assertEqual(rows, [{"alcohol": "9.4", "quality": "5"}])

    def test_transform_calculates_high_score_percentage(self):
        rows = [
            {"alcohol": "10.0", "quality": "7"},
            {"alcohol": "11.5", "quality": "6"},
        ]

        summary = transform(rows, "red")
        middle_group = summary[1]

        self.assertEqual(middle_group["alcohol_group"], "10% to under 12%")
        self.assertEqual(middle_group["total_samples"], 2)
        self.assertEqual(middle_group["scored_7_or_higher"], 1)
        self.assertEqual(middle_group["percent_scoring_7_or_higher"], 50.0)

    def test_blank_alcohol_raises_error(self):
        rows = [{"alcohol": "", "quality": "7"}]

        with self.assertRaises(ValueError):
            transform(rows, "red")

    def test_load_writes_summary_csv(self):
        summary = [{
            "wine_type": "red",
            "alcohol_group": "under 10%",
            "total_samples": 2,
            "scored_7_or_higher": 1,
            "percent_scoring_7_or_higher": 50.0,
        }]

        with TemporaryDirectory() as folder:
            output_path = Path(folder) / "summary.csv"
            load(summary, output_path)

            lines = output_path.read_text(encoding="utf-8").splitlines()

            self.assertEqual(lines, [
                "wine_type,alcohol_group,total_samples,scored_7_or_higher,"
                "percent_scoring_7_or_higher",
                "red,under 10%,2,1,50.0",
            ])

    def test_complete_pipeline_saves_expected_result(self):
        with TemporaryDirectory() as folder:
            input_path = Path(folder) / "sample.csv"
            output_path = Path(folder) / "summary.csv"
            input_path.write_text(
                "alcohol;quality\n9.4;5\n9.8;7\n",
                encoding="utf-8",
            )

            rows = extract(input_path)
            summary = transform(rows, "red")
            load(summary, output_path)

            lines = output_path.read_text(encoding="utf-8").splitlines()

            self.assertEqual(lines[1:], [
                "red,under 10%,2,1,50.0",
                "red,10% to under 12%,0,0,",
                "red,12% and above,0,0,",
            ])