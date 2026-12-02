---
name: drupal-cache
description: 'Drupal caching: cache tags, contexts and max-age, Page Cache, Dynamic Page Cache, BigPipe, lazy builders and placeholders, and cache debugging with X-Drupal-* headers and curl. Use when adding cacheability metadata to render arrays, blocks or services, invalidating cache tags, fixing UNCACHEABLE or stale pages, finding max-age 0 sources, making per-user content cacheable, or inspecting cache headers in SparkFabrik containers.'
---

# Drupal Cache

Read the reference that matches the task before writing code or diagnosing. Read several when the task spans topics.

| Topic                                                                                      | Reference                                                         |
| ------------------------------------------------------------------------------------------ | ----------------------------------------------------------------- |
| Cache tags: naming, entity and list tags, custom tags, invalidation                        | [drupal-cache-tags.md](references/drupal-cache-tags.md)           |
| Cache contexts: `user.roles` vs `user`, URL and language contexts, custom contexts         | [drupal-cache-contexts.md](references/drupal-cache-contexts.md)   |
| Max-age: `Cache::PERMANENT`, max-age 0, time-based expiry, why Page Cache ignores max-age  | [drupal-cache-maxage.md](references/drupal-cache-maxage.md)       |
| Dynamic Page Cache and BigPipe: authenticated caching, auto-placeholdering, UNCACHEABLE    | [drupal-dynamic-cache.md](references/drupal-dynamic-cache.md)     |
| Lazy builders: `#lazy_builder`, `TrustedCallbackInterface`, placeholders, per-user content | [drupal-lazy-builders.md](references/drupal-lazy-builders.md)     |
| Debugging workflows: X-Drupal-\* headers, stale content, hit/miss analysis, WebProfiler    | [drupal-cache-debugging.md](references/drupal-cache-debugging.md) |
| HTTP tools: curl header inspection, cache bypass, timing, SparkFabrik container commands   | [http-cache-tools.md](references/http-cache-tools.md)             |

For an UNCACHEABLE or stale page, start with `drupal-cache-debugging.md`.
