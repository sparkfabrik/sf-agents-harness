---
name: sf-sdlc
description: >
  SparkFabrik development lifecycle for issue work. Use when the user asks to
  work on, implement, plan or break down an issue, epic or feature ("work on
  #123", "implement this issue", "plan this feature", "split this into issues"),
  or before writing code for a task from an issue tracker. Sizes the work and
  picks the steps: plan on the issue, plan file with ADRs and an epic, or none.
---

# SparkFabrik development lifecycle

This skill picks the steps; other skills own how each is done. Load each before its step: `glab` or `gh` for issues, epics, MRs and comments; `sf-commit-convention` for branches and commits; `sf-writing-style` for any text a person reads; `adr-creator` for ADRs.

Work in the current session. Start no extra session or subagent the skill does not ask for: each one re-reads the code.

## 1. Read and size

Work starts from an issue; without one, ask whether to open it or treat the user's message as the issue. Read the issue, its comments, its epic and the project's ADRs (usually `doc/adr/`). Use the size label, or pick a size and say why:

- **Small:** fits one MR, no design choice.
- **Standard:** a feature that fits one MR.
- **Large:** more than one MR, a structural or hard-to-reverse change, or work spanning sessions.

**High risk** (authentication, credentials, client or personal data, payments, migrations, shared infrastructure) takes at least the standard path and the `risk::high` label.

## 2. Stop on open product rules

When the issue leaves a product rule open (what a user pays, how long something lasts, who may do what) and code and ADRs do not settle it, never decide it: ask the issue author (or the assignee) on the issue and stop. In plan mode, ask in the chat and post later. Technical choices are yours.

## 3. Plan by size

- **Small:** build with tests; plan mode if it helps.
- **Standard:** plan in plan mode, post the approved plan on the issue, build in this session.
- **Large:** commit the plan as `doc/plans/issue-<n>.md` (`plansDirectory: ./doc/plans`; plan-mode files there are drafts), or as an OpenSpec change without specs where the project uses OpenSpec. Record structural decisions as ADRs. Merge plan and ADRs in their own MR before code, referencing the issue without closing it. Then create one-MR child issues with acceptance examples under the existing epic, or a new one. One fresh-context plan review is worth it here.

The plan holds intent and decisions, not code: goal and non-goals, current state, options, decisions, breakdown, acceptance examples, verification, risks. Large plans add a progress section and a decision log so a new session can resume.

Asked only to plan or break down: stop at the plan (and proposed children); building, posting and creating issues need the user's go-ahead.

## 4. Build and close

- One branch and one MR per issue. Testable behaviour: failing tests from the acceptance examples first. Docs and other untestable changes: verify directly.
- Never delete, skip or weaken a test; list any changed test in the MR with the reason. Remove agent rules the change makes obsolete in the same MR.
- Aim for 100 to 400 changed lines; past 1,000, stop, propose the split as follow-up issues and re-size.
- The MR description states what you verified and the result, with a short redacted excerpt when useful.
- Large and `risk::high` work: one fresh-context review of the diff against acceptance examples and ADRs, correctness only, before a person approves.
- After merge, close the issue with a comment naming what shipped and tick it in the epic. If client validation follows, reference without closing and close after validation. A parent closes when its children meet its acceptance criteria.
