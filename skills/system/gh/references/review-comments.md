# Review comments

There is no `gh pr` subcommand for inline comments, so these use `gh api`.

## Replying to review comments

**Step 1: List review comments to find the comment ID**

```bash
# List all review comments on PR #15
gh api repos/{owner}/{repo}/pulls/15/comments \
  --jq '.[] | {id, in_reply_to_id, user: .user.login, path, line, body: (.body | .[0:80])}'
```

Each comment has an `id` field. Top-level review comments have no `in_reply_to_id`; replies do.

**Step 2: Reply to a specific comment**

Use the dedicated replies endpoint:

```bash
GH_USERNAME=$(gh api user --jq '.login')
gh api -X POST repos/{owner}/{repo}/pulls/15/comments/<comment_id>/replies \
  -f body="> :robot: _This was written by an AI agent on behalf of @${GH_USERNAME} (claude-code/claude-opus-5)._

The null check is needed because..."
```

Constraint: **replies to replies are not supported** by the API -- you can only reply to top-level review comments (those without `in_reply_to_id`). If the comment you want to reply to is itself a reply, reply to the parent comment instead.

**Step 3 (alternative): Reply using `in_reply_to`**

You can also reply via the create comment endpoint with the `in_reply_to` parameter. When `in_reply_to` is set, all other parameters except `body` are ignored:

```bash
gh api -X POST repos/{owner}/{repo}/pulls/15/comments \
  -f body="Agreed, good catch." \
  -F in_reply_to=<comment_id>
```

## Creating a new inline review comment

To start a new thread on a specific line of code:

```bash
# Get the latest commit SHA on the PR
COMMIT_SHA=$(gh pr view 15 --json headRefOid --jq '.headRefOid')

gh api -X POST repos/{owner}/{repo}/pulls/15/comments \
  -f body="This null check should handle empty strings too." \
  -f commit_id="$COMMIT_SHA" \
  -f path="src/auth.ts" \
  -F line=42 \
  -f side="RIGHT"
```

Parameters:

- `commit_id` (required): use the PR's HEAD commit SHA. Using an older commit may render the comment outdated.
- `path` (required): relative file path in the repo.
- `line` (required for line comments): line number in the diff.
- `side`: `RIGHT` for additions (green), `LEFT` for deletions (red).
- `start_line` + `start_side`: for multi-line comments, the first line of the range.

## Responding to all open review comments

When the user asks to respond to review comments on a PR, follow this workflow:

1. **List all review comments**: `gh api repos/{owner}/{repo}/pulls/15/comments --jq '.[] | {id, in_reply_to_id, user: .user.login, path, line, body}'`
2. **Filter to top-level comments** (those without `in_reply_to_id`) that haven't been addressed yet.
3. **Present a summary** to the user: who commented, on which file/line, what they said.
4. **Draft replies** and get user confirmation before posting.
5. **Post replies** using the replies endpoint for each comment.

Never post replies without showing them to the user first, except in the [review you started yourself](../SKILL.md#review-a-risky-or-large-pr).

## Editing and deleting comments

`gh pr comment` and `gh issue comment` only support editing/deleting your **last** comment:

```bash
gh pr comment 15 --edit-last --body "Updated comment"   # edit your last comment
gh pr comment 15 --delete-last                           # delete your last comment
```

To edit or delete an arbitrary comment by ID, use the API:

```bash
# Edit a PR timeline comment (issue comment)
gh api -X PATCH repos/{owner}/{repo}/issues/comments/<comment_id> -f body="Updated"

# Edit a review comment
gh api -X PATCH repos/{owner}/{repo}/pulls/comments/<comment_id> -f body="Updated"

# Delete a review comment
gh api -X DELETE repos/{owner}/{repo}/pulls/comments/<comment_id>
```
