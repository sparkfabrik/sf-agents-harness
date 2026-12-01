---
name: herdr-pane-naming
description: "Name Herdr panes after the work being done and the agent's role, as `task · role` (for example `auth-142 login fix · implementer`), and give agents a matching name slug. Use this skill whenever you run inside a Herdr TUI pane (HERDR_ENV=1): at the start of any task once you know what it is, and again when the task or your role changes. Also use it every time you create a Herdr pane or start an agent in one (`herdr pane split`, `herdr agent start`, `herdr tab create`), and whenever the user asks to name, rename, label or relabel a pane, tab or agent, even when they just say 'rename this pane'. Does not apply outside Herdr."
---

# Herdr pane naming

The user runs many agents side by side in Herdr. The terminal title that an agent sets on its own is vague and says nothing about who coordinates whom. A pane label that states the work and the role lets the user scan the layout and find the right pane at a glance. Naming costs one command, so do it without asking.

## Check the runtime

```bash
test "${HERDR_ENV:-}" = 1 && test -n "${HERDR_PANE_ID:-}" \
  && herdr pane get "$HERDR_PANE_ID" >/dev/null 2>&1
```

If the check fails, you are not in a Herdr TUI pane: skip this skill without comment. In the Herdr desktop app (`hc`, `HC_TERMINAL_ID` set), terminals cannot be renamed. There, pass a good name at creation (`hc run --name <slug>`) and stop.

## Name format

Pane label: `<task> · <role>`

- **task**: 2 to 4 words naming the feature, analysis, issue or document. Add an issue number or a short project name when it tells panes apart (`auth-142 login fix`, `billing-api refresh`). Write it in the language of the work.
- **role**: one word from the list below, always in English, so roles line up and read the same across panes.
- Keep the whole label short, about 40 characters, so it fits narrow panes and the sidebar. No emoji.

| Role          | Short     | Use when the pane...                                     |
| ------------- | --------- | -------------------------------------------------------- |
| `coordinator` | `coord`   | splits work, starts and drives other agents              |
| `architect`   | `arch`    | designs, plans, writes specs or ADRs, does not implement |
| `implementer` | `impl`    | changes code or config for a defined task                |
| `reviewer`    | `review`  | reviews a diff, MR, issue or document, read-only         |
| `analyst`     | `analyst` | investigates, researches, audits, reports findings       |
| `tester`      | `test`    | writes or runs tests, verifies behavior                  |
| `writer`      | `writer`  | writes docs, issues, user-facing documents               |

Pick the role that matches what the pane does now, not the user's role. A single agent that plans and then builds starts as `architect` and becomes `implementer`. If no role fits, use one plain English word that does. For a pane that runs a process instead of an agent, use the process as the role: `billing-api · dev server`, `auth-142 · test watch`.

## Agent name

Agent name: `<task-slug>-<role-short>`, such as `auth-142-impl`. Coordinators address agents by this name (`herdr agent prompt auth-142-impl ...`), so keep it stable once set. Herdr requires `[a-z][a-z0-9_-]{0,31}` and a name unique among live agents.

When the name is taken, add the first free progressive number: `auth-142-impl-2`, then `-3`, and so on. Keep the base at 29 characters or fewer so the suffix still fits. `pane` is the pane being named, so its own current name does not count as a clash:

```bash
base=auth-142-impl name=$base n=2
while herdr agent list | jq -e --arg n "$name" --arg p "$pane" \
  'any(.result.agents[]; .name == $n and .pane_id != $p)' >/dev/null; do
  name="${base}-${n}"
  n=$((n + 1))
done
```

## Name your own pane

Do this once the task is clear, usually right after reading the first request and before the first substantial piece of work. Do not name the pane before you know the task: a generic label is no better than none.

```bash
pane=$HERDR_PANE_ID
current=$(herdr pane get "$pane" | jq -r '.result.pane.label // empty')
herdr pane rename "$pane" "auth-142 login fix · implementer"
herdr agent rename "$pane" "$name"   # from the clash check above
```

Read the current label first. If a coordinator already named your pane, keep its label and agent name: the coordinator may address you by that name. Change the label only when the task has clearly moved on, and keep the agent name.

Rename again when the task or role changes in a way the user would care about: a new issue, a switch from planning to implementing, a review turning into a fix. Do not rename on every turn or for small shifts inside the same task.

## Name the panes you create

Name a new pane right after Herdr returns its ID, before anything runs in it, so the user never sees an unnamed pane.

```bash
pane=$(herdr pane split --current --direction right --cwd "$PWD" --no-focus \
  | jq -r '.result.pane.pane_id')
herdr pane rename "$pane" "auth-142 login fix · reviewer"
herdr agent start "$name" --kind claude --pane "$pane"   # name from the clash check
```

`herdr agent start` takes the agent name as its first argument, so pass the slug there. Tell the new agent its label and role in its first prompt (for example: "Your pane is `auth-142 login fix · reviewer`; keep that name."). This stops it from renaming itself to something different.

For a new tab, pass `--label` to `herdr tab create`, or run `herdr tab rename <tab_id> <label>`. Name the tab after the shared task, without a role (`auth-142 login fix`).

## When the user asks for a name

If the user gives the name, use their text exactly as the label, even when it does not follow the format: it is their layout. Leave the agent name as it is unless they ask to change it too, because other agents may address it.

If the user asks to rename a pane without giving a name, build one with the format above.

If the user points at another pane ("rename the pane on the right", "name the reviewer pane"), their request is the permission to rename it. Find its ID with `herdr pane list --workspace "$HERDR_WORKSPACE_ID"` or `herdr pane neighbor`, and match it by its current label, terminal title or working directory before renaming.

## If a command fails

These commands were checked against herdr 0.9.5. Do not check the syntax before every rename: the commands are cheap and a failure shows itself. A usage error (exit status 2) or a JSON error about an unknown method or argument means the CLI changed. Then:

1. Run `herdr status`. A client and server on different versions after an update can also cause missing methods.
2. List the current subcommands by running the group alone: `herdr pane`, `herdr agent`, `herdr tab`. In 0.9.5, `--help` on a nested command prints only the global help.
3. Read the current usage with `herdr --skill`, or load the `herdr` skill if it is installed, and adapt the command.

Do not probe a mutating command by running it without arguments. Naming is cosmetic: if a couple of attempts do not fix it, skip it, tell the user once, and carry on with the task.

## Limits

Rename only your own pane and the panes you created, unless the user asks you to rename another one. Panes of the user and of other agents belong to them, even when their names look wrong.

## Examples

- Fix issue 142, where the login form rejects valid emails. Label: `auth-142 login fix · implementer`; agent: `auth-142-impl`.
- Accessibility audit of a website before a proposal. Label: `a11y audit · analyst`; agent: `a11y-audit-analyst`.
- A coordinator splits three helpers for a reporting script. Its own pane becomes `report refresh · coordinator` (`report-coord`); the helpers are `report parser · implementer` (`report-impl`), `report tests · tester` (`report-test`) and `report diff · reviewer` (`report-review`).
- Two implementers work on the same issue. Labels tell them apart by task: `auth-142 backend · implementer` and `auth-142 frontend · implementer`. Agent names get progressive numbers: `auth-142-impl` and `auth-142-impl-2`.
- A dev server runs in a new pane during implementation. Label: `billing-api · dev server`; no agent name, because no agent runs there.
- The user says "rename this pane to sandbox". Label: `sandbox`, exactly; the agent name stays the same.
