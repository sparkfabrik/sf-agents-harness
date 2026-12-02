---
name: drupal-config-management
description: 'Use when a task creates, changes or deletes Drupal configuration: content types, fields, form or view displays, views, blocks, menus, roles, permissions, image styles, text formats, module settings, or any YAML file in the config sync directory, a config split directory, or the config/install or config/optional directory of a module. Also use when resolving merge conflicts in config YAML, or when a task mentions drush cex, drush cim, config:export or config:import.'
---

# Drupal Configuration Management

Configuration YAML is an export of the site's active configuration, not source
code. Drupal generates UUIDs, dependencies, `_core` hashes, schema-typed values
and key order. A hand-written file can import cleanly and still break the site,
or miss a dependency that only fails on deploy.

**NEVER create or edit configuration YAML by hand.** This covers the sync
directory, config split directories, and a module's `config/install` and
`config/optional`.

## Workflow

1. Run `drush config:status`. If it lists differences you did not make, ask the
   user before going on: `drush config:import` discards them, and an export
   would commit them.
2. Make the change in the running site:
   - the admin UI, driven with a browser tool when one is available;
   - `drush config:set <name> <key> <value>` for a single value;
   - `drush field:create` for a field;
   - the Config or Entity API through `drush php:eval` or `drush php:script`;
   - an update or deploy hook using the same APIs, when deployed environments
     must run the change too; apply it locally with `drush updatedb`.
3. Export: `drush config:export -y`.
4. Check `git status` and `git diff` on the exported directory. Every changed
   file must come from your change. Report any other file to the user instead of
   committing it silently.

On Firestarter projects drush runs in the tools container: see the
`sparkfabrik-drupal-containers` skill.

## Module default config

Build the configuration in the site as above, then copy its export (or
`drush config:get <name>`) into `config/install` or `config/optional`. The only
edit allowed is removing the top-level `uuid` key and the `_core` block, which
shipped config must not carry.

## Merge conflicts in config YAML

Do not merge the two sides by hand. Restore the target branch version
(`git checkout <target-branch> -- <file>`), run `drush config:import`, redo your
change in the site, and export again.

## Red flags

| Thought                                      | Do instead                                          |
| -------------------------------------------- | --------------------------------------------------- |
| "It's one value, editing the YAML is faster" | `drush config:set`, then export                     |
| "I need a UUID for the new file"             | Create it in the site; Drupal assigns the UUID      |
| "No browser available"                       | Drupal APIs through drush                           |
| "The site isn't running"                     | Start it (`make`) or ask the user; never hand-write |
| "I'll copy a similar YAML and rename it"     | Create it in the site, then export                  |
