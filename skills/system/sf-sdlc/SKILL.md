---
name: sf-sdlc
description: >
  SparkFabrik development lifecycle for issue work. Use when the user asks to
  work on, implement, plan or break down an issue, epic or feature ("work on
  #123", "implement this issue", "plan this feature", "split this into issues"),
  or before writing code for a task that comes from an issue tracker. Sizes the
  work and picks the steps: small work is done directly, standard work gets a
  plan on the issue, large work gets a plan in the repository, ADRs and an epic.
---

# SparkFabrik development lifecycle

This skill decides the steps; these skills own how each step is done. Load each one before its step:

- **Issues, epics, MRs, comments:** `glab` on GitLab, `gh` on GitHub (templates, attribution, references, assignment).
- **Branches and commits:** `sf-commit-convention` (branch names, commit format, issue reference, `Assisted-by`).
- **Any text a person reads** (issue comments, plans, MR descriptions, ADRs): `sf-writing-style`.
- **ADRs:** `adr-creator`.

Work in the current session. Never start extra sessions or subagents for steps this skill does not ask for: every session re-reads the code and the cost adds up.

## 1. Read and size the issue

Work starts from an issue. When the user gives none, ask whether to open one (with `glab` or `gh`) or to treat their message as the issue. Read the issue, its comments, the linked epic and the project's ADRs (usually `doc/adr/`; use whatever decision folder the project has). Use the size label when the issue has one; otherwise pick one and say why:

- **Small:** a fix or change that fits one MR and needs no design choice.
- **Standard:** a feature that fits one MR.
- **Large:** more than one MR, a structural or hard-to-reverse change, or work that spans sessions.

The work is **high risk** when it touches authentication or authorization, credentials or secrets, client or personal data, payments, database migrations, or anything applied to shared infrastructure. High risk takes at least the standard path and the `risk::high` label.

## 2. Stop on open product questions

When the issue leaves a product rule open (what a user pays, how long something lasts, who may do what) and the code and ADRs do not settle it, do not decide it. Post the question on the issue, tagging its author (or its assignee when the author is unknown), and stop. In plan mode, raise it in the chat and pause; post it once you can write to the tracker. Technical choices are yours to make.

## 3. Follow the path for the size

- **Small:** implement with tests in this session; plan mode only if it helps.
- **Standard:** work out the approach in plan mode, then post the approved plan as a comment on the issue and build it in this session.
- **Large:** write the plan to `doc/plans/issue-<n>.md` (the project sets `plansDirectory` to `./doc/plans`; plan-mode files there are drafts until this file is committed). A project that already uses OpenSpec may hold the plan as an OpenSpec change without specs instead, deleted when the work closes. Record each structural decision as an ADR with the `adr-creator` skill. Open the ADRs and the plan in their own MR, merged before code; it references the issue without closing it. Then create the child issues with the `glab` or `gh` skill, each sized for one MR with acceptance examples, under the existing epic when there is one, otherwise under a new one. One fresh-context review of the plan is worth its cost here.

When the user asked only for a plan or a breakdown, stop once the plan (and, for large work, the proposed epic and children) is written: building, posting and creating issues need the user's go-ahead.

The plan states intent and decisions, not code: goal and non-goals, current state, options, decisions, breakdown, acceptance examples, verification, risks. Large plans add a progress section and a decision log, updated as the work goes, so a new session can resume.

## 4. Build and hand over

- Agent rules the change makes obsolete (in `AGENTS.md` or similar) are removed in the same MR.
- One branch and one MR per issue, named and committed per `sf-commit-convention`. For behaviour that can be tested, write failing tests from the acceptance examples first; for documentation or other non-testable changes, verify the result directly.
- Do not delete, skip or weaken an existing test; list any test you must change in the MR with the reason.
- Keep the MR near 100 to 400 changed lines; when it grows past 1,000, stop, propose the split as follow-up issues and re-size the work.
- The MR description, written with `sf-writing-style`, carries the evidence: what you verified and its result, with a short redacted excerpt of output when it helps.
- For large and `risk::high` work, one fresh-context review of the MR diff against the acceptance examples and accepted ADRs, correctness only, one pass, before a person approves.
- After merge, close the issue with a comment that names what shipped, and tick its line in the epic's task list. When client validation follows the merge, reference the issue without closing it and close it after validation. A parent issue closes only when its children meet its acceptance criteria.
