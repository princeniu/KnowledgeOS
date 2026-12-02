# Schema Pack Pattern

A KnowledgeOS schema pack is a small, agent-readable contract that explains how the vault should be maintained.

It is not a database schema. It is not a rigid ontology. It is a practical routing and quality layer for agents that write to Markdown.

## Why this exists

A folder map tells an agent where files live. A schema pack tells the agent how to decide:

- whether something deserves to be saved
- which page type it belongs to
- which existing page should be updated
- when creating a new page is safe
- which sections a page should maintain
- how to preserve evidence and avoid duplicate notes

## Core files

- `config/taxonomy.yaml` — source of truth for semantic routes, page types, evidence labels, and update policies.
- `MEMORY_RULES.md` — what is worth saving.
- `CAPTURE_PROTOCOL.md` — how an agent should capture information.
- `KNOWLEDGE_SCHEMA.md` — how durable knowledge pages should be structured.

## Agent workflow

Follow the [capture protocol](../CAPTURE_PROTOCOL.md#manual-capture).

## Retrieval evidence labels

Describe what matched using `retrieval_evidence.labels` in [the schema pack](../config/taxonomy.yaml).

## Create safety states

Use `retrieval_evidence.create_safety` from the same file to decide how to act on the evidence. A similar topic can warrant closer inspection even when the title differs.

## Page type contract

Each `page_type` in `config/taxonomy.yaml` can define:

- `name` — semantic type the agent should choose.
- `path_key` — key under `taxonomy` used to resolve the folder.
- `path_suffix` — optional subfolder inside the route.
- `purpose` — what this page type is for.
- `quality_bar` — minimum reasons this note deserves to exist.
- `required_sections` — sections that should appear on durable pages of this type.
- `update_policy` — whether to update, append, rewrite current judgment, or create.

## Good behavior

```text
Input: Save this: Project Atlas now has a working beta and users asked for CSV export.

Expected agent decision:
- page_type: project
- target route: projects -> 02-projects
- retrieval_evidence: keyword_exact or exact_title_match if Project Atlas page exists
- create_safety: exists
- action: update existing project page and daily log
```

## Bad behavior

```text
Input: Save this: Project Atlas now has a working beta.

Bad agent decision:
- creates 02-projects/project-atlas-beta.md without searching first
- does not update the existing Project Atlas page
- does not update daily log
```

## Customization rules

- Rename folders by changing `taxonomy` values, not by editing agent prompts everywhere.
- Add new page types only when repeated maintenance decisions need clearer rules.
- Keep page types generic enough for public/template use.
- Do not add private personal categories to the starter vault.
- Optional packs should stay optional and domain-specific.
