## Updates: this section overrides Update awareness

The SparkFabrik harness manages this copy and pins it to an upstream release. Never update the skill in place and never offer to: a local change stops later syncs from reaching this copy.

Prefix every `node` command of this skill with `ARCHIFY_UPDATE_CHECK_DISABLED=1`, not only `finalize` and `deliver`: commands such as `code-analysis` and `preview` start `deliver` as a child process, which checks for updates unless it inherits the variable. Prefix the same way every command you give the user to run, including the start command under **Recheck after edits** in a code-analysis report.

If the user asks for a newer version, explain that a harness sync reinstalls the pinned release. A newer release reaches workstations only after a pull request in `sparkfabrik/sf-agents-harness` changes this skill's `ref` in `config/upstream-skills.json`.

## SparkFabrik defaults

- Set `meta.feedback_links: false` in every diagram and explainer (`@meta feedback_links=false` in explainer source), so pages shared with clients carry no upstream feedback footer.
- Use an external `brand` URL only when the user supplies it: rendering downloads that URL and its favicons.
- Do not run `archify examples`: it writes HTML into this installed skill folder.
