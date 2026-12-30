---
name: glab
description: 'MUST be loaded before any GitLab-related action, including `glab auth status`, any other `glab` command, or composing and sending GitLab issue or merge request content. If repository inspection reveals a GitLab remote, load this skill before the next GitLab action. Trigger on the words "GitLab" or "glab", GitLab URLs or remotes, issues, merge requests, MRs, !N references, pipelines, releases, and repository files. This skill carries mandatory, non-derivable policy: issue template discovery before creation, AI attribution on every write, fully-qualified references, self-hosted host targeting, safe mutation rules, and CLI/API traps. Use `glab`, not `gh`, WebFetch, or curl. Do not invoke for GitHub tasks.'
---

# glab CLI Skill

Use `glab` for all GitLab work: issues, merge requests, CI/CD pipelines, releases and repository files. Never use WebFetch, curl or a browser for a GitLab URL, including `/-/raw/`, `/-/blob/` and `/-/tree/`. Prefer subcommands over `glab api`, which is only for operations no subcommand covers.

## Write short, plain text

Load `sf-writing-style` before writing any title, description, comment, review, changelog or release note, including through the API, and read the references it requires. These rules hold even when it is unavailable:

- **Lead.** A PR/MR opens with what changes, and why only when the issue, a discussion or the user confirms it. An issue opens with the problem and ends with the wanted result. A comment answers the point.
- **Length.** At most 80 words for an uncomplicated PR/MR, 120 for an issue, 60 for a comment, one sentence per changelog entry. Exceed them only for breaking changes, required actions, necessary validation, a complex change or template fields. Attribution and references do not count.
- **Leave out.** File paths, internal names, source lines, test counts, diagnoses, proposed fixes, workarounds and investigation history, unless the user asks for them.
- **Evidence.** State only facts you were given or observed, and keep a verified validation result. Never invent causes, results or examples.
- **Layout.** Bold the two to five words a scanning reader must not miss. Use a list for three or more parallel items. Write identifiers as code.
- **Example.** A PR/MR that adds a command, or a flag that changes what a command prints, shows the invocation and its real output in a `console` block under `### Example`.
- **Voice.** Plain English in complete sentences, even when a terse style such as caveman is active. No em or en dashes.

Before posting, reread the outgoing text against the final diff and cut what a reader outside the conversation does not need.

## Before you start

1. **Find the project.** Take the hostname and `group/project` path from a GitLab URL. Inside a repository with a GitLab remote, `glab` detects both. Otherwise ask the user for the project URL; never guess.
2. **Set the host.** For anything other than `gitlab.com`, prefix commands with `GITLAB_HOST` and pass the path with `-R`:

   ```bash
   GITLAB_HOST=gitlab.example.com glab issue list -R team/project --all
   GITLAB_HOST=gitlab.example.com glab milestone list --project team/project --state active
   ```

   A hostname inside `-R` is ignored by some subcommands, and `--hostname` works only on `glab auth` and `glab api`. Inside a repository on another host the remote can override `GITLAB_HOST`: use `glab api --hostname <host>` there, and read [references/hosts-and-login.md](references/hosts-and-login.md).

3. **Check the login** with `glab auth status`, reading only the entry for that hostname: another host can make the command fail.

On a confirmed auth error (`401`), stop and offer the options in [references/hosts-and-login.md](references/hosts-and-login.md). A `403` is usually a missing permission: report that instead. Do not switch to another tool, and never pass `--insecure-storage`.

**In Codex, a failure inside the sandbox does not prove the login is invalid.** `could not read the token`, a denied keyring or `/run/user/.../bus`, `operation not permitted`, DNS errors and timeouts are access problems. Retry `glab api --hostname <hostname> user >/dev/null` with sandbox escalation, and read the same reference before you tell the user to log in. If escalation is denied, report the access limit and do not call the user logged out. A successful check does not authorize later writes.

## Writing on behalf of the user

Every description, comment, review and `glab api` body field you publish starts with this header:

```
> :robot: _This was written by an AI agent on behalf of @<username> (<agentname>/<full-model-id>)._
```

