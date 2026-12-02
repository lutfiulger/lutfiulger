"""Live profile widgets: stats card, contribution heatmap, language bar.

Run in GitHub Actions (see .github/workflows/profile.yml) or locally:
    GH_USER=lutfiulger GH_TOKEN=$(gh auth token) python tools/gen_stats.py
Writes assets/generated/{stats,contrib,langs}.svg. Uses only the standard library.
"""
import json
import os
import sys
import urllib.request
from datetime import date
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from make_assets import (  # noqa: E402
    AMBER, BLUE, CARDG, LINE, MUTED, MONO, RED, SOFT, TEAL, TEXT, VIOLET, W, panel, svg, t,
)

OUT = Path(__file__).resolve().parent.parent / "assets" / "generated"
USER = os.environ.get("GH_USER", "lutfiulger")
TOKEN = os.environ.get("GH_TOKEN", "")

QUERY = """
query($login: String!) {
  user(login: $login) {
    createdAt
    followers { totalCount }
    repositories(first: 100, ownerAffiliations: OWNER, isFork: false, privacy: PUBLIC) {
      totalCount
      nodes {
        stargazerCount
        languages(first: 10, orderBy: {field: SIZE, direction: DESC}) {
          edges { size node { name color } }
        }
      }
    }
    contributionsCollection {
      totalCommitContributions
      totalPullRequestContributions
      totalIssueContributions
      restrictedContributionsCount
      contributionCalendar {
        totalContributions
        weeks { contributionDays { date contributionCount } }
      }
    }
  }
}
"""


def fetch():
    req = urllib.request.Request(
        "https://api.github.com/graphql",
        data=json.dumps({"query": QUERY, "variables": {"login": USER}}).encode(),
        headers={"Authorization": f"bearer {TOKEN}", "User-Agent": "profile-widgets"},
    )
    with urllib.request.urlopen(req, timeout=30) as r:
        data = json.load(r)
    if "errors" in data:
        raise SystemExit(f"GraphQL error: {data['errors']}")
    return data["data"]["user"]


def streaks(days):
    best = cur = 0
    for d in days:
        cur = cur + 1 if d["contributionCount"] else 0
        best = max(best, cur)
    # current streak: count back from today (today may still be empty)
    now = 0
    for i, d in enumerate(reversed(days)):
        if d["contributionCount"]:
            now += 1
        elif i:
            break
    return now, best


def stats_svg(u, days):
    cc = u["contributionsCollection"]
    repos = u["repositories"]
    now, best = streaks(days)
    items = [
        ("Contributions · 1y", cc["contributionCalendar"]["totalContributions"], VIOLET),
        ("Commits · 1y", cc["totalCommitContributions"], BLUE),
        ("Current streak", f"{now}d", TEAL),
        ("Longest streak", f"{best}d", AMBER),
        ("Public repos", repos["totalCount"], RED),
        ("Stars earned", sum(n["stargazerCount"] for n in repos["nodes"]), SOFT),
    ]
    h = 150
    cw = W / len(items)
    b = panel(W, h)
    for i, (label, val, col) in enumerate(items):
        cx = cw * i + cw / 2
        if i:
            b += f'<line x1="{cw*i:.1f}" y1="34" x2="{cw*i:.1f}" y2="{h-34}" stroke="{LINE}"/>'
        b += t(round(cx, 1), 78, str(val), 34, TEXT, 600, anchor="middle")
        b += f'<rect x="{cx-14:.1f}" y="92" width="28" height="3" rx="1.5" fill="{col}"/>'
        b += t(round(cx, 1), 120, label, 14, SOFT, anchor="middle")
    return svg(W, h, b, CARDG, "GitHub stats: " + ", ".join(f"{l} {v}" for l, v, _ in items))


