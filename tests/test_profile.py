from datetime import date, timedelta
from unittest import TestCase
from unittest.mock import patch
from xml.etree import ElementTree
import re

from scripts import refresh as app

README = (app.ROOT / "README.md").read_text(encoding="utf8")
DAYS = {date(2026, 1, 1)+timedelta(i): i%5 for i in range(364)}
REPO = dict(name="test", private=False, fork=False, archived=False, language="Python",
            description="One | <test> [link](url)", pushed_at="2026-01-01T00:00:00Z",
            stargazers_count=3, forks_count=1)


class ProfileTests(TestCase):
    def test_assets(self):
        paths = re.findall(r'(?:src|srcset)="(assets/[^"]+)"', README)
        self.assertGreaterEqual(len(paths), 13)
        for path in paths:
            svg = ElementTree.parse(app.ROOT / path)
            self.assertTrue(svg.getroot().tag.endswith("svg"))
            for node in svg.iter():
                self.assertFalse(node.tag.endswith(("script", "foreignObject")))

    def test_deterministic_and_curated(self):
        first = app.generate(README, [REPO], DAYS)
        self.assertEqual(first, app.generate(first["README.md"], [REPO], DAYS))
        for text in (README.split('<!-- PLAYER:START -->')[0],
                     README.split('<h2 align="center">Featured Projects</h2>')[1].split('<!-- RECENT:START -->')[0],
                     README.split('<!-- CITY:END -->')[1]):
            self.assertIn(text, first['README.md'])

    def test_filter_and_escape(self):
        data = [REPO, dict(REPO, name=app.USER), dict(REPO, name="hidden", private=True),
                dict(REPO, name="unused", archived=True), dict(REPO, name="copy", fork=True)]
        output = app.generate(README, data, DAYS)
        self.assertIn("1 project", output["README.md"])
        self.assertNotIn("<test>", output["README.md"])
        self.assertNotIn("<test>", output["assets/vinyl.svg"])

    def test_sort_and_limit(self):
        repos = [dict(REPO, name=f"fixture-{n}", pushed_at=f"2026-01-0{n}T00:00:00Z") for n in range(1, 8)]
        output = app.generate(README, repos, DAYS)["README.md"]
        self.assertIn("fixture-7", output.split("<!-- PLAYER:END -->")[0])
        self.assertIn("fixture-3", output)
        self.assertNotIn("fixture-2", output)

    def test_guard_markers(self):
        for broken in (README * 2, README.replace("PLAYER:START", "oops")):
            with self.assertRaises(ValueError):
                app.generate(broken, [REPO], DAYS)

    def test_streak_counts_yesterday_if_today_is_quiet(self):
        today = max(DAYS)
        days = {today-timedelta(i): n for i, n in enumerate([0, 1, 2, 0, 4])}
        self.assertEqual(app.active_streak(days), 2)
        days[today] = 3
        self.assertEqual(app.active_streak(days), 3)

    def test_weekly_totals(self):
        weeks = list(app.groups(DAYS))
        self.assertEqual(len(weeks), 52)
        self.assertEqual(sum(n for _, n in weeks), sum(DAYS.values()))
        self.assertEqual(app.city(weeks, False).count("<title>"), 53)

    def test_api_failure(self):
        with patch.object(app, 'api', return_value={'errors': ['unavailable']}):
            with self.assertRaises(ValueError):
                app.calendar()
        with self.assertRaises(ValueError):
            app.generate(README, [], DAYS)
        with self.assertRaises(KeyError):
            app.generate(README, [REPO], {date.today(): 0})
