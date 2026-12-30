---
name: gh
description: 'Invoke whenever the user is working with GitHub. Trigger on any of these signals: a URL containing "github.com" or a self-hosted GitHub Enterprise host, a git remote pointing to GitHub (git@github.com:... or https://github.com/...), the #N issue or PR notation (#15, #42), or words like "PR", "pull request", "gh", "GitHub issue", "GitHub Actions", "workflow run", "release", "gist", "review this PR", "merge this PR", "CI status", "checks", "fork", or "clone". Handles issues, pull requests, PR reviews and comments, GitHub Actions and CI runs, releases, gists, search, and reading files from GitHub repos. Always use gh, not WebFetch or curl, for any GitHub URL because gh handles authentication and returns structured data. This skill is the GitHub equivalent of glab for GitLab; if the project is on GitHub use this skill, and do not invoke it for GitLab tasks (use the glab skill instead).'
---

# gh CLI Skill

Use `gh` for all GitHub work: issues, pull requests, Actions, releases and repositories. Never use WebFetch or curl for a GitHub URL. Prefer subcommands over `gh api`, which is only for operations no subcommand covers.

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

1. **Find the repository.** Take `owner/repo` from a GitHub URL and pass it with `-R owner/repo`. Inside a repository with a GitHub remote, `gh` detects it. Otherwise ask the user; never guess.
2. **Check the login** with `gh auth status`. In Codex, add `--hostname <hostname>`.

On a confirmed auth error (`401`), stop and offer `gh auth login --web`, a personal access token, or skipping the operation. A `403` is usually a missing permission: report that instead. Do not switch to another tool.

**In Codex, a failure inside the sandbox does not prove the login is invalid.** `operation not permitted`, a denied keyring, DNS errors, timeouts and `error connecting to api.github.com` are access problems, even when `gh auth status` calls the token invalid. Retry a read-only check with sandbox escalation, and read [references/login.md](references/login.md) before you tell the user to log in. If escalation is denied, report the access limit and do not call the user logged out. A successful check does not authorize later writes.

## Writing on behalf of the user

Every description, comment, review and `gh api` body field you publish starts with this header:

```
> :robot: _This was written by an AI agent on behalf of @<username> (<agentname>/<full-model-id>)._
```

Use your own runtime identity: the harness name in lowercase and the exact model ID, the same string as the `Assisted-by` trailer in `sf-commit-convention`. Leave the header out only when the user asks. Never suggest it, decide it yourself or soften the marker.

Fetch the username and post in one command, because a separate command loses the variable. Never quote the heredoc delimiter (`<<'EOF'`), which blocks expansion.

```bash
GH_USERNAME=$(gh api user --jq '.login')
gh pr create --title "feat: add dark mode" --assignee "@me" --body "$(cat <<EOF
> :robot: _This was written by an AI agent on behalf of @${GH_USERNAME} (claude-code/claude-opus-5)._

Adds a dark mode toggle to the settings page.

Closes #42
EOF
)"
```

**References link only when bare.** Write `#42` in the same repository and `owner/repo#42` for another one, in prose and in footers. Use backticks only for a number that must not link.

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

Before creating an issue, look for templates in `.github/ISSUE_TEMPLATE/`, with `gh api repos/acme/webapp/contents/.github/ISSUE_TEMPLATE --jq '.[].name'` when you have no checkout: write the real path, because `gh api` has no `-R`. If there are any, ask the user which one to use unless they named it, then pass `--template "<name>"`.

### Labels

Use the exact labels the user named. Otherwise run `gh label list`, propose labels that exist and fit, and ask the user to confirm before creating the issue. Never invent a label.

### Parent issues

For a goal split into several issues, **create the parent first**, then each child with `gh issue create --parent <number>` so it is a sub-issue from the start. Attach an existing issue with `gh issue edit <number> --parent <number>`.

## Pull Requests

### Creating a PR

1. **Inspect** `git status`, `git log <base>...HEAD --oneline` and `git diff <base>...HEAD`.
2. **Draft** from the actual diff and the linked issue. `Closes #42` closes the issue on merge.
3. **Push** with `git push -u origin HEAD` only when the branch has no upstream. Otherwise use `git push`.
4. **Create** with `gh pr create`, including `--base`, `--reviewer` or `--draft` when they apply, and assign the PR and its issue.
5. **Return the PR URL.**

### PR titles

Conventional Commits, `<type>[(scope)]: <description>`, lowercase and imperative, such as `feat(auth): add JWT token refresh`. Types: `feat`, `fix`, `docs`, `style`, `refactor`, `perf`, `test`, `build`, `ci`, `chore`, `revert`. A breaking change adds `!` before the colon.

### Review a risky or large PR

When you open a PR for a risky or large change, have a fresh agent review it once. Do this after opening the PR, so the comments stay on it.

