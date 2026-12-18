## Updates: this section overrides Update awareness

The SparkFabrik harness manages this copy and syncs it from upstream every week. Never update the skill in place and never offer to: a local change stops later syncs from reaching this copy.

Prefix every `node` command of this skill with `ARCHIFY_UPDATE_CHECK_DISABLED=1`, not only `finalize` and `deliver`: commands such as `code-analysis` and `preview` start `deliver` as a child process, which checks for updates unless it inherits the variable. If the user asks for a newer version, tell them to run `sjust sf-harness-sync` (macOS) or `ajust sf-harness-sync` (Linux).
