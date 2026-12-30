---
name: glab
description: 'MUST be loaded before any GitLab-related action, including `glab auth status`, any other `glab` command, or composing and sending GitLab issue or merge request content. If repository inspection reveals a GitLab remote, load this skill before the next GitLab action. Trigger on the words "GitLab" or "glab", GitLab URLs or remotes, issues, merge requests, MRs, !N references, pipelines, releases, and repository files. This skill carries mandatory, non-derivable policy: issue template discovery before creation, AI attribution on every write, fully-qualified references, self-hosted host targeting, safe mutation rules, and CLI/API traps. Use `glab`, not `gh`, WebFetch, or curl. Do not invoke for GitHub tasks.'
---

# glab CLI Skill

Use the `glab` CLI for ALL GitLab-related tasks including working with issues, merge requests, CI/CD pipelines, and releases. If given a GitLab URL, use `glab` to get the information needed.

## Write short, plain text

Apply these rules whenever you draft or send a title, description, comment, review, changelog, or release note, including through the API. They apply even when `sf-writing-style` has not been loaded.

- **Content.** PR/MR descriptions lead with what changes, understandable without the task conversation, and why when the issue, a linked discussion or the user confirms it. Your own reading of the diff never confirms a reason; without confirmation, state only the change. When part of the change needs a careful look, add one specific sentence on where to look first. Issues open with the problem in one sentence, its key phrase bold. Add where it happens, what it affects and the consequence only when the facts supply them, each in its own short paragraph or list. End with the wanted result. A small issue stays two sentences. Follow the project's template when it has one. Comments answer the point. Changelog entries state one change each.
- **Length.** Let the change determine the layout; a small fix can fit in one sentence. Default maximum: 80 words for an uncomplicated PR/MR description, 120 for an issue, 60 for a comment, and one sentence per changelog entry. These are team defaults, not targets or public standards. Preserve essential information even when it needs more words. Complex descriptions may expand to cover major scope, required actions, and useful validation. Attribution and reference lines do not count.
- **Leave out.** No implementation details, even in a single sentence: file paths, internal function names, internal variables, source lines, test counts, diagnoses, or proposed fixes. Omit workarounds, investigation history, rejected approaches, and repeated summaries. Keep public interface names, commands, configuration keys, and identifiers only when they help a reviewer understand the contract or a required user action. Do not move omitted detail into unsolicited comments.
- **Select facts.** Investigation notes and the diff are input, not a checklist to summarize. For an issue, keep the symptom and wanted result. For a PR/MR, keep the changed behavior, its confirmed reason, essential context, where to look first, and required action. For a comment, answer only the question.
- **Evidence.** Use only supplied facts or results you observed. Omit unknowns. An error does not establish side effects, data loss, partial success, or affected environments. Do not invent causes, sample values, test cases, or reproduction results.
- **Plain English.** Use familiar words and concrete verbs. Keep necessary technical names exact. No invented jargon or padding. Use complete sentences in prose; parallel bullet items may be short phrases.
- **Layout.** Open with the main change. Bold a short key phrase, not a whole sentence. Write one idea per paragraph, at most three sentences, blank lines between. Move three or more parallel phrases or clauses packed into one sentence, such as places or steps, into a list introduced by a sentence ending in a colon; each list gets its own. Keep short names inline ("Chrome, Firefox and Safari") and one- or two-sentence texts as prose. A list changes the layout only: every command, flag, value and identifier stays verbatim. Use headings only to separate useful sections, not generic labels like "MR description". One uncomplicated behavior change needs no list. No empty sections, mandatory headings, bullet counts, or minimum length. State each fact once; do not restate the fix as its opposite in the old behavior unless the comparison is needed.
- **Emphasis and identifiers.** Readers scan issues and comments as much as descriptions. Bold the two to five words a scanning reader must not miss, such as the problem, the wanted result, a required action, or a deadline, and leave the rest of the sentence plain. A label such as `**Wanted:**` also works. Show every identifier you keep as code, such as hostnames and domains, ports, branch names, versions, labels, and cloud resource names, but keep links, issue and PR/MR references, and mentions bare so they still link. Formatting never justifies keeping an identifier the reader does not need.
- **Supporting evidence.** Add a preview only when it shows a reviewer the result faster than the diff; most changes need none. Prefer text, such as real command output or a rendered or generated result, and add a screenshot only when layout or rendering is the point and text cannot show it. Use only supplied material or output captured from the changed code, label before/after only when both exist, and remove secrets and personal or customer data first. When a PR/MR adds a command-line command, subcommand, or task-runner target, or a flag that changes what a command prints, add a short `### Example` section with the invocation and its real captured output in a `console` block. Include a short, verified validation result when it helps assess the change. Do not dump commands, logs, or test counts, or invent screenshots or results.
- **Exceptions.** Include essential breaking changes and required user actions. Expand only for these essentials, essential context, the confirmed reason, where to look first, necessary validation, a short preview, explicitly requested detail, or required template fields, using the fewest words needed. A direct question about how or why deserves a direct answer.

