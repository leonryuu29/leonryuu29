#!/usr/bin/env python3
"""Render Lauren Tan-inspired Activity Overview SVGs (light + dark) from data/activity-overview.json.

Usage:
    python scripts/render_activity_overview.py            # render from existing JSON
    python scripts/render_activity_overview.py --refresh  # refresh public-only stats via gh api graphql, then render
"""
import argparse
import datetime as dt
import json
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA_PATH = ROOT / "data" / "activity-overview.json"

THEMES = {
    "light": {
        "bg": "#ffffff",
        "border": "#d1d9e0",
        "divider": "#e8ecef",
        "ink": "#1f2328",
        "muted": "#59636e",
        "link": "#0969da",
        "axis": "#1a7f37",
        "poly_fill": "#2da44e",
        "poly_opacity": "0.42",
        "dot_fill": "#ffffff",
        "dot_stroke": "#1a7f37",
        "icon": "#59636e",
        "pill_bg": "#f6f8fa",
        "pill_border": "#d1d9e0",
    },
    "dark": {
        "bg": "#0d1117",
        "border": "#30363d",
        "divider": "#21262d",
        "ink": "#e6edf3",
        "muted": "#8b949e",
        "link": "#4493f8",
        "axis": "#3fb950",
        "poly_fill": "#3fb950",
        "poly_opacity": "0.36",
        "dot_fill": "#0d1117",
        "dot_stroke": "#3fb950",
        "icon": "#8b949e",
        "pill_bg": "#161b22",
        "pill_border": "#30363d",
    },
}


def esc(s):
    return str(s).replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def refresh_from_github(login="leonryuu29"):
    query = (
        "query($login: String!) { user(login: $login) { "
        "contributionsCollection { "
        "totalCommitContributions totalIssueContributions "
        "totalPullRequestContributions totalPullRequestReviewContributions "
        "contributionCalendar { totalContributions } "
        "commitContributionsByRepository(maxRepositories: 12) { "
        "repository { nameWithOwner isPrivate } contributions { totalCount } } } "
        "repositories(privacy: PUBLIC) { totalCount } } }"
    )
    out = subprocess.check_output(
        ["gh", "api", "graphql", "-f", f"query={query}", "-f", f"login={login}"],
        text=True,
        encoding="utf-8",
    )
    payload = json.loads(out)["data"]["user"]
    cc = payload["contributionsCollection"]
    public_repos = [
        item["repository"]["nameWithOwner"]
        for item in cc["commitContributionsByRepository"]
        if not item["repository"]["isPrivate"] and item["repository"]["nameWithOwner"] != f"{login}/{login}"
    ]
    top_public = public_repos[:4]
    pub_total = payload["repositories"]["totalCount"]
    data = {
        "commits": cc["totalCommitContributions"],
        "pull_requests": cc["totalPullRequestContributions"],
        "issues": cc["totalIssueContributions"],
        "code_reviews": cc["totalPullRequestReviewContributions"],
        "total_contributions": cc["contributionCalendar"]["totalContributions"],
        "public_repos_count": pub_total,
        "top_public_repos": top_public,
        "other_repos_count": max(0, pub_total - len(top_public)),
        "window": "Past 12 months",
        "updated_at": dt.date.today().isoformat(),
    }
    DATA_PATH.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    return data


def short_repo(full_name):
    return full_name.split("/", 1)[1] if "/" in full_name else full_name


def arm_len(val, max_val, max_arm=62.0, min_arm=16.0):
    if val <= 0 or max_val <= 0:
        return 0.0
    return max(min_arm, max_arm * ((val / float(max_val)) ** 0.62))


