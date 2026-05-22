# KnowledgeOS Starter Vault

A local-first personal knowledge system designed to be maintained by AI agents.

Most knowledge bases fail because humans have to maintain them manually. KnowledgeOS gives AI-heavy users a Markdown-native system where agents can capture useful context, filter private details, route notes by taxonomy, deduplicate repeated ideas, and synthesize current judgment over time.

This is not a generic Obsidian template. It is a starter kit for building an agent-maintained knowledge workflow around files you own.

## The core idea

> Bring your own taxonomy. KnowledgeOS provides the maintenance system.

Folder names are not the product. The reusable value is the maintenance protocol:

- capture only useful knowledge
- filter noise and private details
- route notes by semantic category
- deduplicate before writing
- preserve source provenance
- maintain current judgments over time
- synthesize daily / weekly / audit reviews
- keep Markdown as the source of truth

## Who this is for

This starter vault is useful if you:

- use AI tools heavily and keep losing context between sessions
- run multiple projects, ideas, learning tracks, or research threads
- want a local Markdown system instead of a heavy SaaS knowledge base
- want your agent to maintain knowledge instead of manually organizing notes
- care about privacy, portability, and long-term ownership

## What this is not

KnowledgeOS Starter Vault is not:

- a SaaS app
- a Notion clone
- a vector database / RAG demo
- a content calendar
- a raw transcript dump
- a fixed life-management taxonomy

You can rename folders and add/remove domains. The agent should follow `config/taxonomy.yaml`, not hardcoded paths.

## Default core folders

```text
00-inbox/      Temporary staging area for unprocessed inputs
02-projects/   Project memory, decisions, status, next actions
03-workflows/  Reusable workflows, prompts, automations, agent patterns
04-ideas/      Product, research, writing, business, or system ideas
05-learning/   Courses, books, papers, concepts, study notes
06-research/   Source-backed concepts, entities, comparisons, queries
90-reviews/    Daily, weekly, monthly, and maintenance synthesis
99-archive/    Stale or inactive material
```

## Optional domain packs

Optional packs are included but not forced:

```text
optional-packs/self-reflection/
optional-packs/career/
optional-packs/design-ux-hfe/
optional-packs/trading-investing/
optional-packs/startup-builder/
optional-packs/content-creator/
optional-packs/engineering/
optional-packs/research-academic/
```

Enable a pack only if it matches your workflow.

## How the agent should operate

Before writing, the agent should read:

- `MEMORY_RULES.md`
- `CAPTURE_PROTOCOL.md`
- `KNOWLEDGE_SCHEMA.md`
- `config/taxonomy.yaml`

Every save should follow this loop:

1. Decide whether the content is worth saving.
2. Remove sensitive or private details.
3. Route by semantic category from `config/taxonomy.yaml`.
4. Search for duplicates.
5. Update an existing page when possible.
6. Create a new page only when needed.
7. Update the daily log.
8. Report what changed.

## Safety checks before publishing or sharing

Run:

```bash
python3 docs/scripts/privacy_scan.py .
python3 docs/scripts/check_wikilinks.py .
```

Expected:

```text
Privacy scan passed: 0 findings.
Wikilink check passed: 0 broken links.
```

## Start here

Read `QUICKSTART.md`, then customize `config/taxonomy.yaml` if needed.

Useful docs:

- `docs/why-knowledgeos.md` — product philosophy and design rationale
- `docs/setup-hermes-agent.md` — how to operate the vault with an AI agent
- `docs/example-workflow.md` — concrete raw update → project memory → review flow
- `docs/taxonomy-customization.md` — how to rename or extend the folder system
- `docs/customization-playbook.md` — safe customization workflow for folders, packs, and prompts
- `docs/public-positioning.md` — launch positioning, portfolio bridge copy, and soft commercial CTA
- `docs/release-checklist.md` — checks before sharing or publishing
