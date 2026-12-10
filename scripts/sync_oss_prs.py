#!/usr/bin/env python3
"""Sync merged external public GitHub PRs into README.md via GitHub GraphQL API.

Zero external dependencies (Python 3.10+ stdlib only).
Uses GITHUB_TOKEN in GitHub Actions, or falls back to `gh auth token` locally.
"""

from __future__ import annotations

import json
import os
import re
import subprocess
import sys
import urllib.error
import urllib.request
from pathlib import Path
from typing import Any

GRAPHQL_URL = "https://api.github.com/graphql"
START_MARKER = "<!-- OSS-PRS:START -->"
END_MARKER = "<!-- OSS-PRS:END -->"

SEARCH_QUERY = """
query SearchMergedExternalPRs($q: String!, $after: String) {
  search(query: $q, type: ISSUE, first: 100, after: $after) {
    pageInfo {
      hasNextPage
      endCursor
    }
    nodes {
      ... on PullRequest {
        number
        title
        url
        mergedAt
        repository {
          nameWithOwner
          url
          stargazerCount
          isPrivate
        }
      }
    }
  }
}
"""


def get_token() -> str:
    token = os.environ.get("GITHUB_TOKEN") or os.environ.get("GH_TOKEN")
    if token:
        return token.strip()
    try:
        out = subprocess.check_output(["gh", "auth", "token"], text=True, stderr=subprocess.DEVNULL)
        if out.strip():
            return out.strip()
    except (FileNotFoundError, subprocess.CalledProcessError):
        pass
    raise RuntimeError("Missing GITHUB_TOKEN / GH_TOKEN and `gh auth token` is unavailable.")


def graphql_request(token: str, query: str, variables: dict[str, Any]) -> dict[str, Any]:
    payload = json.dumps({"query": query, "variables": variables}).encode("utf-8")
    req = urllib.request.Request(
        GRAPHQL_URL,
        data=payload,
        headers={
            "Authorization": f"Bearer {token}",
            "Content-Type": "application/json",
            "User-Agent": "xqnode-profile-sync",
        },
        method="POST",
    )
    try:
        with urllib.request.urlopen(req, timeout=30) as resp:
            data = json.loads(resp.read().decode("utf-8"))
    except urllib.error.HTTPError as exc:
        body = exc.read().decode("utf-8", errors="replace")
        raise RuntimeError(f"GitHub GraphQL HTTP {exc.code}: {body[:400]}") from exc
    if data.get("errors"):
        raise RuntimeError(f"GitHub GraphQL errors: {data['errors']}")
    return data["data"]


def fetch_merged_external_prs(username: str, token: str, min_stars: int = 0) -> list[dict[str, Any]]:
    search_str = f"author:{username} is:pr is:merged -user:{username} is:public"
    prs: list[dict[str, Any]] = []
    seen_urls: set[str] = set()
    after: str | None = None

    while True:
        data = graphql_request(token, SEARCH_QUERY, {"q": search_str, "after": after})
        search = data["search"]
        for node in search.get("nodes") or []:
            if not node or not node.get("url"):
                continue
            repo = node.get("repository") or {}
            if repo.get("isPrivate"):
                continue
            stars = int(repo.get("stargazerCount") or 0)
            if stars < min_stars:
                continue
            url = node["url"]
            if url in seen_urls:
                continue
            seen_urls.add(url)
            prs.append(
                {
                    "repo": repo.get("nameWithOwner") or "",
                    "repo_url": repo.get("url") or "",
                    "stars": stars,
                    "number": int(node["number"]),
                    "title": (node.get("title") or "").strip(),
                    "url": url,
                    "merged_at": (node.get("mergedAt") or "")[:10],
                }
            )
        page_info = search.get("pageInfo") or {}
        if not page_info.get("hasNextPage") or not page_info.get("endCursor"):
            break
        after = page_info["endCursor"]

    prs.sort(key=lambda p: (p["merged_at"], p["stars"], p["number"]), reverse=True)
    return prs


def format_stars(stars: int) -> str:
    if stars >= 1000:
        return f"★{stars / 1000:.1f}k"
    return f"★{stars}"


def escape_md_cell(text: str, max_len: int = 68) -> str:
    cleaned = re.sub(r"\s+", " ", text).strip()
    cleaned = cleaned.replace("|", "\\|")
    if len(cleaned) > max_len:
        cleaned = cleaned[: max_len - 1].rstrip() + "…"
    return cleaned


def nowrap_hyphens(text: str) -> str:
    return text.replace("-", "&#8209;")


def render_section(prs: list[dict[str, Any]]) -> str:
    if not prs:
        return "_暂无已合入的外部公开 PR。_"

    open_attr = " open" if len(prs) <= 10 else ""
    lines = [
        f"<details{open_attr}>",
        "<summary><strong>全部已合入外部开源 PR</strong></summary>",
        "",
        "| 仓库 | Star | PR | 合入日期 |",
        "| :--- | ---: | :--- | :---: |",
    ]
    for pr in prs:
        repo_link = f"[{nowrap_hyphens(pr['repo'])}]({pr['repo_url']})"
        pr_link = f"[#{pr['number']}]({pr['url']}) {escape_md_cell(pr['title'])}"
        merged_date = nowrap_hyphens(pr["merged_at"])
        lines.append(f"| {repo_link} | {format_stars(pr['stars'])} | {pr_link} | {merged_date} |")
    lines.append("")
    lines.append("</details>")
    return "\n".join(lines)


def update_readme(readme_path: Path, rendered: str) -> bool:
    original = readme_path.read_text(encoding="utf-8")
    pattern = re.compile(
        rf"({re.escape(START_MARKER)}).*?({re.escape(END_MARKER)})",
        flags=re.DOTALL,
    )
    if not pattern.search(original):
        raise RuntimeError(f"Markers {START_MARKER} ... {END_MARKER} not found in {readme_path}")
    updated = pattern.sub(rf"\1\n{rendered}\n\2", original, count=1)
    if updated == original:
        return False
    readme_path.write_text(updated, encoding="utf-8", newline="\n")
    return True


def main() -> int:
    username = os.environ.get("GITHUB_USERNAME", "xqnode").strip()
    min_stars = int(os.environ.get("MIN_STARS", "0"))
    readme_path = Path(os.environ.get("README_PATH", "README.md"))

    token = get_token()
    prs = fetch_merged_external_prs(username=username, token=token, min_stars=min_stars)
    rendered = render_section(prs)
    changed = update_readme(readme_path, rendered)
    print(f"Synced {len(prs)} merged external PRs for @{username} (changed={changed}).")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