Before posting, read the actual outgoing text. Cut every sentence that does not state the change, its confirmed reason, problem, answer, essential context, where to look first, required action, or useful verified evidence. Remove code locations and test inventories unless explicitly requested. Check each factual claim against the final diff and current evidence; remove stale claims when scope changes. Describe this diff; omit already-merged changes and workflow history unless explicitly requested. Can a reader outside the conversation identify what changes, any required action, and what was actually verified? Then check the length and remove repetition. Reading the diff is required; narrating it is not. Rewrite commit-generated descriptions before posting. Return the description itself, without code fences, block quotes, or commentary about omitted details unless requested.

Example of a small fix: "Rejects empty passwords with a validation message instead of returning a 500 error."

Example of a feature with several visible parts (copy the layout, not these facts):

> Adds **export controls**:
>
> - Date-range selection.
> - CSV download.

The lead sentence names the feature; the bullets name its parts. The description remains short without becoming a bare paragraph.

Load `sf-writing-style` for additional writing guidance. Before drafting or publishing an MR description, read and apply the PR/MR description reference required by that skill. The rules above still apply when `sf-writing-style` is unavailable.

## Before you start

1. **Detect GitLab URLs**: If the user provided a URL containing "gitlab" in the hostname, this is a GitLab resource. Do NOT use WebFetch, curl, or browser-based tools -- GitLab instances require authentication that only `glab` can provide. Extract the hostname and project path from the URL and proceed with `glab` commands. This applies to **all** GitLab URL types, including file URLs (`/-/raw/`, `/-/blob/`, `/-/tree/`) -- see the "Repository files" section for how to fetch file contents via `glab api`.
2. **Confirm it's a GitLab project**: check `git remote -v` for "gitlab" in the URL. If so, use `glab` (not `gh`).
3. **Verify authentication**: run `glab auth status`. In Codex, inspect the entry for the relevant hostname; another configured host can make the command fail. If the result is unclear, check only the target host with `glab api --hostname <hostname> user >/dev/null`. Follow [Handling auth errors](#handling-auth-errors) before deciding that the user needs to log in. In other agents, if not authenticated for the relevant hostname, stop and ask the user.

## CLI-first principle

**Always prefer glab subcommands** (`glab issue list`, `glab mr list`, `glab ci status`, etc.) over raw `glab api` calls. The CLI subcommands provide better output formatting, pagination, and are less error-prone. Use `glab api` **only** when no subcommand covers the operation (see the `glab api` section below).

## Targeting a project

Before running any `glab` command, determine the project context:

1. **User provided a GitLab URL** (e.g., `https://gitlab.example.com/team/project/-/issues/42` or `https://gitlab.example.com/team/project/-/boards/1`):
   Extract the **hostname** and **group/project path** from the URL, then use `GITLAB_HOST` + `-R`:

   ```bash
   # URL: https://gitlab.example.com/team/project/-/boards/123
   # Extracted hostname: gitlab.example.com
   # Extracted path: team/project
   GITLAB_HOST=gitlab.example.com glab issue list -R team/project --milestone "Sprint 1" --all
   GITLAB_HOST=gitlab.example.com glab milestone list --project team/project --state active
   ```

2. **Inside a git repo with a GitLab remote**: no `-R` or `GITLAB_HOST` needed, `glab` detects the project and hostname from the remote automatically.

3. **No URL provided and not inside a git repo**: **ask the user** for the full GitLab project URL before proceeding. Do not guess or assume a project.

### Self-hosted instances: always use `GITLAB_HOST`

For **self-hosted GitLab instances** (anything other than `gitlab.com`), always set the `GITLAB_HOST` environment variable. This is the only reliable method that works across **all** subcommands.

**Do NOT** rely on `-R <hostname>/<group>/<project>` alone -- some subcommands (e.g., `glab milestone list`) ignore the hostname in the `-R` flag and default to `gitlab.com`. Using `GITLAB_HOST` avoids this inconsistency.

**Do NOT** use `--hostname` -- it is not a valid flag on most subcommands (it only works on `glab auth` and `glab api`).

```bash
# CORRECT -- works for ALL subcommands on self-hosted instances:
GITLAB_HOST=gitlab.example.com glab issue list -R team/project --all
GITLAB_HOST=gitlab.example.com glab milestone list --project team/project --state active
GITLAB_HOST=gitlab.example.com glab mr list -R team/project

# WRONG -- may silently hit gitlab.com instead of your self-hosted instance:
glab milestone list -R gitlab.example.com/team/project --project team/project
```

### Targeting a host different from the repo's git remote

Inside a git repo, the remote's host can **override `GITLAB_HOST`**, so a `glab api` call meant for another host can silently hit the remote's host and return `404 Project Not Found`. Pass `--hostname <host>` to `glab api` instead. Read [references/hosts-and-login.md](references/hosts-and-login.md) for examples and how to confirm which host answered.

## Handling auth errors

In Codex, an auth check that fails inside its sandbox does not establish that the user's login is invalid. Classify the failure for the relevant GitLab hostname. In other agents, stop on auth errors and offer the login options below.

1. **Check for sandbox or connectivity errors.** Examples include `could not read the token`, denied access to the operating system keyring or `/run/user/.../bus`, `operation not permitted`, connection failures, DNS or proxy failures, and timeouts. A nonzero `glab auth status` exit code can also come from a different configured host. If the cause is unclear, use the read-only target-host check above without printing credentials.
2. **Retry with the access the CLI needs.** If the Codex sandbox may have blocked the keyring or network, request Codex sandbox escalation for that read-only check. The execution tool's normal approval policy still applies. If the check succeeds, the user is authenticated for that host. Run each subsequent `glab` command in the normal sandbox first; request separate escalation only if that command needs it. A successful auth check does not authorize later writes. During auth diagnosis, do not extract tokens, print them, pass them in command arguments, or change credential storage.
3. **Report access limits accurately.** If Codex sandbox escalation is unavailable or denied, explain that Codex could not reach the keyring or API. Do not call the user logged out or recommend another login based on that result. Do not switch to WebFetch, curl, or `gh`.
4. **Handle confirmed failures.** If a check with working keyring and network access returns `401` or reports an invalid credential for the target host, stop and offer the login options below. A `403` may mean insufficient permission for the requested operation; report that permission problem rather than requesting a new login.

When authentication is confirmed to be invalid, offer the login options in [references/hosts-and-login.md](references/hosts-and-login.md): OAuth with `glab auth login --hostname <hostname>`, a personal access token, or skipping the operation. **Never pass `--insecure-storage`**: it stores the token in plaintext config.

## Core terminology

| GitHub       | GitLab                                                       | CLI            |
| ------------ | ------------------------------------------------------------ | -------------- |
| Pull Request | **Merge Request**                                            | `glab mr`      |
| Gist         | **Snippet**                                                  | `glab snippet` |
| Actions      | **CI/CD**                                                    | `glab ci`      |
| `OWNER/REPO` | `GROUP/PROJECT` (supports nesting: `GROUP/SUBGROUP/PROJECT`) | --             |
| PR `#15`     | MR `!15`                                                     | --             |

Issues use `#`, merge requests use `!`. When writing content (descriptions, comments, notes), always use fully-qualified references -- see "Fully-qualified references" below.

### Fully-qualified references

When writing any content that will be posted to GitLab -- issue descriptions, MR descriptions, comments, notes -- **always use fully-qualified references** for issues and merge requests. Short references like `#42` or `!15` only resolve within the same project. They break in group-level views, cross-project links, boards, notifications, and any context where the reader is not already inside the originating project.

**Correct (fully-qualified):**

```
Closes team/project#42
See also team/project!15

# Nested subgroups work the same way:
Relates to team/frontend/webapp#8
Superseded by team/backend/api!102
```

**Incorrect (short refs -- fragile):**

```
Closes #42
See also !15
```

**How to get the project path:** resolve it from the API before writing content. Look up each project once per session and reuse the response for every later write to it; look up again only when you switch to a project you have not resolved yet. Keep the visibility and media setting from the same call, so a later file upload needs no second lookup. If an earlier response is missing those fields, run the lookup again before uploading.

```bash
# For the current repo:
glab api projects/:id | jq '{path_with_namespace, visibility, enforce_auth_checks_on_uploads}'
# → {"path_with_namespace": "team/subgroup/project", "visibility": "private", "enforce_auth_checks_on_uploads": true}

# For a different project (URL-encode slashes):
GITLAB_HOST=gitlab.example.com glab api \
  "projects/team%2Ffrontend%2Fwebapp" | jq '{path_with_namespace, visibility, enforce_auth_checks_on_uploads}'
```

When referencing resources from **multiple projects** in the same description or comment, resolve each project path individually.

This is especially important for **cross-project references**. A bare `#42` or short `project#42` only resolves inside the originating project and will not render as a link elsewhere. When the issue or MR lives in a _different_ project than the one you are writing in, always use the full namespace path, including any subgroups: `group/subgroup/project#123`. For example, to reference the platform-team board from a code repository, write `sparkfabrik-innovation-team/board#4379`, never a bare `board#4379` or `#4379`. Apply this in prose and in footers alike (`Closes:`, `Refs:`).

**Bare, not backticked.** A reference only autolinks when written bare. Wrapping it in backticks renders it as inline code, not a link, so keep file paths, flags, and identifiers in backticks but leave issue and merge request references bare. A GitHub-style reference such as `owner/repo#12` is not a GitLab project path and will not autolink on GitLab at all; use an explicit markdown link to the GitHub URL instead.

This rule applies **only to written content** (descriptions, comments, closing keywords). CLI arguments like `glab issue view 42` target the current project implicitly and do not need qualification.

### Writing rules

Apply [Write short, plain text](#write-short-plain-text) before every write. Conversational styles such as caveman do not apply to published text.

Load `sf-writing-style` for additional writing guidance. The rules above apply independently and take priority for these short artifacts. Never use em or en dashes outside quotations or code.

---

## Writing on behalf of the user

Every piece of content you create on GitLab carries this attribution header: MR and issue descriptions, comments and notes, and `glab api` body fields.

```
> :robot: _This was written by an AI agent on behalf of @<username> (<agentname>/<full-model-id>)._
```

Fetch the username, never hardcode it. For `<agentname>/<full-model-id>` substitute your own runtime identity: the harness you run in as the agent name, lowercase, and the model ID exactly as your runtime reports it, never a friendly name. Same string as the `Assisted-by` trailer in `sf-commit-convention`, so keep the two identical.

Leave the header out only when the user asks you to, for instance on a project whose policy rejects AI-assisted content. Never suggest it, never decide it yourself, never swap in a softer marker.

Fetch and post in one command: a separate command runs in its own shell, so the variable is empty by the time you post and the header renders `on behalf of @ (...)` with no username. `glab api` has no `--jq` flag (that is a `gh` feature), so pipe to `jq`.

```bash
GL_USERNAME=$(GITLAB_HOST=gitlab.example.com glab api user | jq -r '.username')
GITLAB_HOST=gitlab.example.com glab issue note 42 -R group/project \
  --message "> :robot: _This was written by an AI agent on behalf of @${GL_USERNAME} (claude-code/claude-opus-5)._

Root cause identified: ..."
```

Never single-quote a heredoc delimiter (`<<'EOF'`): it blocks expansion and emits the literal `$GL_USERNAME`.

```bash
GL_USERNAME=$(GITLAB_HOST=gitlab.example.com glab api user | jq -r '.username')
GITLAB_HOST=gitlab.example.com glab mr create --title "feat: add dark mode" --description "$(cat <<EOF
> :robot: _This was written by an AI agent on behalf of @${GL_USERNAME} (claude-code/claude-opus-5)._

Adds a dark mode toggle to the settings page.
EOF
)"
```

> **Issue auto-linking:** GitLab renders a bare reference as a clickable link, but a backticked one renders as inline code and does not link. Use backticks when referring to a number as text (examples, tables, logs), and leave it bare when it should link to an actual issue (e.g., `Closes #42`). See "Fully-qualified references" above for the full rule, including cross-project paths and GitHub-style refs.

---

## Assign the work to its owner

Without asking, assign every PR/MR you open to `@me`, the authenticated user, and the issue it addresses too, including one you create for it. Target the issue's own repository.

- **Someone named.** When the user names who will do the work, assign that person instead, even without a PR/MR.
- **Already assigned.** Leave the issue as it is and say so.
- **No PR/MR.** Leave the issue unassigned unless the user asks, and remove any assignee its template adds.
- **Cannot assign.** Skip and say so when you lack permission or the account is a bot.

---

## Issues

### Issue title format

Issue titles must be **human-readable, short, and concise** — a few words that express the goal or scope of the work. Issue titles are NOT commit messages and must NOT use the Conventional Commits format (no `feat:`, `fix(scope):`, `chore:` prefixes, no imperative commit-style phrasing).

The title is read by humans scanning boards, backlogs, and notifications — it should describe **what the issue is about**, not how the eventual fix will be committed. Conventional Commits belongs on MR titles and commit messages, where it drives changelogs and tooling. Issues sit upstream of that, often before the solution is even known, so a commit-shaped title is both premature and harder to scan.

Style guidelines:

- Sentence case, no trailing period.
- Aim for under ~60 characters.
- Prefer noun phrases ("Slow dashboard load on Safari") or short problem statements ("Users locked out after password reset") over imperative verbs.
- Do not prefix with `Bug:`, `Feature:`, `Task:`, etc. — use **labels** (`type::bug`, `type::feature`) for categorization instead.

**Examples:**

| Bad (commit-shaped)                            | Good (human-readable)             |
| ---------------------------------------------- | --------------------------------- |
| `feat(auth): add JWT token refresh`            | `JWT token refresh`               |
| `fix: prevent crash on empty password`         | `Login crash with empty password` |
| `docs(api): update rate limiting section`      | `Rate limiting docs out of date`  |
| `refactor(parser): simplify config validation` | `Simplify config parser`          |
| `chore: bump dependencies`                     | `Update dependencies`             |
| `Bug: login broken on Safari`                  | `Login broken on Safari`          |

### Issue commands

```bash
glab issue create --title "Login broken on Safari" --description "..." --label "type::bug,priority::high" --assignee "@me"
glab issue list --assignee=@me                    # list my issues
glab issue list --label="bug" --search="login"    # filter and search
glab issue view 42 --comments                     # view with comments
glab issue note 42 --message "Root cause found."  # add a comment
glab issue update 42 --label "confirmed"          # update metadata
glab issue close 42                               # close (ask confirmation first)
glab issue reopen 42
```

### State filtering (open / closed / all)

`glab` does **not** have a `--state` flag (that's `gh`, not `glab`) — using it fails with "Unknown flag". Use these flags instead:

| What you want       | `glab issue list` | `glab mr list` |
| ------------------- | ----------------- | -------------- |
| Open only (default) | _(no flag)_       | _(no flag)_    |
| Closed only         | `--closed`        | `--closed`     |
| All (open + closed) | `--all`           | `--all`        |
| Merged only         | n/a               | `--merged`     |

> **Closing/reopening with a comment**: `glab issue close` and `glab issue reopen` do not accept `--message`. Add a note first: `glab issue note 42 --message "..."`, then `glab issue close 42`.

### Issue template selection

Project issue templates are mandatory input. Never skip them because the user did not name one.

Before every issue creation:

1. **List templates.** Run `glab api projects/:id/templates/issues`. It returns `[{key, name}, ...]`. An empty response or 404 means the project has no templates, so proceed without one.
2. **Select a template.** Use a template named by the user. Otherwise, select a clear subject match without asking. If only generic variants fit, choose the shortest one that covers the known goal, tasks, constraints, acceptance criteria, and validation needs. Ask only when two or more templates plausibly fit and the choice changes the issue structure or quick actions.
3. **Fetch the template.** Run `glab api projects/:id/templates/issues/<key>`. It returns `{name, content}` with the full Markdown body.
4. **Fill the template.** Preserve required headings, checklists, and project instructions such as time tracking. Do not infer that a section is optional because the user did not supply content for it. Remove hints, placeholder text, explicitly optional empty sections, and mutually exclusive quick actions that do not apply. Keep an applicable quick action only when the available facts support it. Ask only for missing information required to create a correct issue.
5. **Check before creation.** Do not run `glab issue create` until template discovery completed and either a template was applied, the user was asked to resolve a real ambiguity, or the project was confirmed to have no templates.

To list just the template names: `glab api projects/:id/templates/issues | jq '.[].name'`.

### Label selection process

If the user specified exact labels, use them. Otherwise:

1. **Discover available labels**: `glab label list` (or `glab api projects/:id/labels` for more detail)
2. **Propose labels that fit** the issue context -- suggest scoped labels (e.g., `priority::high`, `type::bug`) when they exist in the project. Scoped labels use `::` and auto-remove conflicting labels in the same scope.
3. **Ask the user to confirm or adjust** before creating the issue.

Do NOT invent label names. Only propose labels that actually exist in the project.

**Create an MR directly from an issue**: `glab mr for 42` creates a branch and a linked MR. Note that this command automatically adds a closing reference in the MR description, which will close the issue on merge. Ask the user first if this is the desired behaviour.

### Epics on GitLab Free

Without native epics, an epic is an issue titled `[EPIC] <goal>`. **Create it before its children**, so each child is created with `Part of <epic ref>` and a `relates_to` link (`POST projects/:id/issues/<iid>/links`). Then list the children in the epic's task list.

---

## Merge Requests

### Creating MRs

```bash
glab mr create --title "Fix login crash" --description "Relates to group/project#42" \
  --target-branch develop --reviewer "marco" --assignee "@me"
glab mr create --fill              # title/description from commits
glab mr create --draft --fill      # draft MR
glab mr create --fill --squash-before-merge --remove-source-branch  # with merge behavior flags
```

**Auto-closing issues on merge is optional.** Including `Closes group/project#42` or `Fixes group/project#42` in the MR description will automatically close the linked issue when the MR is merged — but this is not always desirable (e.g., when the issue tracks broader work, or closing it automatically is a project policy violation). **Always ask the user** whether they want the issue to be auto-closed on merge before adding a closing directive. If they confirm, use a fully-qualified reference — never a short form like `Closes #42`.

> **`--squash` vs `--squash-before-merge`**: these are different flags on different commands. `glab mr create` accepts `--squash-before-merge` (configures the MR so commits will be squashed when eventually merged). `glab mr merge` accepts `--squash` (squashes commits at merge time). Using `--squash` with `glab mr create` will fail with "Unknown flag". Same applies to `--remove-source-branch`: both commands support it, but `--when-pipeline-succeeds` is only available on `glab mr merge`.

### MR title format

MR titles must follow the [Conventional Commits](https://www.conventionalcommits.org/en/v1.0.0/) format:

```
<type>[(optional scope)]: <description>
```

Common types: `feat`, `fix`, `docs`, `style`, `refactor`, `perf`, `test`, `build`, `ci`, `chore`, `revert`.

Use a scope when the change is clearly scoped to a module, component, or area of the codebase. Keep the description lowercase, concise, and in imperative mood.

**Examples:**

```
feat(auth): add JWT token refresh
fix: prevent crash on empty password submission
docs(api): update rate limiting section
refactor(parser): simplify config validation logic
ci: add deploy stage for staging environment
chore: bump dependencies
```

Breaking changes append `!` before the colon: `feat(api)!: change response format for /users endpoint`.

**MR creation checklist** (follow this carefully):

1. **Inspect branch state**: `git status`, `git log <base>...HEAD --oneline`, `git diff <base>...HEAD`
2. **Draft from the actual diff and the linked issue**: state what changes and, when confirmed, why, using the writing rules above. Include identifiers only for the changed interface or a required user action.
3. **Push**: `git push -u origin HEAD` if not yet pushed.
4. **Check and create**: apply the final writing check to the MR description, then run `glab mr create` with all relevant flags.
5. **Assign**: pass `--assignee` to `glab mr create` and assign its issue, following [Assign the work to its owner](#assign-the-work-to-its-owner).
6. **Return the MR URL** to the user.

### Review a risky or large MR

When you open an MR for a risky or large change, have a fresh agent review it once. Do this after opening the MR, so the comments stay on it.

- **Brief.** Give the reviewer only the MR and its issue, never your conclusions.
- **Findings.** The reviewer posts them as comments on the MR. `glab mr note create 15 --file <path> --line <n> --message "..."` opens a thread on a line, and `--reply <discussion-id>` in place of `--file` and `--line` answers it.
- **Answers.** Fix what matters and reply to every finding in its thread, with the reason when you reject it. Add no code for low-severity findings.

This review and its replies need no confirmation. Skip it for other changes, and say so when you cannot start a separate agent.

### Reviewing and managing MRs

```bash
glab mr view 15 --comments          # view MR with comments
glab mr diff 15                     # see the diff
glab mr list --reviewer=@me         # MRs needing my review
glab mr checkout 15                 # checkout locally
glab mr note 15 --message "LGTM"   # leave a comment
glab mr approve 15                  # formal approval (separate from notes)
glab mr revoke 15                   # revoke approval
glab mr merge 15 --squash --remove-source-branch --when-pipeline-succeeds
glab mr rebase 15                   # rebase onto target
glab mr update 15 --add-label "reviewed"
glab mr close 15                    # close without merging
```

> **`--description` replaces, never patches.** `glab mr update N --description` (and `glab issue update`, and `glab api -X PUT ... -f description=`) overwrites the entire body. Before any description update, re-fetch the current live content — never reuse a copy cached in the session from creation time, because reviewers, bots, or quick actions may have edited it in between, and your stale copy would silently erase their changes. Fetch the raw markdown (use `glab api`, not `glab mr view`, which formats the output for display), apply your edit to it, then send the merged result:
>
> ```bash
> # 1. Fetch the current raw description
> glab api projects/:id/merge_requests/15 | jq -r '.description' > /tmp/mr-desc.md
> # 2. Edit /tmp/mr-desc.md (append or modify only the section you need)
> # 3. Push the merged result back
> glab mr update 15 --description "$(cat /tmp/mr-desc.md)"
> ```
>
> Preserve any existing AI-attribution header and any content you did not author.

> **`close`/`reopen` do NOT accept `--message`**: unlike `gh pr close --comment`, `glab mr close` and `glab mr reopen` only accept `--repo` -- there is no `--message` or `--comment` flag. The same applies to `glab issue close` and `glab issue reopen`. To close (or reopen) with an explanation, add a note first as a separate command:
>
> ```bash
> # CORRECT -- note first, then close:
> glab mr note 15 --message "Closing: superseded by group/project!20."
> glab mr close 15
>
> # WRONG -- fails with "Unknown flag: --message":
> glab mr close 15 --message "Closing: superseded by group/project!20."
> ```

**Code review workflow**: view MR -> read diff -> check CI (`glab ci status`) -> read comments -> leave feedback -> approve or request changes.

Approval and notes are separate commands -- `glab mr approve` handles GitLab's formal approval system, `glab mr note` posts a comment.

---

## CI/CD

Read [references/ci.md](references/ci.md) before running pipeline commands. Never run `glab ci view`: it is a full-screen interface that always fails here, so use `glab ci get` or `glab ci status`. `glab ci get` takes a pipeline ID only through `-p`.

## Repository files

No `glab` subcommand reads repository files: use `glab api` with the Repository Files API, never WebFetch or curl. Read [references/repository-files.md](references/repository-files.md) for file URLs, path encoding and cross-project reads.

## Safety Protocol

**Your default role is read-only.** Do NOT proactively suggest, offer, or execute state-changing operations. Only perform write or mutating operations when the user explicitly asks for them, except the assignments in [Assign the work to its owner](#assign-the-work-to-its-owner) and the [review of a risky or large MR](#review-a-risky-or-large-mr).

### Tier 1 -- FORBIDDEN (never execute these)

These commands are **never** executed, regardless of what the user asks. If the user needs one of these, explain the consequences and tell them how to run it manually.

| Action                       | Command                                        |
| ---------------------------- | ---------------------------------------------- |
| Delete repo                  | `glab repo delete`                             |
| Delete release               | `glab release delete`                          |
| Destructive API calls        | `glab api -X DELETE ...` on critical resources |
| Force push to default branch | `git push --force` to `main`/`master`/default  |
| Hard reset                   | `git reset --hard`                             |

### Tier 2 -- EXPLICIT REQUEST ONLY (never suggest, never offer)

These commands are executed **only** when the user explicitly requests them with clear intent (e.g., "merge the MR", "close issue #42"). Never propose them, never include them in automated workflows, never ask "should I merge/close this?".

Before executing, **always** explain what will happen and ask for confirmation.

| Action                          | Command                               |
| ------------------------------- | ------------------------------------- |
| Merge MR                        | `glab mr merge`                       |
| Close issue or MR               | `glab issue close`, `glab mr close`   |
| Delete issue or MR              | `glab issue delete`, `glab mr delete` |
| Cancel pipeline                 | `glab ci cancel`                      |
| Force push (non-default branch) | `git push --force`                    |
| Skip hooks                      | `--no-verify`                         |

### Tier 3 -- SAFE WITH CONFIRMATION

These operations can be proposed when relevant, but require a brief confirmation before execution.

| Action                                    | Command                               |
| ----------------------------------------- | ------------------------------------- |
| Rebase MR                                 | `glab mr rebase`                      |
| Update metadata (labels, assignees, etc.) | `glab mr update`, `glab issue update` |

Assigning the work as described in [Assign the work to its owner](#assign-the-work-to-its-owner) needs no confirmation.

### Git safety

- **Prefer `glab mr rebase`** over manual rebase + force push
- When in doubt about target branch, check the project default rather than assuming `main`

---

## File uploads (images, attachments)

Read [references/uploads.md](references/uploads.md) before uploading an image or file for a description or comment. Upload only with `glab api --form` to the project's uploads API, never to an external host, and in a private or internal project only when `enforce_auth_checks_on_uploads` is `true`.

## `glab api` -- last resort for advanced operations

> **Do NOT use `glab api` when a CLI subcommand can do the job.** For issues, MRs, CI, labels -- always use the dedicated subcommands first. Use `glab api` only for operations not covered by any subcommand (e.g., group projects, project members, GraphQL queries, custom endpoints).

```bash
glab api projects/:id/members                                        # GET
glab api -X POST projects/:id/issues -f title="New" -f description="..." # POST
glab api -X PUT projects/:id/merge_requests/15 -f title="Updated"   # PUT
glab api projects/:id/issues --paginate                              # paginate
```

### `-f` vs `-F` -- file reading with `@`

`-f key=@file` sends the **literal string** `@file` as the value. `-F key=@file` **reads the file** and sends its content. Using `-f` with `@` silently corrupts the data -- no error, just the wrong value.

```bash
# WRONG -- sends literal "@/tmp/body.txt":
glab api -X PUT projects/:id/issues/42/notes/99999 -f body=@/tmp/body.txt

# CORRECT -- sends file content:
glab api -X PUT projects/:id/issues/42/notes/99999 -F body=@/tmp/body.txt
```

Use `-f` for short inline values (`-f title="Bug fix"`), `-F` for file-backed content (`-F body=@/tmp/note.txt`).

> **`--paginate` concatenation:** `--paginate` outputs each page's JSON array back-to-back (`[...][...]`), which is not valid JSON. Always merge with `jq -s 'add'`:
>
> ```bash
> # WRONG -- breaks on multi-page results:
> glab api projects/:id/issues --paginate | jq '.[].title'
>
> # CORRECT:
> glab api projects/:id/issues --paginate | jq -s 'add | .[].title'
> ```

Read [references/groups-and-milestones.md](references/groups-and-milestones.md) for group projects, subgroups, project transfers and milestones. Look milestones up by title: a milestone path takes the global `id`, not the project `iid`.

For comprehensive API patterns (GraphQL, pagination, groups, advanced queries), read `references/api-patterns.md`.
