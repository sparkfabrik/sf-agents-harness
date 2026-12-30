# Handling auth errors

In Codex, an auth check that fails inside its sandbox does not establish that the user's login is invalid. Classify the failure before asking the user to log in. In other agents, stop on auth errors and offer the login options below.

1. **Check for sandbox or connectivity errors.** Examples include `operation not permitted`, a denied keyring or credential-store socket, `error connecting to api.github.com`, DNS or proxy failures, and timeouts. `gh auth status` may say that a token is invalid when the API request could not connect. If the cause is unclear, run a read-only `gh api --hostname <hostname> user >/dev/null` check and inspect its error without printing credentials.
2. **Retry with the access the CLI needs.** If the Codex sandbox may have blocked the keyring or network, request Codex sandbox escalation for that read-only check. The execution tool's normal approval policy still applies. If the check succeeds, the user is authenticated. Run each subsequent `gh` command in the normal sandbox first; request separate escalation only if that command needs it. A successful auth check does not authorize later writes. Do not copy tokens into environment variables, print them, or change credential storage.
3. **Report access limits accurately.** If Codex sandbox escalation is unavailable or denied, explain that Codex could not reach the credential store or API. Do not call the user logged out or recommend another login based on that result. Do not switch to WebFetch, curl, or `glab`.
4. **Handle confirmed failures.** If a check with working credential-store and network access returns `401` or reports an invalid credential, stop and offer the login options below. A `403` may mean insufficient permission for the requested operation; report that permission problem. For `could not determine`, verify the repository and host before treating it as an auth problem.

When authentication is confirmed to be invalid, present the user with these options:

## Option 1: Browser login (preferred -- more secure, tokens auto-refresh)

```bash
gh auth login --web
# Browser opens -> authorize -> done
```

## Option 2: Personal Access Token

Tell the user to generate a token at: `https://github.com/settings/tokens?type=beta` -- recommend fine-grained tokens with minimal scopes and a short expiry (30-90 days).

```bash
gh auth login --with-token < token.txt
```

## Option 3: Skip the operation
