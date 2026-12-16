## Updates: this section overrides Update awareness

The SparkFabrik harness manages this copy and syncs it from upstream every week. Never update the skill in place and never offer to: a local change stops later syncs from reaching this copy.

Run `finalize`, `deliver` and `start` with `ARCHIFY_UPDATE_CHECK_DISABLED=1`. If the user asks for a newer version, tell them to run `sjust sf-harness-sync` (macOS) or `ajust sf-harness-sync` (Linux).
