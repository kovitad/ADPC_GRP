"""Offline checks for isolated research input preparation; no scientific golden values."""

import copy
import tempfile
import unittest
from pathlib import Path

from scripts.prepare_kok_research_bundle import BLOCKERS, prepare, snapped_bounds, validate_stats


class KokResearchPreparationTests(unittest.TestCase):
    def forecast(self):
        return {
            "metadata": {"river_id": 123, "units": {"short": "cms"}},
            "datetime": ["2026-11-16T00:00:00Z", "2026-11-16T01:00:00Z"],
            "flow_25p": [1.0, ""], "flow_med": [2.0, ""], "flow_75p": [3.0, ""],
        }

    def test_grid_expands_and_snaps_instead_of_shrinking(self):
        self.assertEqual(snapped_bounds((1, -31, 61, 31), 30), [0, -60, 90, 60])

    def test_invalid_grid_bounds_are_refused(self):
        for bounds, cell in [((1, 2, 1, 3), 30), ((1, 2, 3, 4), 0),
                             ((1, float("nan"), 3, 4), 30)]:
            with self.subTest(bounds=bounds, cell=cell), self.assertRaises(ValueError):
                snapped_bounds(bounds, cell)

    def test_missing_forecast_positions_are_not_zero_flow(self):
        self.assertEqual(validate_stats(self.forecast(), 123),
                         {"timestamp_positions": 2, "complete_statistics": 1})

    def test_wrong_reach_or_units_are_refused(self):
        with self.assertRaises(ValueError):
            validate_stats(self.forecast(), 456)
        data = self.forecast()
        data["metadata"]["units"]["short"] = "m"
        with self.assertRaises(ValueError):
            validate_stats(data, 123)

    def test_forecast_requires_aligned_nonempty_arrays(self):
        for replacement in [[], [2.0]]:
            data = self.forecast()
            data["flow_med"] = replacement
            with self.assertRaises(ValueError):
                validate_stats(data, 123)

    def test_invalid_quantiles_are_refused(self):
        for value in [-1, float("nan"), float("inf"), True, "not a number", 4]:
            data = self.forecast()
            data["flow_25p"][0] = value
            with self.subTest(value=value), self.assertRaises(ValueError):
                validate_stats(data, 123)

    def test_duplicate_unordered_or_naive_times_are_refused(self):
        data = self.forecast()
        for times in [[data["datetime"][0]] * 2, list(reversed(data["datetime"])),
                      ["2026-11-16T00:00:00", "2026-11-16T01:00:00"]]:
            changed = copy.deepcopy(data)
            changed["datetime"] = times
            with self.subTest(times=times), self.assertRaises(ValueError):
                validate_stats(changed, 123)

    def test_all_missing_statistics_are_refused(self):
        data = self.forecast()
        for key in ["flow_25p", "flow_med", "flow_75p"]:
            data[key] = ["", ""]
        with self.assertRaises(ValueError):
            validate_stats(data, 123)

    def test_existing_output_is_never_overwritten_even_without_gdal(self):
        with tempfile.TemporaryDirectory() as folder:
            sentinel = Path(folder) / "existing.txt"
            sentinel.write_text("keep")
            with self.assertRaises(FileExistsError):
                prepare(Path(folder))
            self.assertEqual(sentinel.read_text(), "keep")

    def test_missing_scientific_inputs_remain_explicit_blockers(self):
        self.assertIn("independent_observations_missing", BLOCKERS)
        self.assertIn("roughness_values_not_approved", BLOCKERS)
        self.assertIn("initial_and_downstream_conditions_missing", BLOCKERS)


if __name__ == "__main__":
    unittest.main()