def render_svg(data, theme_name):
    t = THEMES[theme_name]
    W, H = 840, 248

    commits = int(data["commits"])
    prs = int(data["pull_requests"])
    issues = int(data["issues"])
    reviews = int(data["code_reviews"])
    total = int(data["total_contributions"])
    other_cnt = int(data["other_repos_count"])
    window = data.get("window", "Past 12 months")
    repos = data["top_public_repos"]
    short_names = [short_repo(r) for r in repos]

    # Radar geometry (right column)
    cx, cy = 634.0, 126.0
    axis_r = 66.0
    max_val = max(commits, prs, issues, reviews, 1)

    r_top = arm_len(reviews, max_val)
    r_right = arm_len(issues, max_val)
    r_bottom = arm_len(prs, max_val)
    r_left = arm_len(commits, max_val)

    pts = [
        (cx, cy - r_top),      # top: Code reviews
        (cx + r_right, cy),    # right: Issues
        (cx, cy + r_bottom),   # bottom: Pull requests
        (cx - r_left, cy),     # left: Commits
    ]
    pts_str = " ".join(f"{px:.1f},{py:.1f}" for px, py in pts)

    # Repo text wrapping cleanly into 2 lines max
    line1 = ", ".join(short_names[:2]) + ("," if len(short_names) > 2 else "")
    line2 = ", ".join(short_names[2:])
    line3 = f"and {other_cnt} other public repositories"

    summary_items = [
        (str(commits), "Commits"),
        (str(prs), "Pull requests"),
        (str(issues), "Issues"),
        (str(reviews), "Reviews"),
    ]
    summary_svg = []
    for idx, (num, label) in enumerate(summary_items):
        sx = 28 + idx * 96
        summary_svg.append(
            f'<text x="{sx}" y="196" class="stat-num">{esc(num)}</text>\n'
            f'    <text x="{sx}" y="213" class="stat-lbl">{esc(label)}</text>'
        )

    # Dots at each vertex
    dots_svg = "\n    ".join(
        f'<circle cx="{px:.1f}" cy="{py:.1f}" r="4.0" fill="{t["dot_fill"]}" stroke="{t["dot_stroke"]}" stroke-width="2.1"/>'
        for px, py in pts
    )

    badge_text = f"{window} · {total} contributions"
    badge_w = int(len(badge_text) * 5.75 + 18)

    aria = (
        f"Activity overview ({window}): {commits} commits, {prs} pull requests, "
        f"{issues} issues, {reviews} code reviews across {total} contributions."
    )

    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="{esc(aria)}">
  <defs>
    <style>
      text {{ font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', 'Noto Sans', Helvetica, Arial, sans-serif; }}
      .title {{ font-size: 15px; font-weight: 600; fill: {t["ink"]}; }}
      .pill-txt {{ font-size: 11px; font-weight: 500; fill: {t["muted"]}; }}
      .body {{ font-size: 13px; fill: {t["ink"]}; }}
      .repo {{ font-size: 13px; font-weight: 600; fill: {t["link"]}; }}
      .muted {{ font-size: 12.5px; fill: {t["muted"]}; }}
      .stat-num {{ font-size: 19px; font-weight: 700; fill: {t["ink"]}; }}
      .stat-lbl {{ font-size: 11.5px; fill: {t["muted"]}; }}
      .ax-num {{ font-size: 13.5px; font-weight: 700; fill: {t["ink"]}; }}
      .ax-lbl {{ font-size: 12px; fill: {t["muted"]}; }}
    </style>
  </defs>

  <rect x="0.5" y="0.5" width="{W - 1}" height="{H - 1}" rx="12" fill="{t["bg"]}" stroke="{t["border"]}"/>

  <!-- Left column -->
  <text x="28" y="42" class="title">Activity overview</text>
  <rect x="{410 - badge_w}" y="26" width="{badge_w}" height="22" rx="11" fill="{t["pill_bg"]}" stroke="{t["pill_border"]}"/>
  <text x="{410 - badge_w / 2:.1f}" y="41" class="pill-txt" text-anchor="middle">{esc(badge_text)}</text>

  <!-- Repo book icon (Octicon repo) -->
  <g transform="translate(28, 76)" fill="{t["icon"]}">
    <path d="M2 2.5A2.5 2.5 0 0 1 4.5 0h8.75a.75.75 0 0 1 .75.75v12.5a.75.75 0 0 1-.75.75h-2.5a.75.75 0 0 1 0-1.5h1.75v-2h-8a1 1 0 0 0-.714 1.7.75.75 0 1 1-1.072 1.05A2.495 2.495 0 0 1 2 11.5Zm10.5-1h-8a1 1 0 0 0-1 1v6.708A2.486 2.486 0 0 1 4.5 9h8ZM5 12.25a.25.25 0 0 1 .25-.25h3.5a.25.25 0 0 1 .25.25v3.25a.25.25 0 0 1-.4.2l-1.45-1.087a.249.249 0 0 0-.3 0L5.4 15.7a.25.25 0 0 1-.4-.2Z"/>
  </g>
  <text x="52" y="88" class="body">Contributed to</text>
  <text x="52" y="109" class="repo">{esc(line1)}</text>
  <text x="52" y="129" class="repo">{esc(line2)}</text>
  <text x="52" y="149" class="muted">{esc(line3)}</text>

  <line x1="28" y1="168" x2="410" y2="168" stroke="{t["divider"]}" stroke-width="1"/>
  <g>
    {chr(10).join("    " + s for s in summary_svg).strip()}
  </g>

  <!-- Vertical divider -->
  <line x1="436" y1="28" x2="436" y2="220" stroke="{t["divider"]}" stroke-width="1"/>

  <!-- Right column: 4-axis cross radar -->
  <g>
    <line x1="{cx:.0f}" y1="{cy - axis_r:.0f}" x2="{cx:.0f}" y2="{cy + axis_r:.0f}" stroke="{t["axis"]}" stroke-width="2" stroke-linecap="round"/>
    <line x1="{cx - axis_r:.0f}" y1="{cy:.0f}" x2="{cx + axis_r:.0f}" y2="{cy:.0f}" stroke="{t["axis"]}" stroke-width="2" stroke-linecap="round"/>

    <g class="radar">
      <polygon points="{pts_str}" fill="{t["poly_fill"]}" fill-opacity="{t["poly_opacity"]}" stroke="{t["axis"]}" stroke-width="1.8" stroke-linejoin="round"/>
      {dots_svg}
    </g>

    <!-- Top: Code reviews -->
    <text x="{cx:.0f}" y="31" class="ax-num" text-anchor="middle">{esc(reviews)}</text>
    <text x="{cx:.0f}" y="47" class="ax-lbl" text-anchor="middle">Code reviews</text>

    <!-- Right: Issues -->
    <text x="{cx + axis_r + 14:.0f}" y="{cy - 2:.0f}" class="ax-num" text-anchor="start">{esc(issues)}</text>
    <text x="{cx + axis_r + 14:.0f}" y="{cy + 15:.0f}" class="ax-lbl" text-anchor="start">Issues</text>

    <!-- Bottom: Pull requests -->
    <text x="{cx:.0f}" y="213" class="ax-num" text-anchor="middle">{esc(prs)}</text>
    <text x="{cx:.0f}" y="229" class="ax-lbl" text-anchor="middle">Pull requests</text>

    <!-- Left: Commits -->
    <text x="{cx - axis_r - 14:.0f}" y="{cy - 2:.0f}" class="ax-num" text-anchor="end">{esc(commits)}</text>
    <text x="{cx - axis_r - 14:.0f}" y="{cy + 15:.0f}" class="ax-lbl" text-anchor="end">Commits</text>
  </g>
</svg>
'''


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--refresh", action="store_true", help="Refresh data/activity-overview.json from GitHub GraphQL")
    args = ap.parse_args()

    if args.refresh:
        data = refresh_from_github()
    else:
        data = json.loads(DATA_PATH.read_text(encoding="utf-8"))

    for theme in ("light", "dark"):
        out = ROOT / "assets" / f"activity-overview-{theme}.svg"
        out.write_text(render_svg(data, theme), encoding="utf-8")
        print(f"wrote {out.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