Use your own runtime identity: the harness name in lowercase and the exact model ID, the same string as the `Assisted-by` trailer in `sf-commit-convention`. Leave the header out only when the user asks. Never suggest it, decide it yourself or soften the marker.

Fetch the username and post in one command, because a separate command loses the variable. Never quote the heredoc delimiter (`<<'EOF'`), which blocks expansion.

```bash
GL_USERNAME=$(GITLAB_HOST=gitlab.example.com glab api user | jq -r '.username')
GITLAB_HOST=gitlab.example.com glab mr create -R group/project --title "feat: add dark mode" --assignee "@me" --description "$(cat <<EOF
> :robot: _This was written by an AI agent on behalf of @${GL_USERNAME} (claude-code/claude-opus-5)._

Adds a dark mode toggle to the settings page.

Relates to group/project#42
EOF
)"
```

### Fully-qualified references

In everything you publish, write issues as `group/project#42` and merge requests as `group/project!15`, with every subgroup, in prose and in footers. A short `#42` breaks on boards, in notifications and in other projects.

- **Keep them bare.** Backticks stop a reference from linking. Use them only for a number that must not link.
- **GitHub references do not link on GitLab.** Use a Markdown link to the GitHub URL.
- **Resolve the path once per project** and keep the visibility fields, which a file upload needs:

  ```bash
  glab api projects/:id | jq '{path_with_namespace, visibility, enforce_auth_checks_on_uploads}'
  ```

  For another project, replace `:id` with its URL-encoded path, such as `team%2Ffrontend%2Fwebapp`.

CLI arguments such as `glab issue view 42` need no qualification.

## Assign the work to its owner

Without asking, assign every PR/MR you open to `@me`, the authenticated user, and the issue it addresses too, including one you create for it. Target the issue's own repository.

- **Someone named.** When the user names who will do the work, assign that person instead, even without a PR/MR.
- **Already assigned.** Leave the issue as it is and say so.
- **No PR/MR.** Leave the issue unassigned unless the user asks, and remove any assignee its template adds.
- **Cannot assign.** Skip and say so when you lack permission or the account is a bot.

## Issues

### Issue titles

A short, human-readable phrase in sentence case, under about 60 characters, with no trailing period. Never use Conventional Commits or a `Bug:` or `Feature:` prefix: labels carry the type.

- `fix: prevent crash on empty password` becomes `Login crash with empty password`.
- `feat(auth): add JWT token refresh` becomes `JWT token refresh`.

### Templates

Project issue templates are mandatory input. Never skip them because the user did not name one.

Before every issue creation:

1. **List templates.** Run `glab api projects/:id/templates/issues`. It returns `[{key, name}, ...]`. An empty response or 404 means the project has no templates, so proceed without one.
2. **Select a template.** Use a template named by the user. Otherwise, select a clear subject match without asking. If only generic variants fit, choose the shortest one that covers the known goal, tasks, constraints, acceptance criteria, and validation needs. Ask only when two or more templates plausibly fit and the choice changes the issue structure or quick actions.
3. **Fetch the template.** Run `glab api projects/:id/templates/issues/<key>`. It returns `{name, content}` with the full Markdown body.
4. **Fill the template.** Preserve required headings, checklists, and project instructions such as time tracking. Do not infer that a section is optional because the user did not supply content for it. Remove hints, placeholder text, explicitly optional empty sections, and mutually exclusive quick actions that do not apply. Keep an applicable quick action only when the available facts support it. Ask only for missing information required to create a correct issue.
5. **Check before creation.** Do not run `glab issue create` until template discovery completed and either a template was applied, the user was asked to resolve a real ambiguity, or the project was confirmed to have no templates.

### Labels

Use the exact labels the user named. Otherwise run `glab label list`, propose labels that exist and fit, including scoped ones such as `priority::high`, and ask the user to confirm before creating the issue. Never invent a label.

### Traps

