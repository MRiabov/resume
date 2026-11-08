#!/usr/bin/env python3
"""Generate list-of-projects.md from the author's GitHub pull requests.

The file is meant for agents (and humans) that need to know what Maksym
actually contributed at Nyle AI and RunAudit without querying GitHub every
time. The curated prose at the top of the document is hand-written and is
preserved across regenerations; everything between the generated markers is
rebuilt from the GitHub API.

Requirements:
    - gh CLI, authenticated with read access to the private company repos.
    - Python 3.10+ (uses only the standard library).

Usage:
    python3 scripts/generate_list_of_projects.py
    python3 scripts/generate_list_of_projects.py --author some-login
"""

from __future__ import annotations

import argparse
import html
import json
import subprocess
import sys
from dataclasses import dataclass
from datetime import datetime, timezone
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
DEFAULT_OUTPUT = REPO_ROOT / "list-of-projects.md"
BEGIN_MARKER = "<!-- BEGIN GENERATED: PR INVENTORY -->"
END_MARKER = "<!-- END GENERATED: PR INVENTORY -->"


@dataclass(frozen=True)
class Company:
    name: str
    role: str
    repos: tuple[str, ...]


COMPANIES: tuple[Company, ...] = (
    Company(
        name="Nyle AI",
        role="AI/ML Engineer, April 2026 - October 2026",
        repos=(
            "Nyle-ai/math.nyle.ai",
            "Nyle-ai/Nyle_Frontend",
            "Nyle-ai/utils.nyle.ai",
        ),
    ),
    Company(
        name="RunAudit",
        role="AI Engineer (Jan-Apr 2026) and Tech & Product Lead (Oct 2026 - ongoing)",
        repos=(
            "abartasec/runaudit",
            "abartasec/runaudit-backend",
            "abartasec/RunAudit_Frontend",
            "abartasec/data-handler",
            "abartasec/gap-analysis-engine",
            "abartasec/runaudit-preload",
            "abartasec/runaudit-infrastructure",
            "MRiabov/runaudit-specs",
            "MRiabov/runaudit-devtools",
        ),
    ),
)


@dataclass(frozen=True)
class PullRequest:
    number: int
    title: str
    url: str
    created: str
    state: str


def gh_json(endpoint: str) -> object:
    """Call the GitHub API through the gh CLI and fail loudly."""
    result = subprocess.run(
        ["gh", "api", endpoint],
        capture_output=True,
        text=True,
    )
    if result.returncode != 0:
        raise RuntimeError(f"gh api {endpoint} failed:\n{result.stderr.strip()}")
    return json.loads(result.stdout)


def fetch_repo_prs(repo: str, author: str) -> list[PullRequest]:
    """Fetch every PR authored by `author` in `repo`, all states."""
    prs: list[PullRequest] = []
    page = 1
    while True:
        batch = gh_json(f"repos/{repo}/pulls?state=all&per_page=100&page={page}")
        if not isinstance(batch, list):
            raise RuntimeError(f"Unexpected response for {repo}: {type(batch)}")
        if not batch:
            break
        for item in batch:
            if item["user"]["login"] != author:
                continue
            state = "merged" if item.get("merged_at") else item["state"]
            prs.append(
                PullRequest(
                    number=item["number"],
                    title=item["title"].replace("\n", " ").strip(),
                    url=item["html_url"],
                    created=item["created_at"][:10],
                    state=state,
                )
            )
        if len(batch) < 100:
            break
        page += 1
    prs.sort(key=lambda pr: (pr.created, pr.number))
    return prs


def md_escape(text: str) -> str:
    return html.escape(text, quote=False).replace("|", "\\|")


def state_breakdown(prs: list[PullRequest]) -> str:
    counts = {"merged": 0, "open": 0, "closed": 0}
    for pr in prs:
        counts[pr.state] += 1
    parts = [f"{counts[k]} {k}" for k in ("merged", "open", "closed") if counts[k]]
    return ", ".join(parts)


def repo_block(repo: str, prs: list[PullRequest]) -> list[str]:
    if not prs:
        return [f"**{repo}** — no PRs authored by this account.", ""]
    first, last = prs[0].created, prs[-1].created
    lines = [
        "<details>",
        f"<summary><b>{repo}</b> — {len(prs)} PRs ({state_breakdown(prs)}), {first} → {last}</summary>",
        "",
        "| PR | Created | State | Title |",
        "|---:|---|---|---|",
    ]
    for pr in prs:
        lines.append(
            f"| [#{pr.number}]({pr.url}) | {pr.created} | {pr.state} | {md_escape(pr.title)} |"
        )
    lines += ["", "</details>", ""]
    return lines


