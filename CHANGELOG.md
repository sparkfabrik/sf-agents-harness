# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/).
This project has no semantic versioning — the latest commit is the current version.
Changes are grouped by date.

## [2026-12-30]

### Added

- `gh` and `glab`: a fresh agent reviews a risky or large change once, after the PR/MR is open, and posts its findings as comments.

### Changed

- `gh` and `glab` are less than half their previous size. Less common commands moved to reference files.
- `gh` and `glab` carry a short summary of the writing rules and load `sf-writing-style` for the rest.

### Fixed

- `glab` names `--auto-merge` instead of `--when-pipeline-succeeds`, which `glab mr merge` no longer has.

## [2026-12-27]

### Added

- `sf-warp` system skill: reaches Warp peers and internal apps, and shares a local port with `netbird expose` behind a PIN, a password or a group sign-in.

### Changed

- `sf-commit-convention` examples use a placeholder for the agent and model instead of a fixed model ID.
- `adversarial-verify` uses the stress techniques that fit the claims, with no minimum of three.

### Removed

- `adversarial-verify`: the closing list of anti-patterns, which repeated the steps.

### Fixed

- `sf-commit-convention` states the 72-character exception next to the rule on fully qualified references.

## [2026-12-25]

### Added

- `birdcp` system skill: copies files and folders between the user's own NetBird devices, synced from the latest release of [paolomainardi/birdcp](https://github.com/paolomainardi/birdcp).

## [2026-12-21]

### Changed

- Upstream skill sync: refresh `frontend/modern-web-guidance` and `security/security-audit` from the declared source repositories.

## [2026-12-18]

### Added

