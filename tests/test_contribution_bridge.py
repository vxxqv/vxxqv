"""Check contribution counts and date coverage without network access."""

from datetime import date, timedelta
from pathlib import Path
import re
import sys
import unittest
from unittest.mock import patch
from xml.etree import ElementTree

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from build_contribution_bridge import Calendar, account_history
from contribution_bridge_svg import render


NS = {"svg": "http://www.w3.org/2000/svg"}


class ContributionBridgeTest(unittest.TestCase):
    def test_calendar_matches_counts_to_date_ids(self):
        calendar = Calendar()
        calendar.feed("""
            <td id="contribution-day-component-0-0" data-date="2026-06-14"></td>
            <td id="contribution-day-component-0-1" data-date="2026-06-15"></td>
            <tool-tip for="contribution-day-component-0-1">1,234 contributions on June 15th.</tool-tip>
            <tool-tip for="contribution-day-component-0-0">No contributions on June 14th.</tool-tip>
        """)
        self.assertEqual({str(day): count for day, count in calendar.days().items()}, {
            "2026-06-14": 0, "2026-06-15": 1234,
        })

    def test_account_history_excludes_pre_account_and_future_dates(self):
        profile = '{"login":"example","created_at":"2025-12-31T15:00:00Z"}'
        recent = {date(2026, 1, 1): 0, date(2026, 1, 2): 14}
        older = {date(2025, 12, 30): 240, date(2025, 12, 31): 1, date(2026, 1, 3): 0}
        with patch("build_contribution_bridge.fetch", return_value=profile):
            with patch("build_contribution_bridge.fetch_calendar", side_effect=[recent, older]) as calendar:
                history = account_history("example")
        self.assertIn("from=2025-01-01", calendar.call_args.args[0])
        self.assertEqual(history["days"], [["2025-12-31", 1], ["2026-01-01", 0], ["2026-01-02", 14]])

    def test_both_transparent_svgs_use_the_same_day_tiles(self):
        history = {"login": "example", "days": [
            ["2026-06-14", 0], ["2026-06-15", 27], ["2026-06-16", 560], ["2026-06-17", 1],
        ]}
        documents = [ElementTree.fromstring(render(history, theme)) for theme in ("light", "dark")]
        for document in documents:
            self.assertNotIn("style", document.attrib)
            self.assertIsNone(document.find("svg:rect", NS))
            tiles = {item.find("svg:title", NS).text: item.get("href") for item in document.findall(".//svg:use", NS)}
            self.assertEqual(tiles, {
                "2026-06-14 · 0 contributions": "#brick-0",
                "2026-06-15 · 27 contributions": "#brick-3",
                "2026-06-16 · 560 contributions": "#brick-7",
                "2026-06-17 · 1 contribution": "#brick-1",
            })
        self.assertNotEqual(*(document.find(".//svg:text", NS).get("fill") for document in documents))

    def test_published_themes_match_complete_calendar_and_total(self):
        themes = []
        for theme in ("light", "dark"):
            document = ElementTree.parse(ROOT / "assets" / f"contribution-bridge-{theme}.svg").getroot()
            days = {}
            for tile in document.findall(".//svg:use", NS):
                label = tile.find("svg:title", NS).text
                match = re.fullmatch(r"(\d{4}-\d{2}-\d{2}) · ([\d,]+) (contributions?)", label)
                self.assertIsNotNone(match, label)
                day = date.fromisoformat(match[1])
                self.assertNotIn(day, days)
                count = int(match[2].replace(",", ""))
                self.assertEqual(match[3], "contribution" if count == 1 else "contributions", label)
                days[day] = count
            self.assertTrue(days)
            start, end = min(days), max(days)
            self.assertEqual(set(days), {start + timedelta(days=index) for index in range((end - start).days + 1)})
            expected = f"{len(days):,} days from {start} through {end}, with {sum(days.values()):,} contributions."
            self.assertTrue(document.find("svg:desc", NS).text.startswith(expected))
            themes.append(days)
        self.assertEqual(*themes)
