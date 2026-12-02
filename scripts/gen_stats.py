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

# Contribution totals, summed per year since the account was created
totals = dict(commits=0, prs=0, issues=0, reviews=0)
for year in range(int(user["created_at"][:4]), date.today().year + 1):
    c = graphql(f'{{user(login:"{USER}"){{contributionsCollection(from:"{year}-01-01T00:00:00Z",to:"{year}-12-31T23:59:59Z")'
                '{totalCommitContributions totalPullRequestContributions totalIssueContributions totalPullRequestReviewContributions}}}')["contributionsCollection"]
    totals["commits"] += c["totalCommitContributions"]
    totals["prs"] += c["totalPullRequestContributions"]
    totals["issues"] += c["totalIssueContributions"]
    totals["reviews"] += c["totalPullRequestReviewContributions"]


# Sticker style, matching scripts/gen_cards.py
INK, CREAM = "#1B1B1F", "#FFF4D6"
tiles = [("#FF8FB1", "#7FE0B5", "#FFE14D", "#8FC1FF")[i % 4] for i in range(7)]
langcols = ["#FF8FB1", "#7FE0B5", "#FFE14D", "#8FC1FF", "#FF9F68"]

stats = [("Commits", totals["commits"]), ("Pull requests", totals["prs"]), ("Issues", totals["issues"]), ("Reviews", totals["reviews"]),
         ("Public repos", len(repos)), ("Stars", stars), ("Followers", user["followers"])]
out = ['<svg xmlns="http://www.w3.org/2000/svg" width="800" height="200" viewBox="0 0 800 200" role="img" aria-label="GitHub stats">',
 "<g font-family=\"ui-monospace,SFMono-Regular,Consolas,'Liberation Mono',Menlo,monospace\">",
 f'<rect x="12" y="12" width="780" height="180" rx="14" fill="{INK}"/>',
 f'<rect x="6" y="6" width="780" height="180" rx="14" fill="{CREAM}" stroke="{INK}" stroke-width="3"/>']
for i, (label, val) in enumerate(stats):
    tx, ty = 26 + (i % 4) * 102, 26 + (i // 4) * 80
    out.append(f'<rect x="{tx+3}" y="{ty+3}" width="94" height="66" rx="8" fill="{INK}"/>'
               f'<rect x="{tx}" y="{ty}" width="94" height="66" rx="8" fill="{tiles[i]}" stroke="{INK}" stroke-width="2.5"/>'
               f'<text x="{tx+10}" y="{ty+32}" font-size="24" font-weight="700" fill="{INK}">{val}</text>'
               f'<text x="{tx+10}" y="{ty+53}" font-size="11" fill="{INK}">{label}</text>')
out.append(f'<text x="338" y="146" font-size="11" fill="#7C8F94">as of {date.today().isoformat()}</text>')
out.append(f'<text x="450" y="40" font-size="14" font-weight="700" fill="{INK}">Top languages (by repo)</text>')
x = 450.0
for (name, n), c in zip(langs, langcols):
    w = 320 * n / total
    out.append(f'<rect x="{x:.1f}" y="54" width="{w:.1f}" height="18" fill="{c}" stroke="{INK}" stroke-width="2.5"/>')
    x += w
for i, ((name, n), c) in enumerate(zip(langs, langcols)):
    lx, ly = 450 + (i % 2) * 165, 108 + (i // 2) * 28
    out.append(f'<circle cx="{lx+7}" cy="{ly-4}" r="7" fill="{c}" stroke="{INK}" stroke-width="2.5"/>'
               f'<text x="{lx+22}" y="{ly}" font-size="13" fill="{INK}">{name} {n}</text>')
out.append('</g></svg>')
open("assets/stats.svg", "w", encoding="utf-8").write(chr(10).join(out))
