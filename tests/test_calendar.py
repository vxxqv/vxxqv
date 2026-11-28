"""Test the README animation's calendar and streak calculations without network calls."""

from pathlib import Path
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from build_contribution_graph import positions, profile_total_from_html, streak


class ContributionCalendarTest(unittest.TestCase):
    def test_positions_advance_on_sunday(self):
        days = [{"date": day} for day in ("2026-10-30", "2026-10-31", "2026-11-01")]
        self.assertEqual(positions(days), ([(0, 5), (0, 6), (1, 0)], 2))

    def test_streak_resets_on_zero_and_counts_the_last_run(self):
        self.assertEqual(streak([1, 1, 0, 4, 0, 2, 1, 1]), 3)
        self.assertEqual(streak([0, 0]), 0)

    def test_profile_total_is_taken_from_the_annual_heading(self):
        page = '<h2 class="title" id="js-contribution-activity-description">\n  4,807\n contributions\n in the last year</h2>'
        self.assertEqual(profile_total_from_html(page), 4807)
        with self.assertRaisesRegex(ValueError, "missing"):
            profile_total_from_html("<h2>27 contributions in the last year</h2>")
