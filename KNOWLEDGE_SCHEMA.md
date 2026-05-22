# Knowledge Schema

KnowledgeOS separates raw inputs, durable notes, and maintained judgments.

## Page types

### Project memory

Long-running effort with status, decisions, evidence, and next actions.

### Workflow

Reusable procedure, prompt, automation, checklist, or operating pattern.

### Idea

Product, research, business, writing, or system hypothesis.

### Learning note

Concepts, frameworks, study material, book/course/paper notes.

### Source-backed research

Knowledge grounded in a source, stored with provenance.

### Review

Daily, weekly, monthly, or maintenance synthesis.

## Source-backed compiled knowledge

Use these subtypes inside the research area when helpful:

- `concept` — reusable idea or mental model
- `entity` — tool, platform, person, organization, model, project
- `comparison` — tradeoff analysis between options
- `query` — synthesized answer to a high-value question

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
