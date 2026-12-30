# Other hosts and logging in

## Targeting a host different from the repo's git remote (use `--hostname` for `glab api`)

Inside a git repo, `glab` resolves the host from the repo's git remote, and that resolution can **override `GITLAB_HOST`**. So when you are inside a repo on host A (for example a self-hosted instance) but need to query host B (for example `gitlab.com`), `GITLAB_HOST=B glab api ...` may silently still hit host A and return `404 Project Not Found` for a project that exists on B.

For `glab api`, pass the **`--hostname` flag** instead. It is authoritative: it beats both the repo remote and `GITLAB_HOST`.

```bash
# Inside a self-hosted repo, querying a public gitlab.com project: CORRECT
glab api --hostname gitlab.com "projects/gitlab-org%2Fterraform-provider-gitlab/issues/6841"

# GITLAB_HOST can lose to the repo remote for a cross-host api call: do NOT rely on it
GITLAB_HOST=gitlab.com glab api "projects/gitlab-org%2Fterraform-provider-gitlab/..."   # may 404
```

Telltale sign you hit the wrong host: a `404 Project Not Found` for a project you know exists. It is easy to miss when your username exists on both instances, because `glab api user` then succeeds on either host and masks which one answered. Confirm the host with `glab api --hostname <host> user` (compare the returned user id), not just the username.

## Handling auth errors

In Codex, an auth check that fails inside its sandbox does not establish that the user's login is invalid. Classify the failure for the relevant GitLab hostname. In other agents, stop on auth errors and offer the [login options](#logging-in).

1. **Check for sandbox or connectivity errors.** Examples include `could not read the token`, denied access to the operating system keyring or `/run/user/.../bus`, `operation not permitted`, connection failures, DNS or proxy failures, and timeouts. A nonzero `glab auth status` exit code can also come from a different configured host. If the cause is unclear, use `glab api --hostname <hostname> user >/dev/null` without printing credentials.
2. **Retry with the access the CLI needs.** If the Codex sandbox may have blocked the keyring or network, request Codex sandbox escalation for that read-only check. The execution tool's normal approval policy still applies. If the check succeeds, the user is authenticated for that host. Run each subsequent `glab` command in the normal sandbox first; request separate escalation only if that command needs it. A successful auth check does not authorize later writes. During auth diagnosis, do not extract tokens, print them, pass them in command arguments, or change credential storage.
3. **Report access limits accurately.** If Codex sandbox escalation is unavailable or denied, explain that Codex could not reach the keyring or API. Do not call the user logged out or recommend another login based on that result. Do not switch to WebFetch, curl, or `gh`.
4. **Handle confirmed failures.** If a check with working keyring and network access returns `401` or reports an invalid credential for the target host, stop and offer the [login options](#logging-in). A `403` may mean insufficient permission for the requested operation; report that permission problem rather than requesting a new login.

## Logging in

When authentication is confirmed to be invalid, present the user with these options:

### Option 1: OAuth login (preferred -- more secure, tokens auto-refresh)

```bash
glab auth login --hostname <hostname>
# Select "Web" → browser opens → authorize → done
```

If OAuth fails (no OAuth app configured on the instance), fall back to a PAT.

### Option 2: Personal Access Token

Check git protocol to recommend minimal scopes:

- **SSH users** (`git@...` remote): `api` scope is sufficient
- **HTTPS users** (`https://...` remote): `api` + `write_repository`

Tell the user to generate a token at: `https://<hostname>/-/user_settings/personal_access_tokens?scopes=api,write_repository` — recommend a short expiry (30-90 days).

```bash
glab auth login --hostname <hostname> --token <token>
```

### Option 3: Skip the operation

glab stores credentials in the OS keyring by default. **Never pass `--insecure-storage`**: it stores the token in plaintext config.
