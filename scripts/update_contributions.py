#!/usr/bin/env python3
"""Refresh the bilingual public profile from GitHub Search, without private data."""
import argparse
import html
import json
import os
from pathlib import Path
import re
from urllib.parse import urlencode
from urllib.request import Request, urlopen

ROOT = Path(__file__).resolve().parents[1]
QUERY = "is:pr author:croquete1 -user:croquete1 is:public"
START = "<!-- contributions:start -->"
END = "<!-- contributions:end -->"
REPO = re.compile(r"[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+")
DATE = re.compile(r"\d{4}-\d{2}-\d{2}")


def request_page(query, page):
    token = os.environ.get("GITHUB_TOKEN")
    if not token:
        raise RuntimeError("GITHUB_TOKEN is required")
    params = urlencode(dict(q=query, per_page=100, page=page,
                            sort="created", order="asc"))
    req = Request("https://api.github.com/search/issues?" + params,
                  headers={"Authorization": "Bearer " + token,
                           "Accept": "application/vnd.github+json",
                           "X-GitHub-Api-Version": "2022-11-28",
                           "User-Agent": "croquete1-profile"})
    with urlopen(req, timeout=30) as response:
        return json.load(response)


def collect(state, fetch=request_page):
    results = []
    seen = set()
    expected = None
    for page in range(1, 11):
        payload = fetch(QUERY + (" is:merged" if state == "merged" else " is:open"), page)
        total = payload["total_count"]
        if payload["incomplete_results"] or type(total) is not int or not 0 <= total <= 1000:
            raise ValueError("Incomplete or oversized search")
        if expected is not None and total != expected:
            raise ValueError("Search changed during pagination")
        expected = total
        items = payload["items"]
        if len(items) != min(100, max(0, total - (page - 1) * 100)):
            raise ValueError("Unexpected page length")
        for item in items:
            repository = item["repository_url"].removeprefix("https://api.github.com/repos/")
            number = item["number"]
            date = (item["pull_request"]["merged_at"] if state == "merged"
                    else item["updated_at"])[:10]
            if (not REPO.fullmatch(repository) or repository.split("/")[0].lower() == "croquete1"
                    or item["user"]["login"].lower() != "croquete1"
                    or type(number) is not int or number < 1 or not DATE.fullmatch(date)):
                raise ValueError("Unexpected pull-request identity")
            key = repository.lower(), number
            if key in seen:
                raise ValueError("Duplicate pull request")
            seen.add(key)
            results.append(dict(repository=repository, number=number,
                                title=item["title"], date=date))
        if len(results) == total:
            return sorted(results, key=lambda x: (x["repository"], x["number"])) if not results else sorted(
                sorted(results, key=lambda x: (x["repository"], x["number"])),
                key=lambda x: x["date"], reverse=True)
    raise ValueError("Search exceeded page limit")


def counts(data):
    merged, opened = data["merged"], data["open"]
    keys = [(x["repository"].lower(), x["number"]) for x in merged + opened]
    if len(set(keys)) != len(keys):
        raise ValueError("Duplicate PR across states")
    return len(merged), len(opened), len({key[0] for key in keys})


def escape_title(title):
    title = html.escape(title, quote=False)
    return re.sub(r"([\\\x60*_\[\]|~])", r"\\\1", title).replace("\r", " ").replace("\n", " ")


def row(p):
    repo, num = p["repository"], p["number"]
    return f'| {p["date"]} | [{repo} #{num}](https://github.com/{repo}/pull/{num}) | {escape_title(p["title"])} |'


def history(data):
    m, o, n = counts(data)
    intro = ("# Public upstream contributions\n\n"
             "Generated from GitHub public pull-request search for \x60croquete1\x60. Repositories owned by the account are excluded. Open does not necessarily mean under review. Original PR titles are retained.\n\n"
             f"**{m} merged · {o} open · {n} distinct external repositories across these states**\n\n")
    return (intro + "## Merged\n\n| Merged on | Pull request | Original title |\n| :--- | :--- | :--- |\n"
            + "\n".join(map(row, data["merged"])) + "\n\n"
            + "## Open\n\n| Last updated | Pull request | Original title |\n| :--- | :--- | :--- |\n"
            + "\n".join(map(row, data["open"])) + "\n")


def update_summary(content, data, pt=False):
    if content.count(START) != 1 or content.count(END) != 1:
        raise ValueError("Expected exactly one summary block")
    before, remaining = content.split(START)
    _, after = remaining.split(END)
    m, o, n = counts(data)
    if pt:
        message = f"**{m} PRs integrados · {o} PRs abertos · {n} repositórios externos**\n\n[Histórico público de contribuições](./docs/contributions.md)"
    else:
        message = f"**{m} merged PRs · {o} open PRs · {n} external repositories**\n\n[Public contribution history](./docs/contributions.md)"
    return before + START + "\n" + message + "\n" + END + after


def render(data, root=ROOT):
    counts(data)
    return {
        "data/contributions.json": json.dumps(data, ensure_ascii=False, indent=2) + "\n",
        "docs/contributions.md": history(data),
        "README.md": update_summary((root / "README.md").read_text(encoding="utf-8"), data),
        "README.pt.md": update_summary((root / "README.pt.md").read_text(encoding="utf-8"), data, True),
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="Validate generated files offline")
    args = parser.parse_args()
    if args.check:
        data = json.loads((ROOT / "data/contributions.json").read_text(encoding="utf-8"))
    else:
        data = {state: collect(state) for state in ("merged", "open")}
    generated = render(data)
    for name, content in generated.items():
        path = ROOT / name
        if args.check:
            if path.read_text(encoding="utf-8") != content:
                raise SystemExit(f"Generated content differs: {name}")
        elif not path.exists() or path.read_text(encoding="utf-8") != content:
            path.write_text(content, encoding="utf-8")


if __name__ == "__main__":
    main()
