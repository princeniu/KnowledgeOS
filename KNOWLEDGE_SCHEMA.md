# Knowledge Schema

KnowledgeOS separates raw inputs, durable notes, and maintained judgments.

## Page types

Choose from the page types in [the taxonomy](config/taxonomy.yaml). Each entry owns its meaning, route, required sections and update policy.

## Source-backed compiled knowledge

Research includes concept, entity, comparison and query synthesis. Existing notes may use short type names such as `concept`; retain their metadata when updating them.

## Recommended frontmatter

```yaml
title: "Page title"
created: YYYY-MM-DD
updated: YYYY-MM-DD
type: concept
status: seed | active | archived
confidence: low | medium | high
sources:
  - title: "Source title"
    url: "https://example.com"
```

## Maintained judgment pattern

For high-value pages, include:

```md
## Current Judgment / Compiled Truth
The current best understanding.

## Evidence Timeline
- YYYY-MM-DD: Evidence or event.

## Relations
- `path/to/related-page.md`
```

The current judgment can be rewritten. The evidence timeline should remain append-only unless correcting errors.
