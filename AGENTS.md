# Repository Instructions

This is a small repository. Make changes directly in the primary checkout on `main`.

Do not create or use Git worktrees for work in this repository.

Before tailoring a resume or writing application copy, read `list-of-projects.md`.
It summarises the work behind the Nyle AI and RunAudit roles and indexes every
pull request, so you do not need to query GitHub. Regenerate the PR index with
`python3 scripts/generate_list_of_projects.py` (requires the authenticated `gh` CLI).

For any PhD shortlisting, supervisor outreach, or application work, read
`PhD/knowledge-base.md` for Maksym's current preferences.

## Resume bullets: STAR

Write every experience and project bullet with the STAR method: Situation or
Task, Action, Result. On a CV the result is the point, so make it unmissable
and keep only the context needed to understand it.

- One bullet = one contribution. Say what changed for the business, the
  customer or the science, not how the code was organised.
- Quantify where possible: money, time saved, users, accuracy, scale, risk
  removed. With no number, name the decision or workflow that changed.
- Write for a CTO or hiring manager, not for the engineer who built it. Drop
  caching, transformation steps, test coverage, schema plumbing and internal
  abstractions unless the technology itself is the differentiator.
- Keep the stack in Skills unless naming it proves scale or relevance.
- Never invent the situation or the result. If the constraint is unknown,
  leave it out and keep action + result. Mark approximate or colleague-reported
  numbers ("about", "~") and record the provenance in `list-of-projects.md`.
- Prefer one page. Two pages only when the role and experience justify it.

Bad: "Designed reproducible pipelines including caching and SQL coverage tests."

Good: "Built the analytics behind weekly profit recommendations that showed
sellers where to cut wasted ad spend and adjust pricing."
