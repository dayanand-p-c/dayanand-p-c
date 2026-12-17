"""Refresh the profile's Ongoing Work block from an explicitly selected public repo.

Run from any directory with Python 3.10+: python scripts/update_ongoing_work.py
Edit config/ongoing-work.json to switch projects. GITHUB_TOKEN is optional.
No automatic commits; review the README diff before committing.
"""
from datetime import datetime, timedelta, timezone
import json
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
    ]
    repo = config.get("repository")
    if repo:
        count, issues, last = metrics(repo)
        lines += [
            "| Current phase | Commits · 30 days¹ | Open issues² | Latest commit¹ |",
            "|---|---:|---:|---|",
            f"| {config['phase']} | {count} | {issues} | {last} |",
            "",
            f"[Repository](https://github.com/{repo}) · "
            f"[Development activity](https://github.com/{repo}/commits) · "
            f"[Open issues](https://github.com/{repo}/issues)",
            "",
            "<sub>¹ Default branch. ² Excludes pull requests. "
            "Counts are activity indicators, not measures of completion.</sub>",
        ]
    else:
        lines += [
            "| Current phase | V1 scope | Repository |",
            "|---|---|---|",
            f"| {config['phase']} | {config['scope']} | Not published yet |",
            "",
            "<sub>Repository activity will be displayed once a public repository is selected.</sub>",
        ]
    return "\n".join(lines + [END])


def main():
    config = json.loads((ROOT / "config/ongoing-work.json").read_text(encoding="utf-8"))
    readme = ROOT / "README.md"
    old = readme.read_text(encoding="utf-8")
    if old.count(START) != 1 or old.count(END) != 1 or old.index(START) >= old.index(END):
        raise ValueError("Missing or duplicate Ongoing Work markers")
    new = old[:old.index(START)] + render(config) + old[old.index(END) + len(END):]
    if new != old:
        readme.write_text(new, encoding="utf-8")
        print("Ongoing Work refreshed. Review the diff before committing.")
    else:
        print("Ongoing Work unchanged.")


if __name__ == "__main__":
    main()
