import csv
from datetime import date, timedelta
from decimal import Decimal
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

from audit import audit_series, calendar_days, coverage_and_join, winter_designs


SPEC = {"day": "Date", "value": "Value"}


def make_series(rows, role="raw"):
    data = "Date,Value\n" + "\n".join(rows) + "\n"
    return audit_series(data.encode(), SPEC, role)


class CalendarAuditTests(unittest.TestCase):
    def test_equal_duplicates_and_conflicting_duplicates(self):
        series = make_series([
            "2022-12-01,5", "2022-12-01,5.0", "2022-12-02,2", "2022-12-02,3"
        ])
        self.assertEqual(series.by_day, {date(2022, 12, 1): Decimal(5)})
        self.assertEqual(series.summary["duplicate_date_labels"], 2)
        self.assertEqual(series.summary["conflicting_dates"], ["2022-12-02"])
        self.assertEqual([row[-1] for row in series.lineage], [
            "selected", "duplicate_equal", "conflict", "conflict"
        ])

    def test_absent_invalid_missing_and_zero_have_separate_meanings(self):
        series = make_series(["2022-12-01,0", "2022-12-03,", "2022-12-04,-1", "2022-12-05,inf"])
        self.assertEqual(series.by_day, {date(2022, 12, 1): Decimal(0)})
        self.assertEqual(series.summary["missing_date_labels_within_file_span"], 1)
        self.assertEqual(series.summary["row_status_counts"], {"selected": 1, "missing_value": 1, "invalid_value": 2})

    def test_join_is_by_same_label_without_shifting_or_infill(self):
        series = {
            "raw": make_series(["2022-12-01,0", "2022-12-03,5"]),
            "weather": make_series(["2022-12-02,273", "2022-12-03,276", "2022-12-04,275"], "weather"),
            "corrected": make_series(["2022-12-01,1", "2022-12-03,6"], "corrected"),
        }
        with TemporaryDirectory() as scratch:
            path = Path(scratch)
            coverage, _, _ = coverage_and_join({"reporting_area": "combined"}, series, path)
            with (path / "provisional_join.csv").open() as stream:
                rows = list(csv.DictReader(stream))
            self.assertEqual([row["date"] for row in rows], ["2022-12-03"])
            self.assertEqual(rows[0]["supplied_energy_mu"], "5")
            self.assertEqual(rows[0]["temperature_k"], "276")
            self.assertEqual(coverage["2022-12"]["paired_corrected"], 1)
            self.assertEqual(coverage["2022-12"]["calendar_days"], 3)

    def test_partial_winters_and_training_cutoffs(self):
        start, end = date(2013, 1, 2), date(2018, 1, 15)
        days = list(calendar_days(start, end))
        temperature = {day: Decimal(250 + day.timetuple().tm_yday % 29) for day in days}
        result = winter_designs(days, temperature, start, end)
        self.assertTrue(result["passes_design_only_gate"])
        self.assertEqual(result["reserved_final_winter_start"], date(2016, 12, 1))
        self.assertFalse(result["winters"][0]["calendar_complete"])
        self.assertFalse(result["winters"][-1]["calendar_complete"])
        for fold in result["winters"]:
            cutoff = fold["start"]
            if fold["last_training_date"]:
                self.assertLess(fold["last_training_date"], cutoff)
            for inner in fold["inner_validation_starts"]:
                self.assertLessEqual(date(inner.year + 1, 3, 1), cutoff)
        last = result["winters"][-2]
        self.assertEqual(last["last_training_date"], last["start"] - timedelta(days=1))

    def test_constant_temperature_cannot_support_the_hinge(self):
        start, end = date(2013, 1, 1), date(2018, 3, 1)
        days = list(calendar_days(start, end))
        result = winter_designs(days, dict.fromkeys(days, Decimal(275)), start, end)
        self.assertFalse(result["passes_design_only_gate"])
        self.assertEqual(result["reserved_final_winter_start"], date(2017, 12, 1))


if __name__ == "__main__":
    unittest.main()
