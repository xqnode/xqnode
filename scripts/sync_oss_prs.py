#!/usr/bin/env python3
"""Sync merged external public GitHub PRs into OSS-PRS.md via GitHub GraphQL API.

Zero external dependencies (Python 3.10+ stdlib only).
Uses GITHUB_TOKEN in GitHub Actions, or falls back to `gh auth token` locally.
"""

from __future__ import annotations

import html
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
DEFAULT_MAX_REPOS = 15
DEFAULT_MAX_PRS_PER_REPO = 4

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


def normalize_title(text: str) -> str:
    return re.sub(r"\s+", " ", text).strip()


def escape_link_title(text: str) -> str:
    cleaned = normalize_title(text)
    escaped = html.escape(cleaned, quote=True)
    return escaped.replace("|", "&#124;").replace("\\", "&#92;")


def escape_md_inline(text: str) -> str:
    cleaned = normalize_title(text)
    return html.escape(cleaned, quote=False)


def nowrap_hyphens(text: str) -> str:
    return text.replace("-", "&#8209;")


def group_prs_by_repo(prs: list[dict[str, Any]]) -> list[dict[str, Any]]:
    grouped: dict[str, dict[str, Any]] = {}
    for pr in prs:
        repo = pr["repo"]
        if repo not in grouped:
            grouped[repo] = {
                "repo": repo,
                "repo_url": pr["repo_url"],
                "stars": pr["stars"],
                "prs": [],
            }
        else:
            grouped[repo]["stars"] = max(grouped[repo]["stars"], pr["stars"])
        grouped[repo]["prs"].append(pr)

    groups = list(grouped.values())
    for group in groups:
        group["prs"].sort(key=lambda p: (p["merged_at"], p["number"]), reverse=True)
        group["latest_merged_at"] = group["prs"][0]["merged_at"] if group["prs"] else ""

    groups.sort(key=lambda g: g["repo"].lower())
    groups.sort(key=lambda g: (g["stars"], len(g["prs"]), g["latest_merged_at"]), reverse=True)
    return groups


def format_pr_badge_link(pr: dict[str, Any]) -> str:
    title = escape_link_title(pr["title"])
    if title:
        return f'[#{pr["number"]}]({pr["url"]} "{title}")'
    return f"[#{pr['number']}]({pr['url']})"


def render_repo_prs(repo_prs: list[dict[str, Any]], max_prs_per_repo: int) -> str:
    visible_prs = repo_prs[:max_prs_per_repo] if max_prs_per_repo > 0 else repo_prs
    cell = " · ".join(format_pr_badge_link(pr) for pr in visible_prs)
    if max_prs_per_repo > 0 and len(repo_prs) > max_prs_per_repo:
        cell += f" 等 {len(repo_prs)} 个"
    return cell


def render_section(
    prs: list[dict[str, Any]],
    max_repos: int = DEFAULT_MAX_REPOS,
    max_prs_per_repo: int = DEFAULT_MAX_PRS_PER_REPO,
) -> str:
    if not prs:
        return "_暂无已合入的外部公开 PR。_"

    ordered_prs = sorted(prs, key=lambda p: (p["merged_at"], p["stars"], p["number"]), reverse=True)
    groups = group_prs_by_repo(ordered_prs)
    total_repos = len(groups)
    total_prs = len(ordered_prs)
    visible_groups = groups[:max_repos] if max_repos > 0 else groups
    truncated_repos = len(visible_groups) < total_repos

    if truncated_repos:
        intro = f"已向 **{total_repos}** 个外部开源项目合入 **{total_prs}** 个 PR（下表展示 Star 前 {len(visible_groups)} 项目）："
        summary = f"查看全部 {total_repos} 个项目 / {total_prs} 条 PR 完整明细"
    else:
        intro = f"已向 **{total_repos}** 个外部开源项目合入 **{total_prs}** 个 PR："
        summary = f"查看全部 {total_prs} 条 PR 完整明细"

    lines = [
        intro,
        "",
        "| 开源项目 | Star | 已合入 PR |",
        "| :--- | ---: | :--- |",
    ]
    for group in visible_groups:
        repo_link = f"[{nowrap_hyphens(group['repo'])}]({group['repo_url']})"
        pr_cell = render_repo_prs(group["prs"], max_prs_per_repo=max_prs_per_repo)
        lines.append(f"| {repo_link} | {format_stars(group['stars'])} | {pr_cell} |")

    lines.extend(
        [
            "",
            "<details>",
            f"<summary>{summary}</summary>",
            "",
        ]
    )
    for pr in ordered_prs:
        date_prefix = f"`{pr['merged_at']}` " if pr["merged_at"] else ""
        repo_link = f"**[{pr['repo']}]({pr['repo_url']})**"
        pr_link = f"[#{pr['number']}]({pr['url']})"
        title_text = escape_md_inline(pr["title"])
        suffix = f" — {title_text}" if title_text else ""
        lines.append(f"- {date_prefix}{repo_link} {pr_link}{suffix}")

    lines.extend(["", "</details>"])
    return "\n".join(lines)


def update_readme(readme_path: Path, rendered: str) -> bool:
    original = readme_path.read_text(encoding="utf-8")
    pattern = re.compile(
        rf"({re.escape(START_MARKER)}).*?({re.escape(END_MARKER)})",
        flags=re.DOTALL,
    )
    if not pattern.search(original):
        raise RuntimeError(f"Markers {START_MARKER} ... {END_MARKER} not found in {readme_path}")
    updated = pattern.sub(
        lambda match: f"{match.group(1)}\n{rendered}\n{match.group(2)}",
        original,
        count=1,
    )
    if updated == original:
        return False
    readme_path.write_text(updated, encoding="utf-8", newline="\n")
    return True


def main() -> int:
    username = os.environ.get("GITHUB_USERNAME", "xqnode").strip()
    min_stars = int(os.environ.get("MIN_STARS", "0"))
    max_repos = int(os.environ.get("MAX_REPOS", str(DEFAULT_MAX_REPOS)))
    max_prs_per_repo = int(os.environ.get("MAX_PRS_PER_REPO", str(DEFAULT_MAX_PRS_PER_REPO)))
    readme_path = Path(os.environ.get("README_PATH", "OSS-PRS.md"))

    token = get_token()
    prs = fetch_merged_external_prs(username=username, token=token, min_stars=min_stars)
    rendered = render_section(prs, max_repos=max_repos, max_prs_per_repo=max_prs_per_repo)
    changed = update_readme(readme_path, rendered)
    print(f"Synced {len(prs)} merged external PRs for @{username} (changed={changed}).")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
