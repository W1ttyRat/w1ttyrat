# Generates assets/stats.svg (light/dark) from public GitHub data for the profile README.
import json, os, urllib.request
from datetime import date
from collections import Counter

USER = "W1ttyRat"

def get(path):
    req = urllib.request.Request("https://api.github.com" + path)
    token = os.environ.get("GITHUB_TOKEN")
    if token:
        req.add_header("Authorization", "Bearer " + token)
    with urllib.request.urlopen(req) as r:
        return json.load(r)

def graphql(query):
    req = urllib.request.Request("https://api.github.com/graphql", json.dumps({"query": query}).encode())
    req.add_header("Authorization", "Bearer " + os.environ["GITHUB_TOKEN"])
    with urllib.request.urlopen(req) as r:
        return json.load(r)["data"]["user"]

user = get(f"/users/{USER}")
repos = [r for r in get(f"/users/{USER}/repos?per_page=100&type=owner") if not r["fork"]]
stars = sum(r["stargazers_count"] for r in repos)
langs = Counter(r["language"] for r in repos if r["language"]).most_common(5)
total = sum(n for _, n in langs)
colors = ["#2F7FA8", "#F2B84B", "#E58FA3", "#6CC0E8", "#8FB996"]

# Contribution totals, summed per year since the account was created
totals = dict(commits=0, prs=0, issues=0, reviews=0)
for year in range(int(user["created_at"][:4]), date.today().year + 1):
    c = graphql(f'{{user(login:"{USER}"){{contributionsCollection(from:"{year}-01-01T00:00:00Z",to:"{year}-12-31T23:59:59Z")'
                '{totalCommitContributions totalPullRequestContributions totalIssueContributions totalPullRequestReviewContributions}}}')["contributionsCollection"]
    totals["commits"] += c["totalCommitContributions"]
    totals["prs"] += c["totalPullRequestContributions"]
    totals["issues"] += c["totalIssueContributions"]
    totals["reviews"] += c["totalPullRequestReviewContributions"]

stats = [("Commits", totals["commits"]), ("Pull requests", totals["prs"]), ("Issues", totals["issues"]), ("Reviews", totals["reviews"]),
         ("Public repos", len(repos)), ("Stars", stars), ("Followers", user["followers"])]
out = ['<svg xmlns="http://www.w3.org/2000/svg" width="800" height="190" viewBox="0 0 800 190" role="img" aria-label="GitHub stats">',
 '<style>.bg{fill:#E6EDEE}.n{fill:#1F3A4D;font:700 28px sans-serif}.l{fill:#1F3A4D;font:13px sans-serif;opacity:.75}.h{fill:#1F3A4D;font:600 13px sans-serif}'
 '@media (prefers-color-scheme: dark){.bg{fill:#1F3A4D}.n{fill:#F2B84B}.l,.h{fill:#E6EDEE}}</style>',
 '<rect class="bg" width="800" height="190" rx="8"/>']
for i, (label, val) in enumerate(stats):
    x, y = 30 + (i % 4) * 100, (62 if i < 4 else 134)
    out.append(f'<text class="n" x="{x}" y="{y}">{val}</text><text class="l" x="{x}" y="{y+24}">{label}</text>')
out.append('<text class="h" x="440" y="36">Top languages (by repo)</text>')
x = 440
for (name, n), c in zip(langs, colors):
    w = 330 * n / total
    out.append(f'<rect x="{x:.1f}" y="48" width="{w:.1f}" height="10" fill="{c}"/>')
    x += w
for i, ((name, n), c) in enumerate(zip(langs, colors)):
    lx, ly = 440 + (i % 3) * 120, 90 + (i // 3) * 26
    out.append(f'<circle cx="{lx+5}" cy="{ly-4}" r="5" fill="{c}"/><text class="l" x="{lx+16}" y="{ly}">{name} {n}</text>')
out.append('</svg>')
open("assets/stats.svg", "w", encoding="utf-8").write(chr(10).join(out))
