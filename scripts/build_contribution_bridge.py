"""Build a studded-brick bridge from GitHub's publicly visible contribution calendar."""

from argparse import ArgumentParser
from datetime import date, timedelta
from html.parser import HTMLParser
import json
from os import getenv
from pathlib import Path
import re
from urllib.error import URLError
from urllib.parse import urlencode
from urllib.request import Request, urlopen

from contribution_bridge_svg import THEMES, render


class Calendar(HTMLParser):
    def __init__(self):
        super().__init__()
        self.dates = {}
        self.counts = {}
        self.tooltip = None
        self.label = []

    def handle_starttag(self, tag, attrs):
        attributes = dict(attrs)
        key = attributes.get("id", "")
        if tag == "td" and key.startswith("contribution-day-component-") and "data-date" in attributes:
            self.dates[key] = date.fromisoformat(attributes["data-date"])
        key = attributes.get("for", "")
        if tag == "tool-tip" and key.startswith("contribution-day-component-"):
            self.tooltip = key
            self.label = []

    def handle_data(self, text):
        if self.tooltip:
            self.label.append(text)

    def handle_endtag(self, tag):
        if tag == "tool-tip" and self.tooltip:
            label = "".join(self.label).strip()
            count = re.match(r"(No|[0-9,]+)\s+contributions?\s+on\s", label)
            if count:
                value = count.group(1)
                self.counts[self.tooltip] = 0 if value == "No" else int(value.replace(",", ""))
            self.tooltip = None

    def days(self):
        if not self.dates or self.dates.keys() != self.counts.keys():
            raise ValueError("GitHub's calendar did not provide a count for every date.")
        days = {day: self.counts[key] for key, day in self.dates.items()}
        if len(days) != len(self.dates):
            raise ValueError("GitHub returned duplicate dates in its calendar.")
        return days


def fetch(url, accept="text/html"):
    request = Request(url, headers={"User-Agent": "GitHub-Contribution-Bridge", "Accept": accept})
    token = getenv("CONTRIBUTION_BRIDGE_API_TOKEN")
    if token and url.startswith("https://api.github.com/"):
        # Keep the authorization header off any redirected request.
        request.add_unredirected_header("Authorization", f"Bearer {token}")
    with urlopen(request, timeout=30) as response:
        return response.read().decode("utf-8")


def fetch_calendar(url):
    calendar = Calendar()
    calendar.feed(fetch(url))
    calendar.close()
    return calendar.days()


def account_history(username):
    profile = json.loads(fetch(f"https://api.github.com/users/{username}", "application/vnd.github+json"))
    login = profile["login"]
    joined = date.fromisoformat(profile["created_at"][:10])
    url = f"https://github.com/users/{login}/contributions"
    recent = fetch_calendar(url)
    through = max(recent)
    if through < joined:
        raise ValueError("The end of GitHub's calendar is earlier than account creation.")
    required = [joined + timedelta(days=offset) for offset in range((through - joined).days + 1)]

    # GitHub's dated fragments can include the entire selected calendar year.
    # Only the rolling fragment establishes the latest visible day.
    older = {}
    for year in sorted({day.year for day in required if day not in recent}):
        query = urlencode({"from": f"{year}-01-01", "to": f"{year}-12-31"})
        older.update(fetch_calendar(f"{url}?{query}"))
    days = older | recent
    missing = [day for day in required if day not in days]
    if missing:
        raise ValueError(f"GitHub did not return {len(missing)} required dates, starting at {missing[0]}.")
    return {"login": login, "days": [[day.isoformat(), days[day]] for day in required]}


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("username", nargs="?", default="vxxqv")
    parser.add_argument("--output-dir", type=Path, default=Path(__file__).resolve().parents[1] / "assets")
    args = parser.parse_args()
    if not re.fullmatch(r"[A-Za-z0-9](?:[A-Za-z0-9-]{0,37}[A-Za-z0-9])?", args.username):
        parser.error("Enter a GitHub username.")
    try:
        history = account_history(args.username)
        artwork = {theme: render(history, theme) for theme in THEMES}
        args.output_dir.mkdir(parents=True, exist_ok=True)
        for theme, svg in artwork.items():
            destination = args.output_dir / f"contribution-bridge-{theme}.svg"
            destination.write_text(svg, encoding="utf-8", newline="\n")
    except (URLError, OSError, ValueError, KeyError) as error:
        parser.exit(1, f"Could not build the contribution bridge: {error}\n")
    print(f"Wrote both SVGs with {len(history['days'])} dates starting {history['days'][0][0]}.")


if __name__ == "__main__":
    main()