- **State.** There is no `--state` flag. Lists show open items by default: use `--closed` or `--all`, and `--merged` for merge requests.
- **Closing with a comment.** `close` and `reopen` take no `--message`, for issues and merge requests alike. Run `glab issue note 42 --message "..."` or `glab mr note 15 --message "..."` first.
- **`glab mr for 42`** creates a branch and an MR that closes the issue on merge. Ask the user first.

### Epics on GitLab Free

Without native epics, an epic is an issue titled `[EPIC] <goal>`. **Create it before its children**, so each child is created with `Part of <epic ref>` and a `relates_to` link (`POST projects/:id/issues/<iid>/links`). Then list the children in the epic's task list.

## Merge Requests

### Creating an MR

1. **Inspect** `git status`, `git log <base>...HEAD --oneline` and `git diff <base>...HEAD`.
2. **Draft** from the actual diff and the linked issue. Ask the user before adding `Closes group/project#42`, which closes the issue on merge. Otherwise write `Relates to`.
3. **Push** with `git push -u origin HEAD` only when the branch has no upstream. Otherwise use `git push`.
4. **Create** with `glab mr create`, including `--target-branch`, `--reviewer`, `--label` or `--draft` when they apply, and assign the MR and its issue.
5. **Return the MR URL.**

**Squash flags differ.** `glab mr create` takes `--squash-before-merge`, `glab mr merge` takes `--squash`. Both take `--remove-source-branch` and `--auto-merge`.

### MR titles

Conventional Commits, `<type>[(scope)]: <description>`, lowercase and imperative, such as `feat(auth): add JWT token refresh`. Types: `feat`, `fix`, `docs`, `style`, `refactor`, `perf`, `test`, `build`, `ci`, `chore`, `revert`. A breaking change adds `!` before the colon.

### Review a risky or large MR

When you open an MR for a risky or large change, have a fresh agent review it once. Do this after opening the MR, so the comments stay on it.

- **Brief.** Give the reviewer only the MR and its issue, never your conclusions.
- **Findings.** The reviewer posts them as comments on the MR. `glab mr note create 15 --file <path> --line <n> --message "..."` opens a thread on a line, and `--reply <discussion-id>` in place of `--file` and `--line` answers it.
- **Answers.** Fix what matters and reply to every finding in its thread, with the reason when you reject it. Add no code for low-severity findings.

This review and its replies need no confirmation. Skip it for other changes, and say so when you cannot start a separate agent.

### Reviewing and updating MRs

Read `glab mr view 15 --comments`, `glab mr diff 15` and `glab ci get --merge-request 15` first. `glab mr approve 15` is the formal approval; `glab mr note 15 --message "..."` posts a comment. They are separate steps.

**`--description` replaces the whole text**, on `glab mr update`, `glab issue update` and `glab api -X PUT`. Fetch the live text right before every update, edit it and send it back, keeping the attribution header and what others wrote:

```bash
glab api projects/:id/merge_requests/15 | jq -r '.description' > /tmp/mr-desc.md
glab mr update 15 --description "$(cat /tmp/mr-desc.md)"
```

## CI/CD, files and uploads

- **Pipelines.** Read [references/ci.md](references/ci.md) before running pipeline commands. Never run `glab ci view`, a full-screen interface that always fails here: use `glab ci get` or `glab ci status`. `glab ci get` takes a pipeline ID only through `-p`.
- **Repository files.** No subcommand reads them: use the Repository Files API as shown in [references/repository-files.md](references/repository-files.md).
- **Uploads.** Read [references/uploads.md](references/uploads.md) before uploading an image or file. Upload only with `glab api --form` to the project's uploads API, never to an external host, and in a private or internal project only when `enforce_auth_checks_on_uploads` is `true`.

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

## `glab api`

- **`--jq`** is missing in older versions. Pipe to `jq` when it fails.
- **`-f key=@file` sends the literal text `@file`.** Use `-F key=@file` to send the file's content.
- **`--paginate` prints one array per page.** Merge them with `jq -s 'add | .[].title'`.

Read [references/groups-and-milestones.md](references/groups-and-milestones.md) for groups, transfers and milestones: a milestone path takes the global `id`, not the project `iid`. Read [references/api-patterns.md](references/api-patterns.md) for GraphQL and other patterns.