def contrib_svg(u):
    weeks = u["contributionsCollection"]["contributionCalendar"]["weeks"]
    total = u["contributionsCollection"]["contributionCalendar"]["totalContributions"]
    cell, gap = 16, 4
    left, top = 56, 58
    h = top + 7 * (cell + gap) + 44
    shades = ["#1a2030", "#3b2f6b", "#5b46a8", "#8a6ff0", "#c3b2ff"]
    peak = max([d["contributionCount"] for w in weeks for d in w["contributionDays"]] + [1])
    b = panel(W, h)
    noun = "contribution" if total == 1 else "contributions"
    b += t(40, 38, f"{total} {noun} in the last year", 16, TEXT, 600)
    b += t(40, h - 22, f"updated {date.today().isoformat()}", 12, MUTED, 400, MONO)
    for r, name in [(1, "Mon"), (3, "Wed"), (5, "Fri")]:
        b += t(left - 12, top + r * (cell + gap) + 12, name, 11, MUTED, anchor="end")
    month, last_label = None, -9
    weeks = weeks[-53:]
    for wi, w in enumerate(weeks):
        x = left + wi * (cell + gap)
        first = w["contributionDays"][0]["date"]
        if first[5:7] != month:
            month = first[5:7]
            if wi - last_label >= 3 and wi < len(weeks) - 2:
                last_label = wi
                b += t(x, top - 10, date.fromisoformat(first).strftime("%b"), 11, MUTED)
        for d in w["contributionDays"]:
            row = date.fromisoformat(d["date"]).isoweekday() % 7
            c = d["contributionCount"]
            lvl = 0 if c == 0 else min(4, 1 + int(3 * c / peak))
            b += (f'<rect x="{x}" y="{top + row*(cell+gap)}" width="{cell}" height="{cell}" rx="3.5" '
                  f'fill="{shades[lvl]}"><title>{d["date"]}: {c}</title></rect>')
    lx = W - 40 - 5 * (cell + gap) - 70
    b += t(lx - 8, h - 22, "less", 11, MUTED, anchor="end")
    for i, s in enumerate(shades):
        b += f'<rect x="{lx + i*(cell+gap)}" y="{h-34}" width="{cell}" height="{cell}" rx="3.5" fill="{s}"/>'
    b += t(lx + 5 * (cell + gap) + 4, h - 22, "more", 11, MUTED)
    return svg(W, h, b, CARDG, f"Contribution heatmap: {total} contributions in the last year")


def langs_svg(u):
    totals = {}
    colors = {}
    for repo in u["repositories"]["nodes"]:
        for e in repo["languages"]["edges"]:
            n = e["node"]["name"]
            totals[n] = totals.get(n, 0) + e["size"]
            colors[n] = e["node"]["color"] or SOFT
    top = sorted(totals.items(), key=lambda kv: -kv[1])[:8]
    h = 170
    b = panel(W, h)
    b += t(40, 46, "Most used languages", 16, TEXT, 600)
    b += t(W - 40, 46, "public repositories", 12, MUTED, 400, MONO, "end")
    if not top:
        b += f'<rect x="40" y="70" width="{W-80}" height="14" rx="7" fill="#1a2030"/>'
        b += t(40, 126, "No public code yet. The first repositories are on the way.", 15, SOFT)
        return svg(W, h, b, CARDG, "Most used languages: none yet")
    s = sum(v for _, v in top)
    x, bar_w = 40.0, W - 80
    b += f'<clipPath id="bar"><rect x="40" y="70" width="{bar_w}" height="14" rx="7"/></clipPath><g clip-path="url(#bar)">'
    for n, v in top:
        w = bar_w * v / s
        b += f'<rect x="{x:.1f}" y="70" width="{w+1:.1f}" height="14" fill="{colors[n]}"/>'
        x += w
    b += "</g>"
    cols = 4
    for i, (n, v) in enumerate(top):
        cx = 40 + (i % cols) * (bar_w / cols)
        cy = 116 + (i // cols) * 28
        b += f'<circle cx="{cx+6:.1f}" cy="{cy-5}" r="6" fill="{colors[n]}"/>'
        b += t(round(cx + 20, 1), cy, f"{n}", 14, TEXT, 500)
        b += t(round(cx + 20 + len(n) * 8.2 + 8, 1), cy, f"{100*v/s:.1f}%", 13, MUTED, 400, MONO)
    return svg(W, h, b, CARDG, "Most used languages: " + ", ".join(f"{n} {100*v/s:.1f}%" for n, v in top))


def main():
    if not TOKEN:
        raise SystemExit("GH_TOKEN is not set")
    OUT.mkdir(parents=True, exist_ok=True)
    u = fetch()
    days = [d for w in u["contributionsCollection"]["contributionCalendar"]["weeks"] for d in w["contributionDays"]]
    (OUT / "stats.svg").write_text(stats_svg(u, days), encoding="utf-8")
    (OUT / "contrib.svg").write_text(contrib_svg(u), encoding="utf-8")
    (OUT / "langs.svg").write_text(langs_svg(u), encoding="utf-8")
    print("widgets written to", OUT)


if __name__ == "__main__":
    main()
