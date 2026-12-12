---
name: sf-sdlc
description: >
  SparkFabrik conventions for issue work: where plans and ADRs go, which skills
  own issues, commits and text, and how work is linked and closed. Use when
  working on, planning or breaking down an issue, epic or feature ("work on
  #123", "plan this feature", "split this into issues").
---

# SparkFabrik conventions for issue work

How you plan and build is your call; these are the conventions the result must follow. The full lifecycle is on the playbook's Development lifecycle page.

- **Start from the issue.** Read it, its comments, its epic and the project's ADRs. Without an issue, ask whether to open one.
- **Product rules belong to the issue author.** When the issue leaves one open (what a user pays, how long something lasts, who may do what) and code and ADRs do not settle it, ask on the issue and stop.
- **Plans.** A plan for work that spans MRs or sessions goes in `doc/plans/issue-<n>.md`, committed with its ADRs before the code (`plansDirectory: ./doc/plans` keeps plan-mode drafts there). Any other plan goes as a comment on the issue.
- **ADRs** go in the project's ADR folder (usually `doc/adr/`), written with `adr-creator`, for technical decisions only.
- **Skills that own each step:** `glab` or `gh` for issues, epics and MRs; `sf-commit-convention` for branches and commits; `sf-writing-style` for any text a person reads.
- **Epics and child issues** follow the epic rules of `glab` (on GitLab, the epic issue first, then children linked to it) or the parent-issue rules of `gh` (children created with `--parent`).
- **One MR per issue.** Its description says what you verified and the result. Never weaken a test to pass.
- **Close the issue** with a comment naming what shipped, unless client validation follows the merge.
