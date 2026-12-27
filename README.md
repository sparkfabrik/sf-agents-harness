# SF Agents Harness

Catalog of reusable skills, agents and prompts for AI coding assistants.

Inspired by [github/awesome-copilot](https://github.com/github/awesome-copilot/tree/main/prompts).

> **Note:** This project is experimental and the content is largely AI-generated. Use with critical thinking.

## Structure

```
├── agents/          # Agent definitions
├── plugins/         # Claude Code plugins (installable via the plugin marketplace)
├── skills/          # Skills organized by technology
```

## Skills

| Skill                                  | Description                                                                                                                                                   | Path                                               |
| -------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------- |
| **glab**                               | GitLab CLI -- issues, merge requests, CI/CD pipelines, repositories                                                                                           | `skills/system/glab/`                              |
| **gh**                                 | GitHub CLI -- issues, pull requests, Actions, releases, PR review comments                                                                                    | `skills/system/gh/`                                |
| **playwright-cli**                     | Browser automation -- web testing, screenshots, form filling, data extraction                                                                                 | `skills/system/playwright-cli/`                    |
| **birdcp**                             | Copy files and folders between the user's own NetBird devices                                                                                                 | `skills/system/birdcp/`                            |
| **skill-creator**                      | Create, iterate, and benchmark agent skills with eval-driven workflows                                                                                        | `skills/system/skill-creator/`                     |
| **doc-coauthoring**                    | Structured workflow for co-authoring docs, proposals, and technical specs                                                                                     | `skills/system/doc-coauthoring/`                   |
| **grilling**                           | Structured design-tree interview that stress-tests plans, decisions, and ideas before implementation                                                          | `skills/system/grilling/`                          |
| **grill-me**                           | Explicit entry point for a grilling session that sharpens a plan or design                                                                                    | `skills/system/grill-me/`                          |
| **domain-modeling**                    | Build and maintain domain glossaries and record qualifying architecture decisions                                                                             | `skills/architecture/domain-modeling/`             |
| **grill-with-docs**                    | Explicit grilling session that combines structured questioning with glossary and ADR updates                                                                  | `skills/architecture/grill-with-docs/`             |
| **security-assessment**                | Orchestrate VA (static scanning, Docker scans, manual review) + PT (live recon/exploitation) tracks and merge both into one standalone HTML report            | `skills/security/security-assessment/`             |
| **agentic-security-audit**             | AI agent security audit -- instruction files, MCP configs, LLM integration, OWASP Agentic Top 10                                                              | `skills/security/agentic-security-audit/`          |
| **security-audit**                     | Multi-phase security audit with independently verified, machine-readable findings and report artifacts                                                        | `skills/security/security-audit/`                  |
| **githuman**                           | Review AI-generated code before committing via GitHuman Docker instances (sjust/ajust)                                                                        | `skills/system/githuman/`                          |
| **auto-format-doc**                    | Auto-format files after writing/editing them via Just recipes (sjust/ajust) -- Markdown/Prettier                                                              | `skills/system/auto-format-doc/`                   |
| **sf-container-build**                 | Build and review container images with explicit platform contracts, runtime tests, supply-chain controls, and SparkFabrik conventions                         | `skills/system/sf-container-build/`                |
| **sf-create-agentsmd**                 | Discovery-driven AGENTS.md generator and reviewer with supply chain safety and command policy                                                                 | `skills/system/sf-create-agentsmd/`                |
| **sf-commit-convention**               | Enforce SparkFabrik commit conventions -- conventional commits, legacy fallback, issue refs, AI trailer                                                       | `skills/system/sf-commit-convention/`              |
| **sf-writing-style**                   | Short, plain writing focused on what changes, without implementation stories or padding; SparkFabrik's voice for each reader, in Italian and English          | `skills/system/sf-writing-style/`                  |
| **sf-warp**                            | Use Warp, the SparkFabrik NetBird network: reach peers and internal apps, share a local port behind a PIN, password or sign-in                                | `skills/system/sf-warp/`                           |
| **mermaid-diagrams**                   | Create and refactor clear Mermaid diagrams in Markdown -- flowcharts, sequence, ER, state, C4                                                                 | `skills/architecture/mermaid-diagrams/`            |
| **archify**                            | Validated interactive diagrams, one-page explainers, and story videos as standalone HTML, with code analysis (needs Node.js and Chrome)                       | `skills/architecture/archify/`                     |
| **spark-http-proxy**                   | Configure, run, and troubleshoot the Spark HTTP Proxy local dev proxy -- expose containers (VIRTUAL_HOST/traefik labels), mkcert HTTPS, .loc DNS              | `skills/system/spark-http-proxy/`                  |
| **postmortem-writing**                 | Write blameless incident postmortems -- summary, quantified impact, UTC timeline, root cause and contributing factors (Five Whys), SMART action items         | `skills/operations/postmortem-writing/`            |
| **adversarial-verify**                 | Adversarial verification (Chain-of-Verification) of code, architecture, data, docs, tests, and analysis -- red-teaming, hidden-behavior probing, stress tests | `skills/system/adversarial-verify/`                |
| **angular-developer**                  | Angular code generation and architectural guidance for components, signals, forms, routing, testing, SSR, and tooling                                         | `skills/angular/angular-developer/`                |
| **angular-new-app**                    | Create modern Angular applications with the Angular CLI                                                                                                       | `skills/angular/angular-new-app/`                  |
| **google-cloud-waf-cost-optimization** | Google Cloud Well-Architected cost pillar -- spend reviews, rightsizing, discounts, idle capacity                                                             | `skills/cloud/google-cloud-waf-cost-optimization/` |
| **google-cloud-waf-security**          | Google Cloud Well-Architected security pillar -- IAM, network, data protection, logging, compliance                                                           | `skills/cloud/google-cloud-waf-security/`          |
| **gke-cost-analysis**                  | GKE cost analysis with billing export queries and pricing drivers                                                                                             | `skills/cloud/gke-cost-analysis/`                  |
| **gke-platform-security**              | GKE platform hardening -- RBAC, Binary Authorization, Shielded Nodes, Secret Manager add-on                                                                   | `skills/cloud/gke-platform-security/`              |
| **cloud-logging-finops**               | Cloud Logging cost audit from the billing export, with an HTML report                                                                                         | `skills/cloud/cloud-logging-finops/`               |
| **modern-web-guidance**                | Current HTML, CSS, and client-side JS practices from the Chrome, Edge, Firefox, and MDN teams, with fallbacks based on Baseline support                       | `skills/frontend/modern-web-guidance/`             |
| **herdr-pane-naming**                  | Name Herdr panes as `task · role` and give agents a matching name slug                                                                                        | `skills/herdr/herdr-pane-naming/`                  |

Skills are documents that provide context to Copilot on specific topics. Each skill contains:

- Description and use cases
- Practical examples
- Commands and code snippets

Browse the `skills/` directory for available categories.

System skills are always installed. Optional categories are activated globally:

```bash
ajust sf-harness-category enable angular
ajust sf-harness-category disable angular
```

The `architecture` category holds `archify`, `domain-modeling`,
`mermaid-diagrams`, and `grill-with-docs`. Enable it for domain modeling,
diagrams, and design interviews with documentation:

```bash
ajust sf-harness-category enable architecture
```

The category weighs about 26 MB, almost all of it `archify`, which needs
Node.js, and Chrome or Chromium to finalize diagrams. Its bundled TypeScript
compiler, about 10 MB, is an accepted exception to the 5 MB per-file guideline
for bundled assets.

The `operations` category holds `postmortem-writing`. Enable it for incident
reviews:

```bash
ajust sf-harness-category enable operations
```

The `security` category holds the security engagement skills: `security-assessment`,
`agentic-security-audit` and `security-audit`. The first two were system skills until
2026-09-01 and are opt-in now, so enable the category on machines that do security work.

The `cloud` category holds Google Cloud skills synced from
[google/skills](https://github.com/google/skills): `google-cloud-waf-cost-optimization`,
`google-cloud-waf-security`, `gke-cost-analysis`, `gke-platform-security` and
`cloud-logging-finops`. They tag every `gcloud` call with
`CLOUDSDK_METRICS_REQUEST_ATTRIBUTION` for Google's usage attribution.
`cloud-logging-finops` runs `gcloud config set project`, and asks for approval before it
enables an API or upgrades a log bucket to Log Analytics.

```bash
ajust sf-harness-category enable cloud
```

The `frontend` category holds `modern-web-guidance`, which the Chrome, Edge, Firefox,
and MDN teams maintain. It runs `npx -y modern-web-guidance@latest` for every search,
so it needs network access, and it triggers on every HTML, CSS, and client-side JS task.
Enable it on machines that do frontend work:

```bash
ajust sf-harness-category enable frontend
```

The skill's code is licensed under Apache-2.0 and its bundled guides under CC-BY 4.0.

The `herdr` category holds `herdr-pane-naming`, which makes agents running in a Herdr
TUI pane label it as `task · role` and take a matching agent name. It does nothing
outside Herdr. Enable it on machines that run agents in Herdr:

```bash
ajust sf-harness-category enable herdr
```

## Agents

Agents are custom Copilot configurations with specific instructions.

Browse the `agents/` directory for available agents.

## Plugins

Claude Code plugins bundle agents, skills and reference files that are installed together and removed together. They are not synced by sparkdock; install them with the `/plugin` command from the marketplace defined in `.claude-plugin/marketplace.json`.

| Plugin               | Description                                                                                                          | Path                        |
| -------------------- | -------------------------------------------------------------------------------------------------------------------- | --------------------------- |
| **drupal-migrate**   | Source-agnostic content-migration toolkit into Drupal -- analyst agent, source-analysis skills, content verification | `plugins/drupal-migrate/`   |
| **collapse-tools**   | Collapses tool calls in the transcript; click the chevron to expand or collapse                                      | `plugins/collapse-tools/`   |
| **prompt-navigator** | Side pane listing the session's prompts; press one to jump to it in the transcript                                   | `plugins/prompt-navigator/` |

See each plugin's `README.md` for install instructions and usage.

## Usage

### Prerequisites

To enable Agent Skills, set the following configuration in your workspace or user settings:

**Via Settings UI:**

- Open Settings (`Ctrl+,` or `Cmd+,`)
- Search for `chat.useAgentSkills`
- Enable the checkbox

**Via JSON configuration** (`.vscode/settings.json`):

```json
{
  "chat.useAgentSkills": true
}
```

### Installing Skills

1. Clone this repository
2. Copy the skills you need to your project's `.github/skills/` directory
3. Copilot will automatically load them when relevant

### Installing Agents

1. Copy the agent files (`.agent.md`) to your project's `.github/` directory
2. Reference them in Copilot chat using `@agent-name`

### Configuring MCP Servers (Optional)

MCP (Model Context Protocol) servers extend Copilot's capabilities by providing access to external tools and documentation.

#### Context7 MCP Server (Recommended)

Context7 provides up-to-date, version-specific documentation for libraries and frameworks. Get a free API key at [context7.com/dashboard](https://context7.com/dashboard).

**Create `.vscode/mcp.json` in your workspace:**

**Remote server (recommended):**

```json
{
  "mcpServers": {
    "context7": {
      "url": "https://mcp.context7.com/mcp",
      "headers": {
        "CONTEXT7_API_KEY": "YOUR_API_KEY"
      }
    }
  }
}
```

**Local server:**

```json
{
  "mcpServers": {
    "context7": {
      "command": "npx",
      "args": ["-y", "@upstash/context7-mcp", "--api-key", "YOUR_API_KEY"]
    }
  }
}
```

**Start the MCP server:** Open Command Palette (`Ctrl+Shift+P`) and run `MCP: List Servers`

**Add a rule** to auto-invoke Context7 (optional):

- Go to `Cursor Settings > Rules` or create `.github/copilot-instructions.md`
- Add: `Always use Context7 MCP when I need library/API documentation, code generation, or configuration steps.`

## Contributing

Contributions are welcome. Keep the style dry and practical.
