# KnowledgeOS Capture Protocol

This protocol defines how an AI agent should write to the vault.

## Required first reads

Before writing, read:

- `MEMORY_RULES.md`
- `CAPTURE_PROTOCOL.md`
- `KNOWLEDGE_SCHEMA.md`
- `config/taxonomy.yaml`

## Manual capture

User intent examples:

```text
Save to KnowledgeOS: ...
Capture this into my knowledge base: ...
Update project memory: ...
```

Agent workflow:

1. Determine whether the content passes the quality bar.
2. Apply privacy filtering.
3. Read `config/taxonomy.yaml`.
4. Classify by semantic category, not hardcoded folder name.
5. Search for duplicates or adjacent pages.
6. Update an existing page when possible.
7. Create a new page only when needed.
8. Update today's daily log under the reviews folder.
9. Report status, path, classification, summary, and next action.

## Source-backed ingest

For articles, papers, videos, docs, or important external sources:

1. Extract title, URL, author/publisher, date, and source type if available.
2. Summarize the source in your own words.
3. Save provenance in the research layer.
4. Create or update concepts, entities, comparisons, or query syntheses only when useful.
5. Do not save full raw transcripts unless explicitly requested.

## Project memory update

Project pages should prefer these sections:

- Project Summary
- Current Status
- Current Judgment / Compiled Truth
- Key Decisions
- Evidence Timeline
- Problems Solved
- Open Questions
- Next Actions
- Relations

## Daily log update

Manual saves should leave a short trace in:

```text
<reviews>/daily/YYYY-MM-DD.md
```

Where `<reviews>` comes from `config/taxonomy.yaml`.

Daily file template:

```md
# YYYY-MM-DD Daily Capture Log

## Captures
- Summary

## Updated Files
- Path

## Patterns
- Pattern or None

## Open Questions
- Question or None
```