- `archify` skill in the optional `architecture` category: validated interactive diagrams, one-page explainers, and story videos as standalone HTML, synced from release `v3.3.5` of [tt-a1i/archify](https://github.com/tt-a1i/archify).

### Changed

- `sf-writing-style`: Slack messages open with the AI attribution header, and agents send only to a channel or person the user named, otherwise draft.
- `sf-commit-convention` limits the commit subject to 60 characters and asks to wrap body lines at 72, matching GrumPHP's default commit message check.
- `sf-commit-convention` counts trailers in the 72-character body width: a longer reference becomes `#N` for a same-project issue, otherwise the agent warns the user.
- The sync test on pull requests fails when a skill pinned to a release differs from that release.

## [2026-12-17]

### Changed

- `sf-writing-style`: say to read the PR/MR description and platform references in full, with the Read tool in Claude Code.

## [2026-12-14]

### Changed

- Upstream skill sync: refresh `angular/angular-developer`, `cloud/cloud-logging-finops`, `cloud/gke-platform-security`, `cloud/google-cloud-waf-cost-optimization`, `frontend/modern-web-guidance`, `security/security-audit`, `system/grilling`, and `system/playwright-cli` from the declared source repositories.

## [2026-12-12]

### Changed

- `adr-creator` writes new records as accepted, because the merge request that adds a record is its proposal.

## [2026-12-11]

### Changed

- `glab` tells agents to create an epic issue before its child issues on GitLab without native epics.
- `gh` tells agents to create a parent issue first and its children as sub-issues with `--parent`.

## [2026-12-07]

### Changed

- Upstream skill sync: refresh `angular/angular-developer`, `architecture/domain-modeling`, `cloud/cloud-logging-finops`, `cloud/gke-cost-analysis`, `cloud/gke-platform-security`, `cloud/google-cloud-waf-cost-optimization`, `cloud/google-cloud-waf-security`, and `system/grilling` from the declared source repositories.
- `sf-writing-style`, its PR/MR checklist and its document voice keep bullets plain unless a bullet names a thing and then describes it, and asks for sentences of varied length in place of a 20-word limit.
- `sf-writing-style` lists more patterns of machine-written text from Wikipedia's "Signs of AI writing" guide, with the words it finds overused.

## [2026-12-06]

### Changed

- `spark-http-proxy` covers peer routing over NetBird and the `peers` commands (`enable`, `disable`, `login netbird`, `refresh`, `status`), the new one-line `status`, and `upgrade` updating the CLI first.

## [2026-12-05]

### Added

- `slot_check.py` in `sf-writing-style` checks titles, labels, items and bullets for the shapes of machine-written text (full stop on titles, labels on content slides, two-part aphorisms, antitheses, teasers, inflated phrases) and returns each finding with its rewrite move.

### Changed

- `voice.md` in `sf-writing-style` asks titles to state the fact their slide or section shows and lists the title shapes the generators now stop.

## [2026-12-03]

### Changed

- The PR/MR rewrite checklist in `sf-writing-style` asks for the change in the lead, labeled context bullets and a separate validation line.

## [2026-12-02]

### Added

- `drupal-config-management` skill in the `drupal` category: agents change Drupal configuration through the admin UI or Drupal APIs and export it with `drush config:export`, never by writing or editing config YAML.
- `herdr` optional category with the `herdr-pane-naming` skill, which makes agents in a Herdr pane label it as `task · role` and take a matching agent name.

### Changed

- `drupal-module-development` forbids hand-editing configuration YAML and points to `drupal-config-management`.

### Fixed

- `drupal-cache` skill in the `drupal` category covers cache tags, contexts, max-age, Dynamic Page Cache, BigPipe, lazy builders and HTTP cache debugging. It replaces the nested cache skills, which sparkdock never installed and agents never loaded.

## [2026-12-01]

### Added

- `cloud` optional category with Google Cloud skills synced from `google/skills`: `google-cloud-waf-cost-optimization`, `google-cloud-waf-security`, `gke-cost-analysis`, `gke-platform-security` and `cloud-logging-finops`.
- `frontend` optional category with the `modern-web-guidance` upstream skill, which gives agents current HTML, CSS, and client-side JS practices with fallbacks based on Baseline browser support.

### Changed

- `sf-writing-style` asks for a rewrite pass of PR/MR descriptions before publishing

## [2026-11-30]

### Changed

- Upstream skill sync: refresh `architecture/domain-modeling` from the declared source repository.

## [2026-11-29]

### Changed

- `gh` and `glab` skills: when the user works on an issue through an agent-opened PR/MR, the agent assigns the issue and the PR/MR to the user, unless the user names someone else or the issue already has an assignee.
- `sf-writing-style`, `gh` and `glab` skills: issues, comments and PR/MR descriptions use short paragraphs, a sentence packing three or more parallel phrases or clauses becomes a list, and issues open with the problem in one sentence.

## [2026-11-26]

### Added

- `collapse-tools` plugin: shows tool calls collapsed in the Claude Code transcript, with a chevron to expand or collapse each call and a `/collapse` command.
- `prompt-navigator` plugin: a `/prompts` side pane that lists the session's prompts and scrolls the transcript to the one you press.

## [2026-11-23]

### Changed

- Upstream skill sync: refresh `angular/angular-developer` and `system/playwright-cli` from the declared source repositories.

## [2026-11-17]

### Changed

- `sf-writing-style` skill: PR and MR descriptions look for validation evidence in the linked issue, state the cost of the problem when it is known, claim only what the evidence covers, and say what an overridable value must satisfy.
- `gh` and `glab` skills: a PR or MR description can say where a reviewer should look first in any change that needs a careful look.
- `glab` skill: CI/CD, repository files, file uploads, groups, milestones, other hosts and login options moved to references, so the skill loads in one read.

## [2026-11-16]

### Changed

- `sf-writing-style`, `gh` and `glab` skills: PR and MR descriptions give the reason for a change only when it is confirmed, and a complex change can say where to look first.
- `sf-writing-style` style check: skips issue and commit trailers and the AI attribution header.
- Upstream skill sync: refresh `angular/angular-developer` from the declared source repository.

## [2026-11-09]

### Added

- `sf-writing-style`, `gh`, and `glab` skills: PR/MR descriptions get a preview (real output, a rendered result, or a screenshot when text cannot show the change) only when it helps the reviewer, and a new command-line command, subcommand, task-runner target, or output-changing flag always gets a `### Example` section with its real captured output.
- `gh` skill: attach images to issues, pull requests, and comments with `--attach`.

### Changed

- `glab` skill: file uploads use `glab api --form` instead of `curl`.
- `glab` skill: read a project's visibility and media setting once per session before uploads, instead of once per image.
- OpenSpec commands and skills for Claude Code, GitHub Copilot, and OpenCode: regenerate with OpenSpec CLI 1.16.1.
- Upstream skill sync: refresh `architecture/domain-modeling`, `architecture/grill-with-docs`, and `system/playwright-cli` from the declared source repositories.

### Security

- `glab` skill: the file upload steps no longer print the access token.

## [2026-11-03]

### Added

- `sf-writing-style` skill: Italian text keeps the technical terms engineers say in English ("dashboard", not "cruscotto"), with the list in the glossary and the check reporting the common calques.

### Fixed

- `sf-writing-style` skill: the voice example of a concrete sentence says "dashboard" instead of "cruscotto".

## [2026-11-02]

### Added

- `sf-writing-style` skill: SparkFabrik's voice in Italian and English (core voice, who is talking, facts and evidence, the tells of machine-written text, banned openers, length and formatting of documents for clients) and a glossary of SparkFabrik's vocabulary, with a check script that prints each sentence to rewrite and verifies that a rewrite keeps every fact.
- `sf-writing-style` skill: eval cases for voice and register, including two rejected sections of a client document.

### Changed

- `skill-creator` skill: vendored instead of synced from upstream, and cheap by default. Test prompts run inline without baselines, full eval runs and description optimization need explicit approval of the run count, subagents are capped at 3 on `sonnet`, and the description optimizer defaults to 2 workers, 1 run per query, 2 iterations, and `sonnet`.
- `domain-modeling`, `mermaid-diagrams`, and `grill-with-docs` move from system skills to the optional `architecture` category; enable it with `ajust sf-harness-category enable architecture`.
- `postmortem-writing` moves from system skills to the optional `operations` category; enable it with `ajust sf-harness-category enable operations`.
- OpenSpec commands and skills for Claude Code, GitHub Copilot, and OpenCode: regenerate with OpenSpec CLI 1.16.0.
- Upstream skill sync: refresh `angular/angular-developer`, `system/grilling`, and `system/playwright-cli` from the declared source repositories.
- `sf-writing-style` skill: describes how SparkFabrik sounds for each kind of reader, in English and Italian, and lists the patterns of machine-written text (including slogans in place of a mechanism) as writing guidance for every text; the voice and glossary references apply to documents for clients only, and the style check is no longer required outside the `sf-docs` plugin.

### Fixed

- `sf-writing-style` skill: documents for clients name SparkFabrik only where it distinguishes roles or carries credibility, keep the owner of each decision, and no longer replace the name with stand-ins such as "l'azienda".
- `sf-writing-style` style check: detect English text without a `lang` key, treat front matter without `tipo`, `cliente` or `evento` as plain text, stop reading `us-east-1` and `US` as the first person, and print English suggestions for English documents.

## [2026-10-29]

### Fixed

- Scheduled OpenSpec update pull requests merge automatically again: the required `validate-and-check` check now runs on every pull request.
- `gh` and `glab` skills: in Codex, distinguish sandbox access failures from invalid credentials before asking users to log in, and verify authentication for the relevant host.
- `auto-format-doc` skill: in Codex, retry Markdown formatting with sandbox access when npm cannot reach the registry or write its cache.

## [2026-10-28]

### Fixed

- `terraform-gcp-dashboards` skill: the normalizer keeps empty `collapsibleGroup` and `text` widgets instead of removing them, so dashboards using them are no longer rejected by the API. `collapsed: false` is still removed.

## [2026-10-26]

### Changed

- OpenSpec commands and skills for Claude Code, GitHub Copilot, and OpenCode: regenerate with OpenSpec CLI 1.15.0.
- Upstream skill sync: refresh `angular/angular-developer` and `system/githuman` from the declared source repositories.

## [2026-10-22]

### Added

- `drupal-migrate` Claude Code plugin (`plugins/drupal-migrate/`): source-agnostic toolkit for content migrations into Drupal from WordPress, Drupal 7/8+, another CMS, or a database dump. Bundles the `drupal-migration-analyst` agent, 21 atomic `drupal-migrate-*` skills covering source detection, as-is analysis, mapping triage, tech analysis, and post-migration content verification, plus reference templates. Installable from the new `sf-agents-harness` plugin marketplace (`.claude-plugin/marketplace.json`).
- Plugin validation in CI: `scripts/validate-plugins.py` checks the marketplace manifest, each plugin's manifest and README, and the frontmatter of plugin skills and agents, and `claude plugin validate` checks the marketplace and every plugin. The `validate-and-check` job runs both whenever a pull request changes `plugins/` or the marketplace manifest.

### Changed

- `sf-writing-style` skill: hosts, domains, ports, labels, versions, and cloud resource names are now shown as code, and issues and comments bold the problem, wanted result, or required action. A new platform reference covers GitHub and GitLab references and task lists, parent issues on trackers without native epics, and Slack formatting for Markdown connectors and raw `mrkdwn`. The `gh` and `glab` skills carry the same emphasis and identifier rule.

## [2026-10-19]

### Changed

- Upstream skill sync: refresh `angular/angular-developer` from the declared source repository.

## [2026-10-12]

### Changed

- `adr-creator` skill: ADRs record why a decision was taken, never how to carry it out. Procedures, commands, release and rollback steps, install paths, implementation hook names, and temporary arrangements are now excluded from Context, Decision, and Consequences and routed to a how-to or runbook the ADR links to. Adds the "Runbook disguised as an ADR" anti-pattern, a durability section in the review checklist, and an eval that feeds a procedure-heavy prompt.
- Upstream skill sync: refresh `angular/angular-developer` and `system/grilling` from the declared source repositories.

## [2026-10-11]

### Changed

- `glab` no longer recommends the deprecated `--use-keyring` flag: keyring storage is the default, and agents are told never to pass `--insecure-storage`.

## [2026-10-05]

### Changed

- Upstream skill sync: refresh `angular/angular-developer`, `system/domain-modeling`, and `system/playwright-cli` from the declared source repositories.

## [2026-10-01]

### Changed

- `playwright-cli` now tells agents to close the browser sessions they open before ending a task.

## [2026-09-28]

### Changed

- OpenSpec commands and skills for Claude Code, GitHub Copilot, and OpenCode: regenerate with OpenSpec CLI 1.13.2.

## [2026-09-22]

### Added

- `security-audit` skill in the `security` category: multi-phase security audits with independently verified, machine-readable findings. Synced from [cloudflare/security-audit-skill](https://github.com/cloudflare/security-audit-skill).

### Changed

- OpenSpec commands and skills for Claude Code, GitHub Copilot, and OpenCode: regenerate with OpenSpec CLI 1.13.1, adding the `propose` and `update` workflows. A weekly workflow now keeps them current.

## [2026-09-21]

### Changed

- `sf-writing-style`, `gh` and `glab` now scale PR/MR descriptions to the change, preserving reviewer-relevant scope, breaking changes, required actions, and verified validation without file-level narration.
- Upstream skill sync: refresh `system/playwright-cli` from the declared source repository.

## [2026-09-14]

### Changed

- `sf-writing-style` now gives detailed issue tasks short bold outcomes for faster scanning while keeping simple checklists plain.

### Fixed

- `glab` now requires issue template discovery, selects clear matches automatically, and asks only when several templates fit.

## [2026-09-10]

### Changed

- `sf-writing-style`, `gh` and `glab` now use bold text, lists and sections where they make short descriptions easier to scan, with relevant screenshots and verified validation. Descriptions retain essential context and match the final scope, with public writing guidance linked as references.

## [2026-09-09]

### Changed

- `gh` and `glab` now require short, plain issues, PR/MR descriptions, and comments even when `sf-writing-style` is not loaded.
- `sf-writing-style` now limits short artifacts to essential, supported facts and excludes implementation stories and repeated summaries.

### Removed

- `system/figma-bridge` skill. Spark Showroom is the bridge between Figma and code (`extract_design_layer`, `extract_component`, `verify_component`); no skill in this repository calls the Figma MCP directly any more.
- `drupal/drupal-sdc-generation` skill. sf-drupal-harness ships the skill with the same name, built on the Showroom component briefs, and wins the sync wherever both are installed.

## [2026-09-07]

### Changed

- Upstream skill sync: refresh `angular/angular-developer` and `system/playwright-cli` from the declared source repositories.
- `glab` and `gh` skills: the AI attribution header now names the agent and model that wrote the content (`> :robot: _This was written by an AI agent on behalf of @user (claude-code/claude-opus-5)._`), using the same identity as the `Assisted-by` commit trailer.
- `glab` and `gh` skills: the attribution header can be omitted, but only when explicitly asked for. The agent never proposes leaving it out.

### Fixed

- `glab` and `gh` skills: the username for the AI attribution header is now fetched in the same command that posts the content. The previous two-step example relied on a shell variable surviving between commands, which produced a header with an empty `@` mention.

## [2026-09-02]

### Changed

- `spark-http-proxy` skill: `hosts describe` is documented as reading the container live (image, status, routed port and backend, network, reachability, mounts, redacted command)

## [2026-09-01]

### Changed

- `spark-http-proxy` skill: the certificate commands are documented as the `certs` topic (`list`, `describe`, `generate`, `delete`); `certs describe` is the first step on a certificate warning, and the deprecated `generate-mkcert`, `list-certs` and `remove-cert` warnings are explained as expected
- `security-assessment` and `agentic-security-audit` skills: moved from `skills/system/` to a new optional `security` category. They are no longer installed by default; enable them with `ajust sf-harness-category enable security` or `sjust sf-harness-category enable security`

## [2026-09-01]

### Added

- `spark-http-proxy` skill: document `hosts`, which reports what the proxy serves and the directory local containers run from

## [2026-08-31]

### Changed

- `spark-http-proxy` skill: `tailscale-peers --refresh` replaces the removed `tailscale-refresh-peers`
- `spark-http-proxy` skill: the peer table has two groups, `PROXY` and `EXCLUDED`, with the reason in a `STATUS` column

### Removed

- `spark-http-proxy` skill: the `evals/` directory, because nothing in this repository runs it (see #159)

- Upstream skill sync: refresh `angular/angular-developer` from the declared source repository.

## [2026-08-30]

### Added

- `spark-http-proxy`: cover tailnet peer routing, which makes a hostname served on one machine reachable under the same name from the other machines of the same Tailscale account. New `references/peer-routing.md` with how to turn it on, how to read the discovery report, why a hostname is not reachable yet, what `not this proxy` means, and what differs on macOS.
- `spark-http-proxy`: cover why HTTPS to a peer hostname is untrusted. TLS terminates locally, so the machine doing the reaching needs the certificate, and a wildcard covers exactly one label, so `*.spark.loc` does not cover `macos.test.spark.loc`.

### Fixed

- `spark-http-proxy`: the Linux DNS drop-in was documented as pointing at the Docker bridge `172.17.0.1:19322` in a file named `docker-dev-dns.conf`. It is `127.0.0.1:19322` in `/etc/systemd/resolved.conf.d/http-proxy.conf`, so advice based on the old text sent users to a target that does not answer.

## [2026-08-24]

### Changed

- Upstream skill sync: refresh `angular/angular-developer`, `system/domain-modeling`, and `system/grilling` from the declared source repositories.

## [2026-08-17]

### Changed

- Upstream skill sync: refresh `system/domain-modeling`, `system/grill-me`, `system/grill-with-docs`, and `system/grilling` from the declared source repositories.

## [2026-08-13]

### Changed

- Taught the `spark-http-proxy` skill about `VIRTUAL_PATH`, which mounts a container under a path of its `VIRTUAL_HOST` so a browser-served frontend and its API can share one origin locally. Covers the compose shape, that matching is by path segment and nothing is stripped, that a certificate covers a hostname rather than a path, and the failure modes that do not produce a 404: a stopped mounted container falling through to the domain's container, and any `traefik.` label disabling both variables.

## [2026-08-07]

### Added

- Added upstream-synced `grilling`, `grill-me`, `domain-modeling`, and `grill-with-docs` skills for structured plan interviews and inline domain documentation.

### Changed

- Generalized the `sf-writing-style` skill interaction rules: it is now the explicit baseline for every prose-writing skill (harness or locally installed), with the previously named skills kept as examples.
- Updated upstream skill sync workflows to use `actions/checkout@v7`.

### Fixed

- `glab` skill: require loading before every GitLab command or write, expose attribution, reference, host, and safety policy in the trigger description, and add trigger plus attribution regression evals.

## [2026-08-06]

### Changed

- Expanded the `sf-writing-style` trigger scope to cover tool-mediated human-facing prose, including issue and PR/MR content, comments, reviews, Slack messages, progress updates, release notes, and incident updates.

## [2026-08-05]

### Fixed

- `spark-http-proxy` skill: add the missing catalog description so it shows up in the `sjust sf-agents-status` DESCRIPTION column, and list it among the available system skills.
- Documentation: list `adr-creator`, `adversarial-verify`, and `figma-bridge` among the available system skills.

## [2026-08-04]

### Added

- `sf-container-build` skill: design, modify, review, and debug container images with explicit platform and libc contracts, per-platform runtime tests, trusted artifact and package repository verification, rootless runtime guidance, generated-file ownership checks, and SparkFabrik build conventions.

## [2026-08-03]

### Changed

- Upstream skill sync: refresh `system/playwright-cli` from the declared source repository.

## [2026-07-30]

### Added

- Angular skill category: official `angular-developer` and `angular-new-app` skills synchronized from `angular/skills`, ready for global opt-in through Sparkdock.

### Changed

- Upstream skill sync: support category-specific destinations and use a main-only GitHub environment with a repository-scoped App token to automatically squash-merge validated scheduled sync PRs with dated changelog entries. Manual dispatches remain review-only.

## [2026-07-25]

### Added

- `security-assessment` skill: orchestrate a Vulnerability Assessment track (static code and dependency scanning, Docker scan containers, manual review) and a Penetration Testing track (live recon and exploitation, hardened Nuclei runner, Drupal runbook) into one standalone branded HTML report with per-check pass/fail evidence.

### Removed

- `code-security-audit` skill: replaced by `security-assessment`, which absorbs its scan workflow and stack references.

## [2026-07-23]

### Added

- `sf-writing-style` skill: canonical SparkFabrik writing style for every markdown and prose artifact (READMEs, docs, MR/issue descriptions, comments, changelogs). Aired short paragraphs, bulleted lists with bold lead-ins, a total ban on em and en dashes, an AI-slop blacklist, and bundled before/after rewrite examples.

### Changed

- `gh` and `glab` skills: the inline plain-prose and AI-slop authoring sections are now compact stubs that keep the terse-style override and the dash ban, and point to `sf-writing-style` for the full ruleset.
- `doc-coauthoring` skill: gains a custom section pointing the drafting and quality-check passes to `sf-writing-style`.

## [2026-07-21]

### Added

- `glab` skill: documents creating groups and subgroups (`POST groups` with `parent_id`) and transferring a project to another namespace, including the `transfer_locations` pre-check and the gotcha that current GitLab (18.x) requires `PUT`, not `POST`, on the transfer route.

## [2026-07-14]

### Added

- `postmortem-writing` skill: guided workflow for writing blameless postmortems of software incidents and product failures. Covers summary, quantified impact, UTC timeline, detection, root cause and contributing-factor analysis (Five Whys), resolution, severity classification, and specific owned action items.

## [2026-07-10]

### Changed

- `glab` skill: updating an MR or issue description now requires re-fetching the live description first, because `--description` replaces the entire body and a session-cached copy would erase edits made since creation.

## [2026-07-09]

### Changed

- `gh`, `glab`, and `sf-commit-convention` skills: PR/MR titles follow the Conventional Commits format again (`<type>[(scope)]: <description>`), reverting the human-readable title rule. The commit-subject length and em-dash quality rules stay. Restores the two evals (gh #13, glab #16) that assert conventional PR/MR titles.
- `AGENTS.md`: the changelog policy drops the `[Unreleased]` section. This is a rolling project where every merge to `main` is released, so all entries go straight under a dated section. Existing `[Unreleased]` items were moved to dated sections by their merge date.

## [2026-07-06]

### Added

- `terraform-gcp-dashboards` skill (`skills/terraform/`): create and manage Google Cloud Monitoring dashboards (`google_monitoring_dashboard`) in Terraform without perpetual `dashboard_json` plan drift. Explains the one-directional provider diff suppression and the golden rule (committed JSON must never contain a value the API strips), covers hand-authoring, console export via `gcloud monitoring dashboards describe`, and `terraform import` workflows, and bundles a `normalize_dashboard.py` script (`--write`/`--check`) plus a full `references/normalization-rules.md` inventory of stripped/injected fields, float32 threshold rounding, int64-as-string fields, and enum casing.

## [2026-07-02]

### Changed

- `sf-commit-convention` skill: add two commit-subject quality rules that were previously only in the `gh`/`glab` skills (which govern PR/MR bodies, not commit subjects). Subjects must stay under 72 characters (aim for 50) with detail pushed to the body, and must not use an em dash or en dash as a sentence connector. The skill's own prose was rewritten to obey the new rule, and a fourth eval regresses both checks. Closes the gap that let over-length, em-dash commit subjects ship (for example sparkfabrik/sf-claude-plugins#33)

## [2026-06-20]

### Added

- `spark-http-proxy` skill (`skills/system/`): configure, run, and troubleshoot the [Spark HTTP Proxy](https://github.com/sparkfabrik/http-proxy) local development reverse proxy. Helps agents act directly (edit a project's `compose.yml` to expose a service via `VIRTUAL_HOST`/`VIRTUAL_PORT` or native `traefik.*` labels, generate trusted certificates with `generate-mkcert`, configure `*.loc` DNS) and guide users. Lean `SKILL.md` core plus on-demand `references/` (expose-container, certificates, dns, troubleshooting). Bakes in the SparkFabrik `*.spark.loc` naming convention, including the wildcard-nesting rule (`drupal.client.spark.loc` needs `*.client.spark.loc`), and assumes the CLI is preinstalled on company machines.
- `mermaid-diagrams` skill (`skills/system/`): create clear, well-designed Mermaid diagrams in Markdown documents (READMEs, ADRs, design docs, RFCs). Covers flowcharts, sequence, ER, class, state, and C4/architecture diagrams with eight design principles (deduplicate edges, grouping, color encoding, shapes, edge styles, trimmed labels, direction, legend), per-type reference guides, render-verify guidance, and a worked before/after example.

## [2026-06-19]

### Added

- `glab` skill: document cross-host `glab api` calls -- inside a git repo the remote's host can override `GITLAB_HOST`, so a query to a different host (for example a public `gitlab.com` project from a self-hosted repo) silently returns `404 Project Not Found`; use the `--hostname` flag for `glab api`, which is authoritative, and confirm the host with `glab api --hostname <host> user`

## [2026-06-16]

### Fixed

- `sf-commit-convention` skill: the plain-prose (anti-caveman) guard now explicitly covers MR/PR descriptions, not only titles. This skill loads before every commit and MR/PR title operation, so the guard is complete even when the `glab` or `gh` skill is not active

## [2026-06-10]

### Changed

- `glab` skill: clarify that references autolink only when written bare -- backticked refs render as inline code, and GitHub-style `owner/repo#N` does not autolink on GitLab; reconcile the duplicate "Issue auto-linking" note to point at the canonical rule

## [2026-06-06]

### Changed

- `gh`, `glab`, and `sf-commit-convention` skills: consolidate the "write artifacts in plain prose" guidance into a single section per skill and state explicitly that an active terse output style (e.g. `CAVEMAN MODE ACTIVE`) does not apply to commit messages, MR/PR titles and descriptions, comments, or reviews -- these are always written in full prose

## [2026-05-29]

### Changed

- `sf-commit-convention` skill: split the heavy 240-line SKILL.md into a lean ~120-line core (branch naming, format detection, conventional/legacy formats, issue references, Assisted-by trailer) plus a bundled `reference.md` loaded on demand for worked git examples, GPG signing, non-interactive git, and format-detection edge cases. Cuts the skill's resident context cost (~22% of session usage per `/status`) by roughly half with no loss of guidance

## [2026-05-27]

### Fixed

- `glab` skill: stop generating GitLab issue titles in Conventional Commits format -- add an explicit "Issue title format" subsection requiring human-readable noun phrases (sentence case, under ~60 chars, no `feat:`/`fix:`/`chore:` prefixes, no `Bug:`/`Feature:` pseudo-prefixes), with categorization deferred to labels. Includes bad/good examples table. Four new eval cases (#27-#30) cover bug/feature/chore/docs prompts; eval #1 augmented with title-format assertions. Eval run: 25/25 (100%) on the patched skill vs 19/25 (76%) on the pre-fix snapshot
- `gh` skill: stop generating GitHub issue titles in Conventional Commits format -- mirror the glab fix with an "Issue title format" subsection (human-readable noun phrases, sentence case, under ~60 chars, no `feat:`/`fix:`/`chore:` prefixes, no `Bug:`/`Feature:` pseudo-prefixes; categorization on labels). Includes bad/good examples table. Adds `## Issues` H2 heading that previously was missing. Four new eval cases (#14-#17) cover bug/feature/chore/docs prompts; eval #1 augmented with title-format assertions. Eval run: 25/25 (100%) on the patched skill vs 21/25 (84%) on the pre-fix snapshot

## [2026-05-25]

### Changed

- `sf-create-agentsmd` skill: add Step 4 to manage a `CLAUDE.md` symlink alongside the root `AGENTS.md` -- auto-create relative symlink when `CLAUDE.md` is absent, preserve and warn when an existing regular file or mismatched symlink is found, no-op when already pointing at `AGENTS.md`, and explicit prompt with default No for non-root AGENTS-style files (subproject `AGENTS.md`, `.agents/AGENTS.project.md`). Three new evals cover scaffold, existing-CLAUDE.md, and subdir prompt scenarios. Capability spec at `openspec/specs/agentsmd-claude-symlink/`

## [2026-05-15]

### Changed

- Project renamed from `sf-awesome-copilot` to `sf-agents-harness` -- updated descriptions, references, and GitHub metadata to reflect broader scope beyond any single AI coding tool
- `glab` skill: auto-closing issues on merge via `Closes`/`Fixes` directives in MR descriptions is now optional -- the agent asks the user before including a closing reference, since auto-close is not always desired

## [2026-04-22]

### Added

- `sf-commit-convention` skill (`skills/system/`): enforce SparkFabrik commit message and branch naming conventions -- adaptive format detection from git log history (conventional, legacy, Jira-style, custom) with most-recent-commit-wins for mixed logs and user prompt for unrecognizable histories, commit-msg hook error parsing for automatic format recovery, mandatory issue references in commit footers only (`Refs:`/`Closes:` trailers with fully qualified project path, never bare `#N` or in the subject line), branch naming (`feat/<issue>-<desc>`, `fix/<issue>-<desc>`, etc.), lowercase `Assisted-by` AI trailer on every commit, and non-interactive git operation guidance (avoid `-i`/`--interactive` flags, editors, and TTY-dependent commands)
- `skill-creator` custom section: document `opencode run` as an alternative to `claude -p` for running skill evals, including OpenCode JSON event schema and skill-trigger detection pattern; enforce `github-copilot/gpt-4.1` as default model for evals to avoid premium model costs
- `gh` and `glab` skills: warn about accidental issue auto-linking -- wrap `#N` in backticks when used as examples rather than intentional references

## [2026-04-20]

### Changed

- `glab` skill: require fully-qualified references (`group/project#N`, `group/project!N`) in all written content (descriptions, comments, notes) to prevent broken cross-project links

### Fixed

- `glab` skill: document `-f` vs `-F` flag difference for `glab api` — `-f key=@file` sends the literal string while `-F key=@file` reads the file content; using the wrong flag silently corrupts note/description updates

## [2026-04-15]

### Added

- `drupal-major-upgrade-validation` skill (`skills/drupal/`): validate Drupal major version upgrades (e.g., D10 to D11) by capturing a browser-automation baseline on the stable branch, applying the upgrade, re-running the same tests, and producing a structured comparison report with per-page status, console error diffs, and screenshot references

### Changed

- README: Removed VS Code Insiders requirement for `chat.useAgentSkills` directive -- Agent Skills are now available in the standard VS Code release

## [2026-04-13]

### Added

- `glab` skill: group-level API patterns (list projects in a group, subgroups, descendant projects) in both SKILL.md and `references/api-patterns.md`

### Fixed

- `glab` skill: document `--paginate` concatenation pitfall -- paginated responses produce invalid JSON (`[...][...]`) that breaks `jq`; added `jq -s 'add'` workaround with examples

## [2026-04-11]

### Added

- `config/catalog.json`: machine-readable short descriptions for all system skills and agents, consumed by `sparkdock-agents-status` for a DESCRIPTION column in the terminal table -- includes JSON Schema (`config/catalog.schema.json`) for editor support and validation
- `sf-create-agentsmd` skill: discovery-driven AGENTS.md generator and reviewer for non-pkg projects -- inspects project structure, languages, package managers, task runners, Docker setup, and CI config, then generates or audits an AGENTS.md with supply chain safety (live registry checks, 5-day release quarantine), tiered command safety policy, git workflow conventions, and OpenSpec change management
- `AGENTS.md`: distribution section documenting the sparkdock sync pipeline (`skills/system/` and `agents/system/` to developer workstations via `sjust sf-agents-refresh`)

### Removed

- `create-agentsmd` skill: removed generic upstream skill (from `github/awesome-copilot`) -- superseded by `sf-create-agentsmd` which includes discovery-driven generation, supply chain safety, command safety policy, and monorepo considerations

## [2026-04-09]

### Added

- `auto-format-doc` skill: auto-format files after creating or modifying them using external formatters managed by Just recipes (`sjust` on macOS, `ajust` on Linux) -- supports Markdown via Prettier with try-Just-then-npx fallback chain (`format-md` recipe preferred, `npx prettier@3` when it fails), format-check support, and warn-and-continue error handling
- `auto-format-doc` skill: 6 eval scenarios (create, edit, multi-file, implicit trigger, fallback-on-recipe-failure, check-without-writing)

## [2026-04-08]

### Fixed

- `glab` skill: document correct state filtering for `glab issue list` and `glab mr list` -- `glab` uses `--closed`/`--all` flags, not `--state` (which is a `gh` flag and fails with "Unknown flag")

### Added

- `glab` skill: three new eval cases for issue/MR state filtering (open issues, closed issues, all MRs) testing that agents use `--closed`/`--all` instead of the invalid `--state` flag

## [2026-04-02]

### Added

- `githuman` skill: review AI-generated code before committing via GitHuman Docker instances managed by Just recipes (`sjust` on macOS, `ajust` on Linux). Synced from [mcollina/githuman-skills](https://github.com/mcollina/githuman-skills) with frontmatter description override and custom sections that override upstream `npx githuman` examples with sjust/ajust command mapping, infrastructure conventions, and troubleshooting — upstream rules files are the authoritative reference
- `githuman` skill: 8 eval scenarios (review, list/cleanup, troubleshooting, inline comments, resolve-and-commit, todos, export, selective staging) enforcing Just recipe usage, plus 20 trigger evals for description auto-triggering tests

## [2026-03-31]

### Added

- `agentic-security-audit` skill: structured audit for AI agent configurations, instruction files, and LLM integration code -- two-phase workflow (discovery + LLM-driven review) mapped to the OWASP Top 10 for Agentic Applications (ASI01-ASI10), with reference files for OWASP agentic patterns and instruction file audit methodology across tools (Copilot, Cursor, OpenCode, Aider, MCP)

### Changed

- `code-security-audit` skill: renamed from `security-audit` to `code-security-audit` to clearly differentiate from `agentic-security-audit` (code security vs AI integration security)
- `code-security-audit` skill: restructured from two-phase to five-phase workflow (Discovery, Generate Containers, Native Scans, Docker Scans, Manual Review) with PHP/Drupal support, per-stack Docker container generation, and an expanded tool matrix spanning multiple container types
- `code-security-audit` skill: pin all 17 scanner versions in Dockerfile templates with SHA-256 checksum verification for binary downloads (trivy, gitleaks, grype, syft, gosec, local-php-security-checker); replace `curl | sh` and `@latest` install patterns with versioned release URLs; add staleness check and version recording to the audit workflow

## [2026-03-29]

### Fixed

- `glab` skill: document that `glab mr close`, `glab issue close`, `glab mr reopen`, and `glab issue reopen` do not accept `--message` -- close/reopen with an explanation requires a separate `note` command first

### Added

- `glab` skill: two new eval cases for close-with-explanation scenarios (MR and issue)
- `playwright-cli` skill: fix npx fallback to use correct package name `@playwright/cli` instead of deprecated `playwright-cli`

## [2026-03-28]

### Fixed

- `glab` skill: warn against `glab ci view` (requires interactive TTY, always fails in agent contexts) and document `glab ci get` as the correct non-interactive alternative for fetching pipeline details
- `glab` skill: fix `glab ci artifact` documentation (wrong syntax and missing deprecation notice)

### Added

- `glab` skill: two new eval cases for pipeline detail retrieval, testing that agents avoid TTY commands and use correct flag syntax

## [2026-03-24]

### Added

- `code-security-audit` skill: two-phase security audit workflow for web applications and APIs -- Phase 1 runs automated open-source scanners (semgrep, trivy, gosec, govulncheck, npm audit, bandit), Phase 2 guides a manual deep review across 10 OWASP-aligned categories with structured findings and a final report template
- `code-security-audit` skill: Go security reference (`references/go-security.md`) covering SQL injection, command injection, path traversal, XSS in templates, cookie security, server hardening, open redirect, HMAC timing attacks, race conditions, and gosec rules
- `code-security-audit` skill: Node.js/frontend security reference (`references/nodejs-security.md`) covering DOM XSS, prototype pollution, SQL/NoSQL injection, path traversal, SSRF, dependency security, Express hardening, CSP, and semgrep rules

## [2026-03-23]

### Added

- `skill-creator` skill: non-Claude agent guidance with bundled script compatibility table and correct terminology mapping for OpenCode/Copilot CLI
- `glab` skill: three new eval cases for squash/merge-behavior flag correctness on MR creation vs merge

### Fixed

- `glab` skill: document `--squash-before-merge` flag for `glab mr create` and warn against using `--squash` (which only works on `glab mr merge`)

## [2026-03-22]

### Added

- `glab` skill: repository files section -- fetch file contents, browse directories, and handle cross-project file access via `glab api` instead of WebFetch/curl
- `glab` skill: three new eval cases for repository file URL scenarios (raw file, blob, tree)
- `gh`, `glab` skills: MR/PR titles must follow the Conventional Commits format (`<type>[(scope)]: <description>`)
- `gh`, `glab` skills: new eval case for Conventional Commits title format in MR/PR creation
- `create-agentsmd` skill: prompt for generating an AGENTS.md file for a repository. Synced from [github/awesome-copilot](https://github.com/github/awesome-copilot)
- GitHub Actions workflow to validate the upstream skills manifest and verify synced skills are up to date

### Changed

- `glab` skill: "Before you start" section now explicitly calls out file URLs (`/-/raw/`, `/-/blob/`, `/-/tree/`) as GitLab resources that require `glab api`
- `glab` skill: updated description to mention repository files and file URLs for better auto-triggering

## [2026-03-21]

### Changed

- `playwright-cli` skill: proactively detect whether `playwright-cli` binary is installed and fall back to `npx playwright-cli` when not found

### Fixed

- `gh`, `glab` skills: AI attribution header now uses blockquote format (`) instead of bare text with `---` separator -- fixes double-separator rendering issues and provides consistent visual distinction on both GitHub and GitLab
- `gh`, `glab` skills: added heredoc warning about single-quoted delimiters suppressing variable expansion in attribution header

## [2026-03-20]

### Added

- `skill-creator` skill: create, iterate, and benchmark agent skills with eval-driven workflows. Synced from [anthropics/skills](https://github.com/anthropics/skills)
- `doc-coauthoring` skill: structured workflow for co-authoring documentation, proposals, and technical specs. Synced from [anthropics/skills](https://github.com/anthropics/skills)
- `gh` skill: GitHub CLI skill for issues, pull requests, Actions, releases, search, PR review comment replies, safety protocol, and API patterns reference with 12 eval scenarios
- `README.md`: skills table and `AGENTS.md` rule to keep it updated when adding/removing skills
- `playwright-cli` skill: browser automation skill synced from [microsoft/playwright-cli](https://github.com/microsoft/playwright-cli), with custom output file conventions (screenshots, PDFs, videos, traces directed to `.playwright-cli/` instead of project root)
- Generic upstream skill sync: `scripts/sync-skill.sh` replaces per-skill sync scripts; `config/upstream-skills.json` manifest with JSON schema declares all upstream skills; `.github/workflows/sync-skills.yml` runs weekly auto-sync

### Changed

- Moved sync manifest and schema from `scripts/` to `config/`

### Removed

- `scripts/sync-playwright-cli.sh` and `.github/workflows/sync-playwright-cli.yml` replaced by generic sync mechanism

### Fixed

- `glab` skill: AI attribution examples now use explicit two-step username capture pattern instead of hardcoded placeholder

## [2026-03-18]

### Added

- `glab` skill: file upload workflow documentation (curl-based workaround for glab api multipart limitation, OAuth vs PAT auth header guidance)
- `glab` skill: two new eval cases for file upload scenarios (image to MR, PDF to issue)
- `AGENTS.md`: git workflow rules requiring feature branches and pull requests

### Changed

- `glab` skill: clarified `-F key=@file` in api-patterns.md to warn it reads as string, not multipart

## [2026-03-07]

### Added

- `the-architect` agent: conversational AI oracle for discovery, brainstorming, architecture, and general knowledge (Copilot and OpenCode profiles)
- `SYSTEM.md`: catalog of system agents and skills with directory conventions, install paths, and available resources

## [2026-03-06]

### Changed

- `glab` skill: prioritize GitLab URL detection in skill description to ensure automatic triggering when users paste GitLab links

### Added

- `glab` skill: explicit instruction to never use WebFetch/curl on GitLab URLs (added to "Before you start" section)
- `glab` skill: eval for GitLab URL-based MR explanation scenario
- `glab` skill: automatic issue template selection when creating issues (fetches templates from the project and asks the user to choose)
- `glab` skill: eval for issue template selection workflow

## [2026-03-05]

### Added

- `glab` skill: instruct agent to always declare comment/note authorship on behalf of the user

### Fixed

- `glab` skill: document `id` vs `iid` milestone pitfall to prevent 404 API errors

### Changed

- `glab` skill: moved from `skills/gitlab/` to `skills/system/` category
- `glab` skill: streamlined milestone `id`/`iid` section for clarity

## [2026-03-04]

### Added

- `glab` skill: initial implementation of the `glab` CLI skill for GitLab operations

### Changed

- `glab` skill: moved from `skills/` root to `skills/gitlab/` category

## [2026-01-08]

### Added

- Initial project commit with repository structure
- LICENSE file
- GitHub Actions workflow for Claude
- README improvements
