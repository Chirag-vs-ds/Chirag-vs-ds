"""Refresh the profile using public GitHub data and Python's standard library."""
from collections import Counter
from datetime import date, timedelta
from html import escape
import json
import math
import os
from pathlib import Path
import re
from urllib.request import Request, urlopen
from xml.etree import ElementTree

ROOT = Path(__file__).resolve().parents[1]
USER = "Chirag-vs-ds"
PROJECTS = {
    "github-profile-explorer": ("GitHub Profile Explorer", "JavaScript · Chart.js · jsPDF", "GitHub language charts and PDF portfolio exports"),
    "bhel-knowledge-gpt": ("BHEL KnowledgeGPT", "FastAPI · React · ChromaDB", "Document search with page citations and Hinglish answers"),
    "Echoprep": ("Echoprep", "Python · Tkinter · Whisper", "Speech transcription for mock interviews"),
    "recyclar": ("RecyclAR", "Three.js · WebXR", "Waste sorting with virtual objects in augmented reality"),
    "InterviewCopilot": ("InterviewCopilot", "Python · Qt · Gemini", "Local transcription and streamed practice answers"),
    "GrievanceAI": ("GrievanceAI", "Next.js · FastAPI · MySQL", "Complaint classification and case tracking"),
}


def api(endpoint, payload=None):
    headers = {"Authorization": "Bearer " + os.environ["GITHUB_TOKEN"],
               "Accept": "application/vnd.github+json", "User-Agent": "chirag-profile"}
    body = json.dumps(payload).encode() if payload else None
    req = Request("https://api.github.com/" + endpoint, data=body, headers=headers)
    with urlopen(req, timeout=25) as response:
        return json.load(response)


def repositories():
    result = {}
    page = 1
    while True:
        batch = api(f"users/{USER}/repos?type=owner&per_page=100&sort=full_name&page={page}")
        if not isinstance(batch, list):
            raise ValueError("Invalid repository response")
        for repo in batch:
            result[repo["name"]] = repo
        if len(batch) < 100:
            return list(result.values())
        page += 1


def calendar():
    query = """query($login: String!) {
      user(login: $login) { contributionsCollection {
        contributionCalendar { weeks { contributionDays { date contributionCount } } }
      } }
    }"""
    data = api("graphql", {"query": query, "variables": {"login": USER}})
    if data.get("errors"):
        raise ValueError("GitHub could not return the contribution calendar")
    weeks = data["data"]["user"]["contributionsCollection"]["contributionCalendar"]["weeks"]
    days = {date.fromisoformat(d["date"]): d["contributionCount"]
            for week in weeks for d in week["contributionDays"]}
    if len(days) < 364 or any(type(n) is not int or n < 0 for n in days.values()):
        raise ValueError("Incomplete or invalid calendar")
    return days


def svg(width, height, title, body):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" '
            f'viewBox="0 0 {width} {height}"><title>{escape(title)}</title>\n{body}\n</svg>\n')


def text(x, y, value, size, color, weight=600):
    return (f'<text x="{x}" y="{y}" font-family="Arial,sans-serif" font-size="{size}" '
            f'font-weight="{weight}" fill="{color}">{escape(str(value))}</text>')


def rect(x, y, w, h, color, radius=0):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{radius}" fill="{color}"/>'


def details(repo):
    return PROJECTS.get(repo["name"], (repo["name"], repo["language"] or "GitHub",
                                        repo["description"] or "View repository"))


def clip(value, limit):
    return value if len(value) <= limit else value[:limit-1].rstrip() + "…"