- **Brief.** Give the reviewer only the PR and its issue, never your conclusions.
- **Findings.** The reviewer posts each one as an [inline review comment](references/review-comments.md#creating-a-new-inline-review-comment), so it has its own thread.
- **Answers.** Fix what matters and reply to every finding in its thread, with the reason when you reject it. Add no code for low-severity findings.

This review and its replies need no confirmation. Skip it for other changes, and say so when you cannot start a separate agent.

### Comments and reviews

GitHub has three kinds, and the wrong one loses the thread:

| Kind                              | How to post                                                                    |
| --------------------------------- | ------------------------------------------------------------------------------ |
| Timeline comment                  | `gh pr comment 15 --body "..."`                                                |
| Formal review                     | `gh pr review 15 --approve`, `--request-changes` or `--comment`, with `--body` |
| Inline comment, or a reply to one | `gh api` only                                                                  |

To review a PR, read `gh pr view 15 --comments`, `gh pr diff 15` and `gh pr checks 15` first.

List inline comments and reply in the thread. Reply only to a top-level comment, one without `in_reply_to_id`:

```bash
gh api repos/{owner}/{repo}/pulls/15/comments --jq '.[] | {id, in_reply_to_id, user: .user.login, path, line, body}'
gh api -X POST repos/{owner}/{repo}/pulls/15/comments/<comment_id>/replies -f body="..."
```

Never post replies without showing them to the user first, except in the [review you started yourself](#review-a-risky-or-large-pr). Read [references/review-comments.md](references/review-comments.md) to open an inline thread, answer all open comments, or edit or delete a comment.

### Images

Attach local images with `--attach './page.png#Alt text'` on `gh pr` and `gh issue` create, edit and comment. Read [references/images.md](references/images.md) first. Never use an external image host, a gist, a release asset or a commit to show an image.

## Actions and releases

- **A PR:** `gh pr checks 15 --watch`.
- **A branch:** `gh run watch` takes a run ID, not a branch, so find it with `gh run list --branch main --limit 1 --json databaseId --jq '.[0].databaseId'`.
- **A failure:** `gh run view <run-id> --log-failed` shows only the failed steps.
- **A release:** `gh release create v1.0.0 --generate-notes ./dist/app.tar.gz` uploads the asset too.

Read [references/actions.md](references/actions.md) for reruns, workflows, artifacts and caches. `gh search issues|prs|code|commits|repos` searches across repositories.

## Safety Protocol

**Your default role is read-only.** Do NOT proactively suggest, offer, or execute state-changing operations. Only perform write or mutating operations when the user explicitly asks for them, except the assignments in [Assign the work to its owner](#assign-the-work-to-its-owner) and the [review of a risky or large PR](#review-a-risky-or-large-pr).

### Tier 1 -- FORBIDDEN (never execute these)

These commands are **never** executed, regardless of what the user asks. If the user needs one of these, explain the consequences and tell them how to run it manually.

| Action                       | Command                                       |
| ---------------------------- | --------------------------------------------- |
| Delete repo                  | `gh repo delete`                              |
| Delete release               | `gh release delete`                           |
| Delete workflow runs         | `gh run delete`                               |
| Destructive API calls        | `gh api -X DELETE` on critical resources      |
| Force push to default branch | `git push --force` to `main`/`master`/default |
| Hard reset                   | `git reset --hard`                            |

### Tier 2 -- EXPLICIT REQUEST ONLY (never suggest, never offer)

These commands are executed **only** when the user explicitly requests them with clear intent (e.g., "merge the PR", "close issue #42"). Never propose them, never include them in automated workflows, never ask "should I merge/close this?".

Before executing, **always** explain what will happen and ask for confirmation.

| Action                          | Command                                                             |
| ------------------------------- | ------------------------------------------------------------------- |
| Merge PR                        | `gh pr merge`                                                       |
| Merge bypassing checks          | `gh pr merge --admin` (bypasses branch protection -- extra caution) |
| Close issue or PR               | `gh issue close`, `gh pr close`                                     |
| Delete issue                    | `gh issue delete`                                                   |
| Cancel workflow run             | `gh run cancel`                                                     |
| Disable workflow                | `gh workflow disable`                                               |
| Modify secrets                  | `gh secret set`, `gh secret delete`                                 |
| Modify variables                | `gh variable set`, `gh variable delete`                             |
| Delete release assets           | `gh release delete-asset`                                           |
| Delete all caches               | `gh cache delete --all`                                             |
| Force push (non-default branch) | `git push --force`                                                  |
| Skip hooks                      | `--no-verify`                                                       |

### Tier 3 -- SAFE WITH CONFIRMATION

These operations can be proposed when relevant, but require a brief confirmation before execution.

| Action                                    | Command                             |
| ----------------------------------------- | ----------------------------------- |
| Update PR branch                          | `gh pr update-branch`               |
| Update metadata (labels, assignees, etc.) | `gh pr edit`, `gh issue edit`       |
| Change draft status                       | `gh pr ready`, `gh pr ready --undo` |
| Rerun workflow                            | `gh run rerun`                      |
| Trigger workflow                          | `gh workflow run`                   |

Assigning the work as described in [Assign the work to its owner](#assign-the-work-to-its-owner) needs no confirmation.

### Git safety

- **Prefer `gh pr update-branch`** over manual rebase + force push
- When in doubt about target branch, check the repo default: `gh repo view --json defaultBranchRef --jq '.defaultBranchRef.name'`

## `gh api`

Inside a repository, `{owner}`, `{repo}` and `{branch}` resolve on their own. Filter with the built-in `--jq`, and add `--paginate` to lists. Read [references/api-patterns.md](references/api-patterns.md) for GraphQL and other patterns.