def render_generated(author: str) -> str:
    now = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC")
    out: list[str] = [
        BEGIN_MARKER,
        "",
        f"_Generated {now} from GitHub PRs authored by `{author}`. "
        "Regenerate with `python3 scripts/generate_list_of_projects.py`._",
        "",
        "## PR totals",
        "",
    ]

    fetched: dict[str, dict[str, list[PullRequest]]] = {}
    for company in COMPANIES:
        by_repo = {repo: fetch_repo_prs(repo, author) for repo in company.repos}
        fetched[company.name] = by_repo
        all_prs = [pr for prs in by_repo.values() for pr in prs]
        dates = sorted(pr.created for pr in all_prs)
        active_repos = [repo for repo, prs in by_repo.items() if prs]
        span = f"{dates[0]} → {dates[-1]}" if dates else "n/a"
        out.append(
            f"- **{company.name}** — {len(all_prs)} PRs across {len(active_repos)} repos "
            f"({state_breakdown(all_prs)}); activity {span}. {company.role}."
        )

    merged_total = sum(
        1
        for by_repo in fetched.values()
        for prs in by_repo.values()
        for pr in prs
        if pr.state == "merged"
    )
    total = sum(len(prs) for by_repo in fetched.values() for prs in by_repo.values())
    out += [
        "",
        f"**Total: {total} PRs, {merged_total} merged.** "
        "Only PRs are counted; direct pushes and commits without a PR are not listed.",
        "",
        "## PR index",
        "",
    ]

    for company, by_repo in fetched.items():
        company_prs = [pr for prs in by_repo.values() for pr in prs]
        out += [
            f"### {company}",
            "",
            f"{len(company_prs)} PRs. Repositories are listed in the order they are "
            "configured in the generator.",
            "",
        ]
        for repo, prs in by_repo.items():
            out += repo_block(repo, prs)

    out += [END_MARKER, ""]
    return "\n".join(out)


TEMPLATE = """# Project and contribution inventory

This file is the shared memory for agents working on Maksym's CV and
applications. It replaces ad-hoc GitHub lookups: read the summary below before
searching the company repositories, and open the generated PR index when you
need a specific contribution.

## How to use this file

- **Tailoring a CV or application?** Read the curated summaries first. They
  group hundreds of PRs into the handful of workstreams that are worth putting
  on a CV.
- **Need proof for a claim?** Find the workstream, then search the PR index for
  the repository and date range. PR titles are descriptive because they were
  written as change logs, not marketing copy.
- **Do not invent impact.** PR titles show what was built; the metric bullets
  in the CV (`$400K` reallocations, `$160K` projected profit, `3x` faster
  audits, `3-10x` segmentation speedup) come from the resume history and must
  be confirmed by Maksym before reuse.
- **Dates are PR timestamps, not employment dates.** RunAudit PR activity
  overlaps the Nyle AI period; the resume uses contract dates, which can differ
  from when code was pushed.

## Where to look first

_Hand-written overview goes here._

<!-- BEGIN GENERATED: PR INVENTORY -->
<!-- END GENERATED: PR INVENTORY -->
"""


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--author", default="MRiabov", help="GitHub login to filter PRs by")
    parser.add_argument("--output", type=Path, default=DEFAULT_OUTPUT, help="Markdown file to write")
    args = parser.parse_args()

    generated = render_generated(args.author)
    output: Path = args.output
    if output.exists():
        text = output.read_text()
        start = text.find(BEGIN_MARKER)
        end = text.find(END_MARKER)
        if start == -1 or end == -1:
            raise SystemExit(
                f"{output} exists but is missing the generated markers. "
                f"Add {BEGIN_MARKER} and {END_MARKER} around the generated section."
            )
        text = text[:start] + generated + text[end + len(END_MARKER) :]
    else:
        text = TEMPLATE.replace(
            f"{BEGIN_MARKER}\n{END_MARKER}",
            generated.rstrip("\n"),
        )
    output.write_text(text)
    print(f"Wrote {output} ({len(text.splitlines())} lines)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
