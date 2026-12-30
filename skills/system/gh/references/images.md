# Attaching images

`gh` 2.99 and later uploads local images with the repeatable `--attach` flag on `gh pr create`, `gh pr edit`, `gh pr comment`, `gh issue create`, `gh issue edit`, and `gh issue comment`. Newer versions also accept it on `gh pr review`.

```bash
# Alt text follows "#" after the path
gh pr create --title "feat(reports): add date filter" --body-file body.md \
  --attach './date-filter.png#Customer list with the date filter open'

# Append to an existing description
gh pr edit 15 --attach ./before.png --attach ./after.png
```

- **Placement.** Reference the file in the body as `![alt](./date-filter.png)` and `gh` rewrites the path to the uploaded URL. An attachment the body does not reference is appended at the end.
- **Existing body.** `gh pr edit --attach` and `gh issue edit --attach` without a body flag keep the current body and append the attachment.
- **Limits.** PNG, JPEG, GIF, WebP, and SVG, up to 10 MB per image and 50 files per command.
- **Access.** The upload needs write access to the repository. It is not available on GitHub Enterprise Server.
- **Visibility.** An image uploaded to a private or internal repository is visible only to people who can see that repository. In a public repository anyone with the link can open it.
- **Before uploading.** Open the image and remove secrets, personal data, and customer data. An uploaded file is hard to delete.
- **Fallback.** When `--attach` is unavailable, use a text preview or give the user the image path so they can attach it. Never use an external image host, a gist, a release asset, or a commit on the branch to show an image.