def player(repo):
    title, stack, description = details(repo)
    body = rect(0, 0, 900, 174, "#0d1117", 14)
    body += ('<defs><pattern id="dots" width="7" height="7" patternUnits="userSpaceOnUse">'
             '<rect width="1.5" height="1.5" fill="#677688"/></pattern></defs>'
             '<rect x="690" y="12" width="194" height="150" fill="url(#dots)" opacity=".45"/>')
    body += '<g><animateTransform attributeName="transform" type="rotate" from="0 93 87" to="360 93 87" dur="9s" repeatCount="indefinite"/>'
    for radius in range(73, 24, -5):
        body += f'<circle cx="93" cy="87" r="{radius}" fill="#070a0f" stroke="#3d4956"/>'
    body += '<path d="M93 87L33 48A71 71 0 0 1 55 27ZM93 87l60 39a71 71 0 0 1-22 21Z" fill="#c4d0dc" opacity=".16"/>'
    body += '<circle cx="93" cy="87" r="28" fill="#c4d0dc"/><path d="M93 87V59a28 28 0 0 1 28 28Z" fill="#94daff"/><circle cx="93" cy="87" r="5" fill="#070a0f"/></g>'
    body += text(192, 39, "LATEST PUSH    /    " + repo["pushed_at"][:10], 17, "#e6edf3")
    body += text(190, 83, clip(title, 24), 32, "#e6edf3", 700)
    body += text(192, 117, clip(description, 52), 17, "#c4d0dc", 400)
    body += text(192, 148, clip(stack, 42), 18, "#c4d0dc")
    for i in range(19):
        h = 11 + round(abs(math.sin(i * 1.16)) * 51)
        body += (f'<g transform="translate({724+8*i} 78)"><g>'
                 f'<animateTransform attributeName="transform" type="scale" values="1 .45;1 1;1 .45" '
                 f'dur="{1+i%5/4}s" repeatCount="indefinite"/>'
                 + rect(0, -h//2, 4, h, "#94daff", 2) + '</g></g>')
    return svg(900, 174, title, body)


def groups(days):
    end = max(days)
    start = end - timedelta(days=363)
    for i in range(52):
        first = start + timedelta(weeks=i)
        yield first, sum(days[first+timedelta(days=j)] for j in range(7))


def active_streak(days):
    """Count consecutive active days through today or yesterday in this window."""
    end = max(days)
    if days[end] == 0:
        end -= timedelta(days=1)
    count = 0
    while days.get(end - timedelta(days=count), 0):
        count += 1
    return count


def city(weeks, light):
    bg, grid, ink, road = (("#eef2f6", "#c6d0d9", "#273441", "#96a8b9") if light else
                           ("#0d1117", "#252d36", "#e6edf3", "#3d4956"))
    body = rect(0, 0, 960, 666, bg, 16)
    body += text(30, 40, "CONTRIBUTION CITY   /   52 WEEKS", 18, ink)
    body += text(735, 40, f"{sum(n > 0 for _, n in weeks)} active weeks", 19, ink)
    # Each diagonal row spans 13 weeks. Week one is the back left plot.
    for row in range(4):
        for col in range(13):
            x, y = 206 + 48*col - 43*row, 171 + col*8 + row*27
            first, count = weeks[row*13+col]
            h = 0 if not count else min(105, 17 + round(22*math.log2(count+1)))
            roof, left, right = (("#b7c6d3", "#728799", "#445768") if count <= 3 else
                                 ("#e6edf3", "#6db6de", "#375e77"))
            body += f'<g transform="translate({x} {y})"><title>{first} · {count}</title>'
            body += f'<path fill="{grid}" d="M0 -14l38 7-30 18-38 -7Z"/>'
            if h:
                body += f'<path fill="{left}" d="M-26 3l34 7v-{h}l-34 -7Z"/>'
                body += f'<path fill="{right}" d="M8 10l25 -15v-{h}l-25 15Z"/>'
                body += f'<path fill="{roof}" d="M-26 {3-h}l25 -15 34 7-25 15Z"/>'
                for level in range(0, h-9, 9):
                    for j in range(4):
                        if (level + j + col) % 3:
                            body += rect(-21+j*7, -h+10+j+level, 4, 3, "#e6edf3")
                body += f'<path d="M15 0v-{h-8}m8 {h-13}v-{h-8}" stroke="{roof}" opacity=".6"/>'
            body += '</g>\n'
    body += f'<path d="M48 278l615 103 168 -107" fill="none" stroke="{road}" stroke-width="9"/>'
    for i, color in enumerate(["#94daff", "#94daff", "#ffffff"]):
        body += (f'<circle r="4" fill="{color}"><animateMotion path="M48 278l615 103 168 -107" '
                 f'dur="19s" begin="-{6*i}s" repeatCount="indefinite"/></circle>')
    body += text(30, 376, "Oldest at back left   /   Newest at front right", 17, ink)
    # The line uses the same 52 weeks as the towers, on a linear scale.
    peak = max(1, max(n for _, n in weeks))
    accent = "#296488" if light else "#94daff"
    body += text(30, 455, "Weekly activity", 24, ink)
    for level in (0, peak):
        y = 602 - 120 * level / peak
        body += text(24, y + 6, str(level), 17, ink)
        body += rect(75, y, 835, 1, road)
    points = " ".join(f"{75 + i * 835 / 51:.1f},{602 - 120*n/peak:.1f}"
                      for i, (_, n) in enumerate(weeks))
    body += f'<polygon points="75,602 {points} 910,602" fill="{accent}" opacity=".12"/>'
    body += f'<polyline points="{points}" stroke="{accent}" stroke-width="3" stroke-linejoin="round" fill="none"/>'
    for i in (0, 13, 26, 39, 51):
        body += text(round(42 + i * 825 / 51), 639, weeks[i][0].strftime("%b %y"), 17, ink)
    return svg(960, 666, "Contribution City and weekly activity over 52 weeks", body)


def replace_block(source, name, value):
    start, end = (f"<!-- {name}:{part} -->" for part in ("START", "END"))
    if source.count(start) != 1 or source.count(end) != 1 or source.index(start) >= source.index(end):
        raise ValueError(f"Check the {name} markers")
    return source.split(start)[0] + start + "\n" + value + "\n" + end + source.split(end)[1]


def safe(cell):
    return ''.join(c if c.isalnum() or c in ' .,-' else f'&#{ord(c)};' for c in ' '.join(cell.split()))


def generate(source, data, days, initial=False):
    repos = sorted((r for r in data if not (r["private"] or r["fork"] or r["archived"])
                    and r["name"].lower() != USER.lower() and r["pushed_at"]),
                   key=lambda r: (r["pushed_at"], r["name"]), reverse=True)
    if not repos or any(not re.fullmatch(r"[A-Za-z0-9_.-]+", r["name"]) for r in repos):
        raise ValueError("Incomplete project list")
    base = "https://github.com/" + USER + "/"
    featured = repos[0]
    title = safe(details(featured)[0])
    source = replace_block(source, "PLAYER", f'<a href="{base}{featured["name"]}"><img src="assets/vinyl.svg" width="100%" alt="Latest project push · {title}"></a>')
    weeks = list(groups(days))
    scope = "public commits on default branches" if initial else "contributions visible in GitHub’s calendar"
    summary = (f'**{sum(n for _, n in weeks)} {scope}** · {weeks[0][0]} to {max(days)}\n\n'
               '<picture>\n  <source media="(prefers-color-scheme: dark)" srcset="assets/city-dark.svg">\n'
               '  <img src="assets/city-light.svg" width="100%" alt="Weekly activity graph and 52 weeks of towers, grouped into four rows of 13 weeks">\n</picture>\n\n'
               'Each plot covers seven days. Read left to right, starting with the back row. '
               'Flat plots are quiet weeks, silver towers show 1–3 and blue towers show 4 or more. Height uses a capped logarithmic scale.')
    source = replace_block(source, "CITY", summary)
    languages = Counter(r["language"] for r in repos if r["name"] != "prepai-study-platform" and r["language"])
    langs = " · ".join(f"{safe(k)} {v}" for k, v in languages.most_common())
    project_label = "project" if len(repos) == 1 else "projects"
    recent = ['| Active days | Current streak | Public projects | Stars | Forks |',
              '| :---: | :---: | :---: | :---: | :---: |',
              f'| **{sum(n > 0 for n in days.values())}** | **{active_streak(days)}d** | **{len(repos)} {project_label}** | {sum(r["stargazers_count"] for r in repos)} | {sum(r["forks_count"] for r in repos)} |',
              '', f'<sub>Activity from {weeks[0][0]} to {max(days)} based on {scope}.</sub>',
              '', 'Primary languages by repository count · '+langs, '',
              '<sub>Excludes forks, archived repositories and this profile. Language counts skip PrepAI because it includes a virtual environment.</sub>',
              '', '### Latest pushes', '', '| Project | What it does | Pushed (UTC) |', '| --- | --- | --- |']
    for repo in repos[:5]:
        title, _, desc = details(repo)
        recent.append(f'| [{safe(title)}]({base}{repo["name"]})<br><sub>{safe(repo["language"] or "Unclassified")}</sub> | {safe(clip(desc, 84))} | {repo["pushed_at"][:10]} |')
    source = replace_block(source, "RECENT", "\n".join(recent))
    assets = {"vinyl": player(featured), "city-dark": city(weeks, False), "city-light": city(weeks, True)}
    for body in assets.values():
        ElementTree.fromstring(body)
    return {"README.md": source, **{f"assets/{k}.svg": v for k, v in assets.items()}}


def write(files):
    for name, content in files.items():
        (ROOT / name).write_text(content, encoding="utf-8")


if __name__ == "__main__":
    write(generate((ROOT / "README.md").read_text(encoding="utf-8"), repositories(), calendar()))
