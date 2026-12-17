"""Refresh the profile's Ongoing Work block from an explicitly selected public repo.

Run from any directory with Python 3.10+: python scripts/update_ongoing_work.py
Edit config/ongoing-work.json to switch projects. GITHUB_TOKEN is optional.
No automatic commits; review the README diff before committing.
"""
from datetime import datetime, timedelta, timezone
import json
from html import escape
from string import Template
import os
from pathlib import Path
import re
from urllib.error import HTTPError
from urllib.parse import urlencode
from urllib.request import Request, urlopen

ROOT = Path(__file__).resolve().parents[1]
START = "<!-- ongoing-work:start -->"
END = "<!-- ongoing-work:end -->"


def api(path, **query):
    url = "https://api.github.com" + path
    if query:
        url += "?" + urlencode(query)
    headers = {
        "Accept": "application/vnd.github+json",
        "User-Agent": "portfolio-ongoing-work",
        "X-GitHub-Api-Version": "2022-11-28",
    }
    token = os.environ.get("GITHUB_TOKEN")
    if token:
        headers["Authorization"] = "Bearer " + token
    with urlopen(Request(url, headers=headers), timeout=20) as response:
        return json.load(response), response.headers.get("Link", "")


def metrics(repo):
    if not re.fullmatch(r"[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+", repo):
        raise ValueError("repository must be owner/name")
    metadata, _ = api("/repos/" + repo)
    if metadata["private"] or metadata.get("visibility", "public") != "public":
        raise ValueError("Select a public repository only; no private metrics published.")
    branch = metadata["default_branch"]
    since = (datetime.now(timezone.utc) - timedelta(days=30)).isoformat()
    count = 0
    last = "No commits yet"
    try:
        latest, _ = api("/repos/" + repo + "/commits", sha=branch, per_page=1)
        if latest:
            last = latest[0]["commit"]["committer"]["date"][:10]
        page = 1
        while True:
            commits, links = api("/repos/" + repo + "/commits",
                                 sha=branch, since=since, per_page=100, page=page)
            count += len(commits)
            if 'rel="next"' not in links:
                break
            page += 1
    except HTTPError as exc:
        if exc.code != 409 or count:
            raise
    issues, _ = api("/search/issues", q=f"repo:{repo} is:issue is:open", per_page=1)
    if issues.get("incomplete_results"):
        raise RuntimeError("Issue count incomplete; keeping previous README.")
    return count, issues["total_count"], last


def render_hud(config, count=None, issues=None, last=None):
    milestones = config["milestones"]
    completed = config["completed_milestones"]
    active = config["active_milestone"]
    if len(milestones) != 5 or not 0 <= completed <= 5:
        raise ValueError("HUD requires five milestones and a valid completed count")
    if completed < 5 and active != completed:
        raise ValueError("Active milestone must be the next unfinished milestone")
    if any(len(label) > 20 for label in milestones) or len(config["name"]) > 32:
        raise ValueError("HUD labels too long")
    segments = []
    for i, label in enumerate(milestones):
        x = 26 + 232 * i
        state = "done" if i < completed else "active" if i == active else "inactive"
        color = {"done": "#9fc8ff", "active": "#ffb781", "inactive": "#8ca3c0"}[state]
        border = "#ffbf8e" if state == "active" else "#405c7c"
        weight = "700" if state == "active" else "400"
        segments.append(
            f'<g><rect x="{x}" y="89" width="220" height="17" rx="4" '
            f'fill="url(#{state})" stroke="{border}" stroke-width="1"/>'
            f'<text x="{x}" y="130" font-size="16" font-weight="{weight}" '
            f'fill="{color}">{i+1:02d} / {escape(label)}</text></g>'
        )
    phase = milestones[active] if completed < 5 else "Complete"
    if count is None:
        phase = "Planning" if active == 0 else phase
    values = {
        "alt": escape(f"{config['name']}: {config['phase']}; {completed} of 5 milestones completed; "
                      + ("repository not published" if count is None else
                         f"{count} commits in 30 days, {issues} open issues, latest commit {last}"), quote=True),
        "stage_counter": f"STAGE {active+1:02d} / 05" if completed < 5 else "MILESTONES COMPLETE",
        "name": escape(config["name"]),
        "completion": f"{completed} / 5 milestones completed",
        "segments": "\n ".join(segments),
        "phase": escape(phase),
        "commits": str(count) if count is not None else "—",
        "issues": str(issues) if issues is not None else "—",
        "latest": escape(last or "Not published"),
    }
    template = Template((ROOT / "assets/ongoing-work.template.svg").read_text(encoding="utf-8"))
    return template.substitute(values)


def render(config):
    lines = [
        START,
        "## Ongoing Work",
        "",
        f"### {config['name']} — {config['subtitle']}",
        "",
        "**In development** · " + config["scope"],
        "",
        "  \n".join(config["intro"]),
        "",
        "![Active project milestone and repository activity HUD](assets/ongoing-work.svg)",
        "",
    ]
    repo = config.get("repository")
    if repo:
        count, issues, last = metrics(repo)
        svg = render_hud(config, count, issues, last)
        lines += [
            f"[Repository](https://github.com/{repo}) · "
            f"[Development activity](https://github.com/{repo}/commits) · "
            f"[Open issues](https://github.com/{repo}/issues)",
            "",
            "<sub>Milestones are manually verified. Commits are from the default branch over the last 30 days; "
            "open issues exclude pull requests. Counts are activity indicators, not measures of completion.</sub>",
        ]
    else:
        svg = render_hud(config)
        lines += ["<sub>Milestones are manually verified; repository metrics pending publication.</sub>"]
    return "\n".join(lines + [END]), svg


def main():
    config = json.loads((ROOT / "config/ongoing-work.json").read_text(encoding="utf-8"))
    readme = ROOT / "README.md"
    old = readme.read_text(encoding="utf-8")
    if old.count(START) != 1 or old.count(END) != 1 or old.index(START) >= old.index(END):
        raise ValueError("Missing or duplicate Ongoing Work markers")
    block, svg = render(config)
    new = old[:old.index(START)] + block + old[old.index(END) + len(END):]
    hud = ROOT / "assets/ongoing-work.svg"
    if not hud.exists() or hud.read_text(encoding="utf-8") != svg:
        hud.write_text(svg, encoding="utf-8")
        print("Ongoing Work HUD refreshed.")
    if new != old:
        readme.write_text(new, encoding="utf-8")
        print("Ongoing Work refreshed. Review the diff before committing.")
    else:
        print("Ongoing Work unchanged.")


if __name__ == "__main__":
    main()
